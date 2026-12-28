"""Task 54: symbols.json (TC-03), configurations.json (B-05, TC-16), revisions.json (R1–R18),
and SSOT equation coverage (B-09)."""
from pathlib import Path

import apgi_ref as R
import registry

HERE = Path(__file__).parent
P = registry.params()
E = {e["id"] for e in registry.load("equations.json")["equations"]}

# Every equation ID the SSOT v1.2 text defines (SSOT §7–§15).
SSOT_EQ = """EQ-ERR-1 EQ-PRED-1 EQ-STD-1 EQ-EMA-1 EQ-EMA-2 EQ-PREC-2 EQ-PREC-REL-1 EQ-PREC-ACH-1 EQ-PREC-SM-1
EQ-SM-1 EQ-DA-1 EQ-NE-1 EQ-DRIVE-1 EQ-EXCESS-1 EQ-LEAK-1 EQ-STEP-1 EQ-ALLO-C1 EQ-ALLO-1 EQ-ALLO-R1 EQ-ANT-1
EQ-COST-1 EQ-VAL-1 EQ-THEFF-1 EQ-URG-1 EQ-IGN-2 EQ-HAZARD-1 EQ-IGN-1 EQ-FLOOR-1 EQ-RESET-1 EQ-RESET-2 EQ-REF-1 EQ-OBS-1
EQ-OBS-2 EQ-CUSP-1 EQ-CUSP-2 EQ-NORM-1 EQ-GEO-1 EQ-GRAD-1 EQ-PREC-ODE-1 EQ-PSI-SMALL-1 EQ-LOOP-1 EQ-MS-1
EQ-MS-2 EQ-PSI-1 EQ-MS-3 EQ-MS-5 EQ-MS-4 EQ-KUR-1 EQ-KUR-2 EQ-RES-1 EQ-RES-2 EQ-BR-1 EQ-BR-2 EQ-BR-3 EQ-LAND-1""".split()


def test_every_ssot_equation_is_registered():
    assert len(SSOT_EQ) == len(set(SSOT_EQ)) == 55
    assert sorted(set(SSOT_EQ) - E) == []


def test_symbols_unique_and_not_retired():
    S = registry.load("symbols.json")
    syms = [s["symbol"] for s in S["parameters"]] + [s["symbol"] for s in S["state_variables"]]
    assert len(syms) == len(set(syms)), "TC-03: a symbol is defined twice"
    assert {s["parameter"] for s in S["parameters"]} == set(P), "symbols.json out of step with parameters.json"
    for s in S["parameters"]:
        assert P[s["parameter"]]["symbol"] == s["symbol"]
    retired = {r["symbol"] for r in S["retired"]} | {r["id"] for r in S["retired"]}
    assert not retired & (set(syms) | set(P))
    reserved = {r["symbol"] for r in S["reserved"]}
    assert not reserved & {p["symbol"] for p in P.values()}


def test_configurations_counted_and_consistent():
    C = {c["id"]: c for c in registry.load("configurations.json")["configurations"]}
    assert set(C) == {"CFG-CORE", "CFG-CORE-R", "CFG-FULL"}
    retired = set(registry.load("configurations.json")["retired_names"])
    assert not retired & set(C)
    core = C["CFG-CORE"]
    assert core["sampling"] == "hazard" and core["channel_form"] == "additive"  # TC-16
    for cid in ("CFG-CORE", "CFG-CORE-R"):
        c = C[cid]
        assert set(c["equations"]) <= E, cid
        for pid in c["fitted"] + c.get("measured", core["measured"]):
            assert pid in P, (cid, pid)
        n_fit = len(c["fitted"]) + c["fitted"].count("eta_pred")  # η_pred is per channel
        assert c["counts"]["fitted"] == n_fit, cid
    assert core["counts"]["fixed"] == len(core["fixed"])
    assert core["counts"]["latent_states"] == len(core["latent_states"])
    assert C["CFG-CORE-R"]["counts"]["latent_states"] == len(core["latent_states"]) + 1
    for pid, key in core["fixed"].items():
        assert pid in P, pid
        if key is not None and P[pid]["value"] is not None:
            assert float(P[pid]["value"]) == float(R.CORE_DEFAULTS[key]), pid
    assert C["CFG-FULL"]["counts"] is None and C["CFG-FULL"]["unresolved_reason"]


