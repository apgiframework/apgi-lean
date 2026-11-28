# APGI verification: remaining tasks

State as of 2026-11-27 23:20 ET (round 78). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, now sha256 3169b7c7…, pinned as SRC-SSOT-V12D). Registry **spec 0.6.0**, thirteen files (blockers.json added), registry hash in Apgi/Spec.lean.

- Repositories, all `main` only:
  - apgi-lean: round 77 (5802022) is on origin/main and its CI is **green** (run 46088485414). Round 78 is local, **not pushed**: 351cad2 (blockers, OP-V12, SSOT corrections) and the docs commit.
  - apgi-implementation: **new pin 7ec6313** (local, one commit ahead of origin/main 28de9af, **not pushed**): B-13 defaults γ_sig = 7.5 (τ_σ = 1/7.5) and r_max = 10 s⁻¹, preset `config.OPERATING_POINT_V12`, golden master regenerated.
  - apgi-validation: pin 604a3d9, unchanged.
  - **Push order: apgi-implementation first, then apgi-lean.** The apgi-lean CI checks out 7ec6313, which does not exist on GitHub until apgi-implementation is pushed.
- Outside the repositories: `C:\Claude\Projects\Neuro-Brain\APGI-References.bib` gained five entries (B-18; backup `.scratch\APGI-References.pre-r78.bib`). The SSOT and Math Spec v1.2 drafts were edited (D1–D6, D12, D13, B-13 text; backups in `.scratch\backup-r78\`).
- Round 78 checks (this PC, Windows, Python 3.12.9, numpy 2.1.3; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 7ec6313): SSOT tables current (SRC-SSOT-V12D re-pinned to 3169b7c7…; SRC-MATHSPEC-V12D re-pinned to 7121224b… after D5); extraction **158 verified, 0 failed**, every pin found on the live drafts; `lake build --wfail`: **Build completed successfully (7248 jobs)**; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **401 passed, 1 skipped** (start: 386 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report: 198/198 theorems axiom-audited. apgi-implementation full suite at the change: **2858 passed, 2 skipped**; mypy clean. DOI check: **490 verified, 6 accepted, 3 draft-only, 0 unresolved**. Clean clone: fresh clone of 351cad2 without drafts or corpus, production at 7ec6313: Spec.lean regenerates unchanged, consistency 3/0/0, generated documents unchanged, pytest **392 passed, 10 skipped** (402 in all, as locally; the skips are the nine draft-dependent checks and the validation module).
- Rating against the SSOT (1–100, nine dimensions): **overall 93 → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, now generated from specification/blockers.json): **12 of 18** (round 77: 10). Closed this round: **B-09** (registry completeness) and **B-18** (bibliography). Open: B-07 (external: second reader; checklist ready), B-11 (author: v1.2 tag and Zenodo DOI, after release), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2 drafted, four values to set, then file), B-16 (author: tasks 23 and 25 at the release; 44 applied, 22 decided), B-17 (external: reviewers; packet ready). F22 / D12 resolved: the SSOT table can no longer drift from the registry.
- Conformance tests TC-01…TC-26: **23 pass, 2 partial** (TC-01: approvals, review list ready; TC-26: Tables 12, 13, 15 registered), **1 not implemented** (TC-25, application layer).
- Lean: **198 theorems in 10 modules** (+2: `opV12_floor_le_one_percent`, `opV12_baseline_hazard_le`), all axiom-pinned; no sorry, admit or axiom declaration.
- Equations: 59 of 59 with a Lean-backed statement; the six registry-only IDs state their SSOT relation (D6).
- Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (38 pass, 2 partial, 3 open, 1 not implemented).
- Parameters: 99; every SSOT parameter row registered (B-09). Registered predictions and hypotheses as in round 77.
- Known conflicts: **2 open entries, 3 detections** (KC-OSF-TIER-1F, KC-OSF-TIER-H5), now **decided** by the author; they stay open, and detected, until Amendment 2 is filed.
- Records: 324, 0 approved (61a); 112 flagged for reading in docs/record-approval-list.md.

## Done this round (2026-11-27, round 78)

**Author decisions recorded** (asked and answered in this session): F24, Pred 1.F is tier B (Table 15 and the p. 68 rule govern; the p. 25 rule that classification lives in Table 15 was quote-checked), and H5 takes per-code tiers with the p. 148 crosswalk corrected to 3.A–3.D. B-13: the named operating point OP-V12 (γ_sig 7.5, θ₀ 0.62 AU, r_max 10 s⁻¹); the canonical θ₀ = 0.35 stays. R4: a noradrenergic (atomoxetine) arm for Pred 0.B. R10: Pred 1.E and H3 move to Severity B, and a no-report neural bifurcation test becomes Severity A. R8: Pred 4.A re-registered to the equations, with all five required fixes. §17: register the 20 % gate and the five dispositions. Task 22: remove the κ overhead sentence. SSOT edits D1–D6 and D12 approved. 61a: review list first. B-17: packet first. Recorded in revisions.json (R4, R8, R10), known-conflicts.json (`decision` on both F24 entries) and blockers.json.

**B-09 closed.** New test `test_every_ssot_parameter_row_is_registered`: all 75 SSOT parameter rows map to registered parameters, 7 of them through a stated spelling alias; together with the existing 53-of-53 equation check, nothing is left to "add to registry". D4 removed the stale sentence that promised flagged rows.

**B-18 closed.** `check_dois.py` resolves every DOI of the bibliography (504 entries with a DOI, of 537) and of the v1.2 drafts at Crossref, falling back to DataCite. It compares title, year (±1) and first author. Result: 490 verified; 6 accepted with a stated reason (4 reissues of the same book, 2 self-citations whose DOI is the containing record); 3 draft-only (Zenodo concept and v1.0 DOIs, eLife work-level DOI); 0 unresolved, 0 unexplained. Naccache et al. (2025), *Neuroscience of Consciousness* niaf037, was added from Crossref, together with Zeng et al. (2022), Samuel et al. (2022), Bauer et al. (2012) and Bartra et al. (2013), which the drafts cite but the bibliography lacked. The first run found 21 "unresolved" DOIs; all were truncations from Markdown escapes in the drafts (a checker bug, fixed), not bad DOIs. test_dois.py checks the committed report.

**B-13 declared, not closed.** OP-V12 is registered in configurations.json (`operating_points`), mirrored in `apgi_ref.OP_V12` and proved in Lean: floor ≤ 1 % (log 99 ≤ 4.65, via e⁴·e^0.65 > 99) and stimulus-free hazard ≤ 0.1 s⁻¹. `test_operating_point_op_v12` cross-checks registry, reference and Lean names. In apgi-implementation (7ec6313), the defaults become τ_σ = 1/7.5 and r_max = 10 s⁻¹, and `config.OPERATING_POINT_V12` adds θ₀ = 0.62. Golden masters were regenerated, with the changes stated in the commit (prod ignitions 7 → 5, staging 2 → 0, dev unchanged). One edit was reverted after a test caught it: TAU_SIGMA's provenance row belongs to the reduced model, which keeps 0.5 by the 2026-11-25 decision. At production defaults (canonical θ₀ 0.35) the stimulus-free rate is now 0.35 events/s, against about 33 events/s before. B-13 stays open because its closure evidence says *fitted* r_max, and no data exist.

**D12 and §32.** specification/blockers.json registers all 18 blockers with closure evidence, artifacts and a gate record (owner, date, commit, decision, independent reviewer). make_ssot_tables.py generates SSOT §30.1 and the new §32 Gate records from it. test_blockers.py requires existing artifacts for every closed blocker, and refuses an invented reviewer. The gate records of B-09 and B-18 carry no commit hash yet: they landed in 351cad2 and are filled next round.

**SSOT corrections.** D1 author "Dmitry Pesochin · info@apgiframework.com". D2: duplicate SRC-MATHSPEC and the four unpinned IDs dropped, the two pinned drafts listed, SRC-CODATA's exemption stated. D3: headings numbered (title unnumbered, document control §1), §32 created; all internal § references now resolve, and two were corrected to their intended targets (TC-03 → §5.1; the rank-4 "§13" is the Math Spec's). D4. D5: θ̃ = (θ_eff − S)/u₀ in Math Spec §7.7 (7.7a–c) and EQ-CUSP-1. D6: the legacy equation IDs map to SSOT equations. **D13** (new, found here): the SSOT called 10.5281/zenodo.23551315 the concept DOI; DataCite shows it is the v1.1 release, and 21632263 is the concept.

**Documents** (author's private docs): [APGI OSF Amendment 2 — draft](https://claude.ai/artifact/KoqCqBjwHTPNSG5Swghgqn) covers A2.1 errata, A2.2 R4, A2.3 R10, A2.4 R8, A2.5 §17 and the OP-V12 disclosure, with four values the registration does not state left for the author. [APGI v1.2 independent review packet](https://claude.ai/artifact/PN6uVT6GuaejCnRHuYA8rP) holds the B-07 second-reader checklist, four B-17 role checklists and a sign-off form. In the repository, docs/record-approval-list.md (61a) is generated by make_approval_list.py; approve_records.py applies a decision but has not been run.

## Findings this round

- **F25 (fixed):** a backup of the edited Math Spec draft inside docs/apgi-v-1-2/ satisfied the old SRC-MATHSPEC-V12D pin, so extraction verified the pre-edit file. The backups were moved out, the draft re-pinned, and `test_v12_draft_pins_are_the_live_drafts` now fails on any stale draft pin.
- **F26 (open, machine):** about 250 SSOT § locators in the registry (equations.json, requirements.json, epistemic-claims.json and others) follow an older SSOT numbering, offset by +1 or +2 depending on the section (for example "SSOT §23 TC-n" is now §24, and "§8" for the pipeline is §10). The SSOT's own references resolve after D3; the registry's do not yet. The remap needs per-locator checking, not a fixed offset.
- **F27 (fixed):** the TC-19 power check depended on the production default operating point; it now runs at a fixed high-event-rate test point.
- **D13 (fixed in the SSOT):** prior-release DOI roles corrected.
- **Lint:** `lake env lean` does not apply the lakefile's linter options; two long lines passed a standalone compile and failed `lake build --wfail`. Use `lake build` for checks.
- **Tooling:** ruff is not installed on this PC, so apgi-implementation formatting was checked by hand against line-length 100 (E501 is ignored; ruff format owns length). CI's lint gate will confirm it.
- Unchanged: F2 → B-13 declared; F3, F7, F8, F10; F23 (Table 15 row order 2.F/2.G in the SSOT, cosmetic).

## Previous round (2026-11-27, round 77)

TC-26 second slice (OSF Tables 12 and 13 registered and PDF-verified), `verify_table` for every register, the cross-table tier check that found F24. Details in git history (36f137b, 5802022).

## Remaining tasks

### Next step (one at a time)

**Push apgi-implementation, then apgi-lean**, and confirm both CIs are green:

```powershell
git -C C:\Claude\Projects\apgi-implementation push origin main
git -C C:\Claude\Projects\apgi-lake push origin main
```

### Author (Owner: Uxod)
**B-14.** Set the four open values in the Amendment 2 draft (Pred 1.F estimand; atomoxetine arm details and the 0.B threshold for it; Pred 1.G method and decision rule, and its relation to 6.A; the R8 criterion-shift rule), confirm no Protocol 0, 1 or 4 data exist, and file on OSF. Then tell Claude the DOI and date: the registry closes B-14 and both F24 conflicts and re-tiers the Table 12/15 records.
**61a.** Read docs/record-approval-list.md (112 flagged records), assign the 69 manifest-free parameters (Core, Extension or measurement/decision), then approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet; enter signed rows in blockers.json.
**B-11 / B-16 at release.** Task 23 (v1.1 PDFs still named "Version 1.0"; drop the duplicate companion PDF), task 22 (remove the κ overhead sentence from APGI-Advances p. 13), task 25 (re-hash and re-source after publishing), then tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist; OP-V12 is declared until then.
**D7–D8.** D7 (licenses) and D8 (B-15 status) are now covered by blockers.json and the generated table; nothing left by hand.

### Machine (next rounds)
**F26.** Remap the registry's SSOT § locators to the numbered SSOT, each checked against the heading it names, and add a test that every registry locator resolves.
**Gate commits.** Fill the B-09 and B-18 gate-record commit (351cad2).
**TC-26 remainder.** The H↔Pred crosswalk (p. 148), Tables 16, 17 and 19, the admissibility rules and the methods.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Initial (start of round 78: round 77 final, its CI observed green) → final (this round, verified as stated above):
- Architecture 95 → 96: blockers and gate records are registry records that generate the SSOT; the operating point is one registry record shared by Lean, the reference and production.
- Mathematical correctness 93 → 94: two new theorems bound the declared operating point; the cusp form is now dimensionally consistent (θ̃, D5).
- Specification coverage 98 → 99: every SSOT parameter row and equation is now checked as registered (B-09), and every internal § reference of the SSOT resolves. Deductions: TC-25, the rest of TC-26, TC-01 approvals, F26.
- Implementation 94 → 95: production no longer runs at a placeholder that produced 33 stimulus-free events/s; the preset and defaults are tested against the registry.
- Proof completeness 89 → 89: open claims unchanged.
- Testing 98 → 98: about 20 new cases; this round's own mistakes (stale pin, provenance scope, lint, over-broad D4 check) were each caught by a test or the build, and the tests that exposed them stay.
- Reproducibility 93 → 93: round 78 is not pushed, so its CI is not observed.
- Documentation 93 → 95: generated blocker table and gate records, numbered SSOT, Amendment 2 draft, review packet, approval list.
- Publication readiness 75 → 80: blockers 10 → 12 of 18, every open blocker has its artifact prepared and an owner, and all author decisions are recorded. What is left is the author's filing and approvals and external review, plus fitting r_max.
- **Overall 93 → 94.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (SSOT tables, extraction, generate_lean, lake build, consistency, release manifest, traceability, recovery and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

```powershell
cd C:\Claude\Projects\apgi-lake
# or: verification\verify_all.ps1 -Impl <apgi-implementation checkout at the pinned commit>
python verification\python\make_ssot_tables.py   # D10: SSOT registry-derived parts; re-pins SRC-SSOT-V12D
python verification\python\extract_sources.py --corpus C:\Claude\Projects\Neuro-Brain\Neuro-Input --corpus C:\Claude\Projects\apgi-lake\docs\apgi-v-1-2 --write
python verification\python\generate_lean.py
lake build --wfail
python verification\python\check_consistency.py
python verification\python\make_release_manifest.py
python verification\python\make_traceability.py
python verification\python\make_approval_list.py   # 61a review list (docs/record-approval-list.md)
python verification\python\make_recovery_report.py   # TC-08d–g study, about 2.5 min
$env:APGI_IMPL_PATH = "C:\Claude\Projects\apgi-implementation"; python verification\python\production_report.py; Remove-Item Env:APGI_IMPL_PATH   # TC-10/TC-14 report (task 61b)
cd verification\python
$env:APGI_IMPL_PATH = "C:\Claude\Projects\apgi-implementation"   # main must contain the pinned commit
python -m pytest -q -rxs
Remove-Item Env:APGI_IMPL_PATH   # the validation module refuses to run with both packages on sys.path
$env:APGI_VALIDATION_PATH = "C:\Claude\Projects\apgi-validation"
python -m pytest -q -rxs test_production_validation.py
Remove-Item Env:APGI_VALIDATION_PATH
cd ..\..
git add -A
git commit
git push origin main
```

`generate_lean.py` hashes all thirteen registry files (now including blockers.json), so regenerate and rebuild after changing a production pin. If `test_production.py::test_production_run_report_is_current` fails, production or the pin changed: rerun production_report.py with APGI_IMPL_PATH at the pin and review the diff. If `test_recovery_pipeline.py::test_report_is_current` fails, the study design or code changed: rerun make_recovery_report.py and review the report diff (and GATE_EXPECTED if a gate outcome flips). If `check_consistency.py` reports `extraction_unverified`, `bridge_unverified`, `prediction_unverified` or `prediction_register_unverified`, a registry value, bridge record or prediction row changed without re-running extraction. If it reports `register_tier_conflict` or `register_code_unregistered`, Table 12 and Table 15 of the locked record disagree: that is an author item to acknowledge in known-conflicts.json, never something to fix by editing a verbatim cell. To find an evidence quote, run `python verification\python\find_quote.py SRC-ID "regex"`; to check one, run `python verification\python\find_quote.py SRC-ID --check "quote" PAGE`. A `declared_variant` divergence needs `module` and `model_form` fields, and the module must export that MODEL_FORM. New register tables go in hypotheses.json `registers` (table description with `columns`, rows with verbatim cells and page evidence; a page-split row as head and tail `cells`); extraction then verifies them with `verify_table`. New Lean theorems need an equation link in equations.json and a `#guard_msgs` axiom pin; `axiom_check` rejects any axiom outside [propext, Classical.choice, Quot.sound].

After editing a v1.2 draft, re-pin it in source-manifest.json (`test_v12_draft_pins_are_the_live_drafts` fails otherwise) and keep backups outside docs/apgi-v-1-2/ and the corpus: extraction finds pinned files by hash anywhere in the corpus, so a backup there can satisfy a stale pin. After a bibliography change, run `python verification\python\check_dois.py --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib --md docs\apgi-v-1-2 --write` (needs the network; Windows reaches Crossref, the VM does not).
