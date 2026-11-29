# APGI verification: remaining tasks

State as of 2026-11-29 12:55 ET (round 87, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **91128209…**, pinned as SRC-SSOT-V12D; was 7f96da0b…: `make_ssot_tables.py` rewrote its registry-derived parts from this round's registry; no hand edit). Registry **spec 0.6.0**, thirteen files, registry hash **5b7abbe0…** (Apgi/Spec.lean; was 40f38ce9…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **2a065bb** (round 86, pushed by the author). Local, **not pushed**: the round-87 commits. CI has not run on them.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 87 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 12:28–12:53): SSOT tables rewritten and re-pinned (91128209…); section index **240 registry locators, 0 problems**; release corpus exit 0 (**0 uncited hits**; the OSF draft re-hashed); extraction **2,138 verified, 0 failed**; `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale** (no `erratum_unbound`, no `orphan_theorem`); pytest with production **656 passed, 1 skipped** (start of round 638 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): **203 theorems** axiom-audited (198 + 5), 471 of 472 test functions passed (one skipped).
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 86) → 94 (re-rated) → 95**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2, with §A2.6), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged).
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **23 pass, 2 partial (TC-01 approvals; TC-21: 10 deposit files without a draft), 1 not implemented (TC-25, application layer)**. TC-26 passes this round.
- OSF record registered and PDF-verified: **every table (1–23)** and **every prose passage from p. 1 to the end of Appendix E**, in six sections without a gap (`sections`: OSF-S0-2, S3-4, S5-6, S7, S-APX-AC, S-APX-DE). Not registered: the References.
- Lean: **203 theorems in 10 modules** (198 + 5 in Apgi/Coverage.lean: the OSF precision variant, F52), all axiom-pinned; no sorry, admit or axiom declaration.
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (**38 pass**, 2 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **2,202**, 0 approved (61a). Errata: **35** (A2-E1 … A2-E35; F40–F52), Proposed; every finding of rounds 84–86 has an answer bound to the locked words.

## Done this round (2026-11-29, round 87)

The author pushed round 86 and asked for the best answers to F46–F52, implemented. Each is an Amendment 2 erratum, clarification or note in `hypotheses.json` `errata` (A2-E9 … A2-E35), bound to the locked words it corrects (`check_consistency.py` erratum_unbound: 0). The records stay the locked text; the v1.2 OSF draft (untracked) carries the corrections (.scratch/r87/apply_draft.py: 27 corrections on 22 lines). Proposed by Claude and adopted at the author's instruction; open to revision until Amendment 2 is filed.

- **F46 Pred 1.B (A2-E9, A2-E10).** Table 5 and the Protocol 1 body falsify only on positive evidence: the registered interaction meets Scenario E (§3.5.2: p ≥ α and BF₀₁ ≥ 6); a nonsignificant interaction alone is indeterminate. Basis: Table 19, Table 5's own Pred 1.A rule, G3m-2.
- **F47 Pred 7.B (A2-E11 … A2-E13).** One estimand: the DMN↔PCI vs. DMN↔HEP dissociation, as Tables 11 and 15 and §7 define it. Table 19's claim, confirming and falsifying cells drop the HEP group contrast as a criterion; its falsifier becomes Table 11's (r_PCI ≤ 0.30 or r_HEP > 0.35; indeterminate between). The HEP group contrast and four-group gradient are reported descriptively with the Pred 7.A four-group analysis. Basis: §3.3 naming convention (G3c-6).
- **F48 Pred 5.A/5.B (A2-E14 … A2-E20).** Pred 5.B has one falsifier in Tables 9, 12, 17 and 19: the §7 union (no dissociation; an aINS HEP or PCI reduction < 10% read by the interval rule; or positive evidence of a HEP-suppressing dlPFC effect; BF₀₁ < 3 alone indeterminate); §7 B5b-12 gains the interval reading. Pred 5.A (Tables 9 and 19) reads "< 5%" by the interval rule and "HEP reduced" as positive evidence under the Pred 5.E rule; Table 19's vertex check (c) stays.
- **F49 Pred 2.C (A2-E21, A2-E22).** Table 19 and the Protocol 2 body confirm on the median within-seed Kendall τ > 0.3 over 1,000 seeds (Tables 6 and 15); the ≥ 75% event fraction is a separate within-seed summary.
- **F50 Pred 6.C (A2-E23 … A2-E27).** AC1 decides Pred 6.C; the quadratic RT fit is the behavioral tier, reported without discriminating weight (§7 B6c-15, B6c-17; Table 19). Table 10's threshold and falsifier and §7 B6c-13 and B6c-42 now say so. **Pred 7.C (A2-E28, A2-E29):** Tables 11 and 19 state one falsifier: the group interaction or the auditory-control contrast meets Scenario E; η² < 0.06 or nonsignificance without BF₀₁ ≥ 6 is indeterminate.
- **F51 κ band (A2-E30 … A2-E34, clarifications).** Every statement of the [10, 10⁴] ATP/bit band in Tables 13 (H7), 17 and 23 names κ_syn (synaptic estimator level, declared before calibration), as SSOT v1.2 R12 does. No number changes; the SSOT is not edited.
- **F52 reduced precision equation (A2-E35, note after Table 1).** The OSF form is a named single-level variant of EQ-PREC-ODE-1 with an allostatic restoring target, kept as written: EQ-PREC-ODE-1 with C_down = C_up = 0, α_Π = η_Π, 1/τ_Π = η_Π + ρ_Π, plus ρ_Π·Πⁱ_opt. Mapping with Πⁱ_opt = 0 was rejected because Table 23 defines Πⁱ_opt as a positive target. **Lean (Apgi/Coverage.lean, 5 theorems, axiom-pinned, linked to EQ-PREC-ODE-1 in equations.json):** `osfPrecRate_decompose` (exact decomposition), `osfPrecRate_eq_precOdeRate_iff` (equal for every Π and ε iff ρ_Π·Πⁱ_opt = 0), `osfPrecRate_strictAnti`, `osfPrecRate_equilibrium` (Πⁱ* = (η_Π|εⁱ| + ρ_Π Πⁱ_opt)/(η_Π + ρ_Π)), `osfPrecEq_between` (Πⁱ* lies between |εⁱ| and Πⁱ_opt).
- **Tests.** New test_errata_f46_f52.py (14 functions, 18 cases): every answer bound and owned; with the errata applied each disagreement is gone and the corrected statements agree (Pred 5.B one string in four tables, Pred 7.C one string in two, every κ band names κ_syn, Table 19's 7.B falsifier is Table 11's); the numeric cross-check of Tables 5–11 against Table 19 rerun on the corrected text (1.B's 0.15, 7.B's 0.30 and 7.C's 0.06 leave; the remainder is pinned as detail); Table 15's 2.C numbers now appear in Table 19; the F52 identities as exact-fraction twins of the Lean theorems; the draft carries the Table 1 note and every corrected §7 sentence. The v1.2-draft fidelity tests for Tables 5–11, 12, 13, 17 and 19 now compare with the errata applied; test_tables.py still pins each finding on the locked text.
- **Amendment 2 working draft** (https://claude.ai/artifact/KoqCqBjwHTPNSG5Swghgqn) §A2.6: 23 rows added (A2-E9 … A2-E35; F51's five clarifications in one row); basis and timing lines updated. blockers.json B-14 names A2-E1 … A2-E35.

## Findings this round

- None new. Unchanged author items: F36, F37, F38, F39, O1, F31, F2 → B-13 declared, F3, F7, F8, F10, F23; A2-E3 awaits confirmation.
- **Readings to confirm (author).** F47 drops the HEP MCS vs. VS/UWS contrast as a Pred 7.B criterion (still reported; no code adjudicates it). F50 makes RT non-deciding for Pred 6.C. F48 and F50 read point cutoffs by the interval rule. These change which results count as falsification; each applies a rule the record already states, not a new assumption.

## Independent end-to-end audit

- **Baseline.** origin/main 2a065bb equalled local main at the start; working tree clean.
- **Final tree, full routine:** numbers at the top of this file.
- **Clean clone:** Clean clone of e5f0603 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **599 passed, 58 skipped** (657 in all, as locally: 656 + 1; 6 more skips than round 86, exactly the new draft checks).
- **Defects the tools caught this round:** three, all in my own work; none in existing code, proofs or tests. The first Lean build failed `--wfail` on three doc-comment lines over 100 characters (wrapped; rebuilt green). My pinned post-errata numeric map was wrong on its first run (it missed 2.C's lag 0, 1.B's BF₀₁ ≥ 6 and the '6' of the code '6.C'); the pin now holds the measured set, each entry explained. The new theorems were first unlinked in equations.json (`orphan_theorem`); linked before the full routine.
- **Limits.** The same agent did the work and the audit, on one PC. The round-87 commits are not pushed, so CI has not run on them. The answers are readings of the record's own rules (Scenario E, the interval-hypothesis rule, one estimand per code, R12); the author confirms or revises them before filing. The OSF draft that carries them is untracked, so its checks run locally only.

## Previous rounds

Round 86 (2026-11-29): the rest of the OSF record registered (TC-26 ninth slice; 2,202 records); F46–F52 found. Round 85 (2026-11-29): F40–F45 answered as Amendment 2 errata A2-E1…A2-E8; 68 prose registers (1,351 records). Round 84: OSF Table 3 and the seven exclusion and admissibility passages; F40–F45. Round 83: OSF Appendix E; twin-test float defect fixed; verify_all Lean fallback. Round 82: draft-table separator defect fixed; OSF Table 19; F39. Round 81: D16; Dynamical Formulation §19 aligned to SSOT §10; v1.2 drafts of Competing-Theories and Supplementary Materials; OSF Table 17; F36–F38, O1. Details in git history (2a065bb, f1c0d48, 05952a6, c545dcd, 4e04359, b64da20, de80056, b520dcf, 77bc571).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-87 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then read §A2.6 of the Amendment 2 draft (A2-E9 … A2-E35) and confirm or revise the three readings under "Findings this round"; A2-E3 still waits for your confirmation.

### Author (Owner: Uxod)
**A2.6.** Confirm A2-E3; review A2-E1 … A2-E35 with the rest of Amendment 2 (the F47, F48 and F50 readings first).
**F36.** Dynamical Formulation Eq. 22 (leak after aggregation) or Math Spec Eqs. 52–53 (per-level integration, no second leak): pick one or declare a variant.
**F38.** Table 17 severity vs Table 15 for Pred 6.A–6.C and 1.F: claim-level grade or erratum, in Amendment 2; then acknowledge it in known-conflicts.json.
**F39.** Table 15 thresholds missing from Table 19 (six rows): state that Table 15 governs, or add them to the v1.2 Table 19.
**F37.** Competing-Theories uₜ (drive) vs SSOT u(t) (urgency); and whether its Eq. 3 should use θ_eff.
**Supplementary symbols.** Map ρ_S, η_B and λ_allo (sheet P2-Model-Parameters) to registry symbols and ranges, or register them (F52's η_Π, ρ_Π and Πⁱ_opt are the same kind of question; A2-E35 keeps them record-only until then).
**O1.** Label or remove the stale SSOT copies in APGI-MD-1-1 and APGI-November-2026.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**v1.2 documents.** Ten deposit files still have no draft: decide carry-forward (re-versioned) or revision per file.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1, 4 or 6 data exist, file on OSF; give Claude the DOI and date (the registry then marks the errata filed).
**61a.** Review docs/record-approval-list.md (now 2,202 records; table rows and prose records can be approved per register), assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**Cross-check Tables 5–11 and 19 against Tables 12 and 17** the way this round checked them against Table 19 (numbers per code, pinned and read).
**References.** Register the record's reference list and compare it with APGI-References.bib (check_dois.py); the only part of the record not yet registered.
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 86 as recorded → initial (round 86's tree re-rated: pushed; no new defect found in it) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: the errata mechanism carried 27 more corrections without a schema change.
- Mathematical correctness 94 → 94 → 95: the OSF/SSOT precision-form difference (F52) is now a proved decomposition, equivalence condition, monotonicity and bounded equilibrium.
- Specification coverage 99 → 99 → 99: TC-01 and TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 90: 203 theorems; open claims unchanged.
- Testing 98 → 98 → 98: 18 new cases; the cross-table checks rerun on the corrected text.
- Reproducibility 96 → 96 → 96: round 87 is local until pushed.
- Documentation 96 → 96 → 97: Amendment 2 §A2.6 lists every correction with its basis.
- Publication readiness 82 → 82 → 86: every disagreement the record mirror found (F40–F52) has a bound, tested answer, so Amendment 2 can be reviewed whole. Still not filed; blockers 12 of 18.
- **Overall 94 → 94 → 95.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (if the parallel Lean build fails with "failed to read file … .olean", it rebuilds one module at a time, round 83) (SSOT tables, SSOT section index, release corpus, extraction, generate_lean, lake build, consistency, release manifest, traceability, approval list, recovery and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

```powershell
cd C:\Claude\Projects\apgi-lake
# or: verification\verify_all.ps1 -Impl <apgi-implementation checkout at the pinned commit>
python verification\python\make_ssot_tables.py   # D10: SSOT registry-derived parts; re-pins SRC-SSOT-V12D
python verification\python\ssot_locators.py --write   # F26: section index for CI; lists any unresolved SSOT locator
python verification\python\release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write   # round 80: v1.1 deposit vs v1.2 drafts (TC-21); exit 1 while an uncited hit remains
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

After renumbering or restructuring the SSOT, run `ssot_locators.py`: it lists every registry or source locator that no longer names an existing section or no longer points at the section holding its record. Write SSOT references as `SSOT §n` (the resolver does not see a bare `§n`).

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The round-86 registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