def test_revisions_complete():
    Rv = registry.load("revisions.json")["revisions"]
    assert [r["id"] for r in Rv] == [f"R{i}" for i in range(1, 19)]
    for r in Rv:
        assert r["status"] in {"Adopted", "Open", "Recorded"}
        if r["test"]:
            file, _, fn = r["test"].partition("::")
            text = (HERE / file).read_text(encoding="utf-8")
            assert not fn or f"def {fn}(" in text, r["id"]
    assert {r["id"] for r in Rv if "Amendment required" in r["type"]} == {"R4", "R8", "R10", "R11"}


def test_label_rows_state_a_value_rule():
    """Task 54b: a parameter row with neither a value nor a range is a label row. It must state the
    rule the SSOT gives instead (computed, participant-estimated, catch-trial rate, …) and carry
    evidence, so no value is invented for it."""
    P = registry.params()
    labels = {k for k, p in P.items() if p.get("value") is None and p.get("range") is None}
    assert {"tau_min", "tau_max", "m_Psi", "K_ell", "K_ell_m", "R_L", "kappa_pop", "kappa_beh",
            "alpha_psy_log", "g_guess", "protocol_seeds"} <= labels
    for k in labels:
        assert P[k].get("value_rule"), k
        assert P[k]["evidence"] and P[k]["verification"] == "extracted", k


# B-09: every row of the SSOT's parameter tables (§ "Canonical parameter registry") names registered
# parameters. Rows whose symbol cell is spelled differently from the registry symbol, mapped by hand:
SSOT_ROW_ALIASES = {"dt (dt₀)": ["dt"], "μ(0), Σ(0)": ["mu_0", "Sigma_0"], "T_window": ["T_window_e", "T_window_i"],
                    "η_pred,e, η_pred,i": ["eta_pred"], "w_ℓ, w_res": ["w_level"], "κ_{k,k+1}": ["kappa_nn"],
                    "Seeds": ["protocol_seeds"]}


def ssot_parameter_rows(text: str) -> list[str]:
    import re
    from extract_sources import MD_ESCAPE, unnumbered
    lines = text.split("\n")
    a = next(i for i, line in enumerate(lines) if unnumbered(line).startswith("# **Canonical parameter registry"))
    b = next(i for i, line in enumerate(lines) if i > a and line.startswith("# "))
    out = []
    for line in lines[a:b]:
        if not line.startswith("|"):
            continue
        cells = [MD_ESCAPE.sub(r"\1", c.strip()).replace("**", "") for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if cells[0] == "Symbol" or set(cells[0]) <= set(":- "):
            continue
        out.append(cells[0])
    return out


def test_every_ssot_parameter_row_is_registered():
    """B-09: no SSOT parameter row is missing from parameters.json (and none is flagged 'add to registry')."""
    import re
    import pytest
    ssot = registry.ROOT / "docs" / "apgi-v-1-2" / "APGI-Single-Source-of-Truth.md"
    if not ssot.exists():
        pytest.skip("SSOT draft not present (untracked; local check)")
    text = ssot.read_text(encoding="utf-8")
    rows = ssot_parameter_rows(text)
    assert len(rows) >= 75
    norm = lambda s: re.sub(r"[\s_]", "", s)  # noqa: E731
    by_symbol: dict[str, list[str]] = {}
    for pid, p in P.items():
        by_symbol.setdefault(norm(p["symbol"]), []).append(pid)
    missing = []
    for sym in rows:
        if sym in SSOT_ROW_ALIASES:
            assert all(pid in P for pid in SSOT_ROW_ALIASES[sym]), sym
            continue
        parts = [x for x in re.split(r",\s*|\s*/\s*|\s+\(|\)", sym) if x.strip()]
        if not any(norm(x) in by_symbol for x in parts):
            missing.append(sym)
    assert missing == [], f"SSOT parameter rows not in parameters.json: {missing}"
    lines = text.split("\n")
    from extract_sources import unnumbered
    a = next(i for i, line in enumerate(lines) if unnumbered(line).startswith("# **Canonical parameter registry"))
    b = next(i for i, line in enumerate(lines) if i > a and line.startswith("# "))
    section = "\n".join(lines[a:b]).lower()
    assert "add to registry" not in section, "a parameter row is flagged add to registry (D4)"


def test_operating_point_op_v12():
    """B-13: the declared operating point OP-V12 is registered once, inside the canonical bands, equals the
    reference twin, reports its floor and stimulus-free hazard (R1), and meets floor ≤ 1 % and hazard
    ≤ 0.1 s⁻¹ as Lean proves (Apgi.opV12_floor_le_one_percent, Apgi.opV12_baseline_hazard_le). The
    canonical default θ₀ stays 0.35: OP-V12 is a named point, not a new default."""
    import math
    ops = registry.load("configurations.json")["operating_points"]
    assert [o["id"] for o in ops] == ["OP-V12"]
    op = ops[0]
    v = {k: float(x) for k, x in op["values"].items()}
    assert v == {"gamma_sig": R.OP_V12["gamma_sig"], "theta_baseline": R.OP_V12["theta0"], "r_max": R.OP_V12["r_max"]}
    g, th = P["gamma_sig"]["range"], P["theta_baseline"]["range"]
    assert float(g["lo"]) <= v["gamma_sig"] <= float(g["hi"])
    assert float(th["lo"]) <= v["theta_baseline"] <= float(th["hi"])
    assert P["theta_baseline"]["value"] == "0.35", "OP-V12 must not change the canonical default"
    rep = R.operating_point(v["gamma_sig"], v["theta_baseline"], v["r_max"])
    assert math.isclose(rep["gamma_sig_theta0"], float(op["reported"]["gamma_sig_theta0"]), rel_tol=1e-12)
    assert math.isclose(rep["propensity_floor"], float(op["reported"]["propensity_floor"]), rel_tol=1e-5)
    assert math.isclose(rep["baseline_rate"], float(op["reported"]["baseline_rate_per_s"]), rel_tol=1e-5)
    assert rep["propensity_floor"] <= 0.01 and rep["baseline_rate"] <= 0.1
    assert rep["gamma_sig_theta0"] >= math.log(99)
    assert set(op["lean"]) <= set(next(e for e in registry.load("equations.json")["equations"]
                                       if e["id"] == "EQ-FLOOR-1")["lean"])


def test_legacy_equation_ids_map_to_ssot_equations():
    """D6: every registered equation either is one of the SSOT's own equation IDs or names, in
    ssot_maps_to, the SSOT equations it is a component, generalization or superseded form of."""
    eqs = registry.load("equations.json")["equations"]
    ssot_ids = set(SSOT_EQ)
    for e in eqs:
        if e["id"] in ssot_ids:
            continue
        assert e.get("ssot_relation"), f"{e['id']} is not an SSOT equation and states no SSOT relation"
        maps = e.get("ssot_maps_to")
        assert (maps and set(maps) <= ssot_ids) or e.get("ssot_section"), e["id"]
    legacy = {"EQ-PREC-1", "EQ-THR-1", "EQ-UPD-1", "EQ-EULER-1", "EQ-DECAY-1"}
    by_id = {e["id"]: e for e in eqs}
    assert all(by_id[i].get("ssot_maps_to") for i in legacy)


def test_record_approval_list_is_current():
    """61a: docs/record-approval-list.md is generated from the registry."""
    import make_approval_list as M
    assert M.OUT.read_text(encoding="utf-8") == M.render()


def test_v12_draft_pins_are_the_live_drafts():
    """A v1.2 draft edited without re-pinning must fail here, even when a stale copy elsewhere in the
    corpus still satisfies the old pin (found in round 78: a backup of the Math Spec draft did)."""
    import hashlib
    import pytest
    drafts = registry.ROOT / "docs" / "apgi-v-1-2"
    pins = [s for s in registry.load("source-manifest.json")["sources"] if s["id"].endswith("-V12D")]
    assert pins
    if not drafts.exists():
        pytest.skip("v1.2 drafts not present (untracked; local check)")
    for s in pins:
        f = drafts / s["draft_file"]
        assert f.exists(), s["id"]
        assert hashlib.sha256(f.read_bytes()).hexdigest() == s["draft_sha256"], f"{s['id']}: draft pin is stale"
