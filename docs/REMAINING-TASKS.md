# APGI verification: remaining tasks

State as of 2026-11-30 (round 92; round-93 addendum below). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **ad5b40ff…**, pinned as SRC-SSOT-V12D; `make_ssot_tables.py` rewrote its registry-derived parts for B-13, B-16 and R1, no hand edit). Mathematical Specification draft unchanged (SRC-MATHSPEC-V12D 302b91f9…). Registry spec 0.7.0, thirteen files, registry hash **841c0c00…** (Apgi/Spec.lean; was d5b75db6…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **4d6e711** (round 91, pushed by the author; `git ls-remote` 2026-11-30); GitHub Actions "APGI verification" **success** on 4d6e711 (run 46356223399; also ae7cba0, f16be93, 3f88bf6). Local, **not pushed**: the round-92 commits c882f86 (F57–F60 errata), fb6f682 (B-13, B-16), 0934fd0 (ms_event_rate fix) and the docs commit that carries this file.
  - apgi-implementation: origin/main 1078826, unchanged.
  - apgi-validation: origin/main 604a3d9, unchanged.
- Round 92 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, second full run on the final tree): verify_all.ps1 run 01:35–01:50 (.verify.log), every step exit 0: release corpus 20 deposit files, 12 with a v1.2 draft, 0 uncited hits, 0 pin problems; extraction 2,140 verified / 0 failed; `lake build --wfail` green (7248 jobs; 218 theorems, axioms pinned); consistency 7 acknowledged / 0 unacknowledged / 0 stale; OSF cross-check 9 flags, 0 unreviewed, 0 findings; pytest with production 719 passed / 1 skipped; validation 15 passed / 2 skipped (declared variant); report pilot criteria 6/7. No clean-clone run.
- Rating against the SSOT (1–100, nine dimensions): **overall 96 (round 91) → 96 (re-rated) → 96**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **13 of 18** (was 12; B-13 closed this round). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-14 (author: file Amendment 2 on 2026-12-01 at osf.io/yk29g), B-16 (author: task 25 at the release, now one command), B-17 (external: reviewers).
- v1.2 documents (docs/v1.2-release-corpus.md): **12 of 20** deposit files have a v1.2 working draft. Without a draft: Advances, Figures, Protocols, Protocols-JSON.zip, Theoretical-Positioning, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts** (16 patterns).
- Conformance tests TC-01…TC-26: **24 pass, 1 partial (TC-21: 8 deposit files without a draft), 1 not implemented (TC-25, application layer)**.
- Lean: **218 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration.
- Equations: 61 of 61 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented). Parameters: 101 (69 with an approved `membership`, 30 counted in CFG-CORE, 2 unassigned: λ_allo, τ_allo). Known conflicts: 3 open entries, 7 detections. Records: 2,206, all approved. **Errata: 51 (A2-E1 … A2-E51)**, decided, filed with Amendment 2; A2-E42 … A2-E51 new this round.
- OSF cross-check: **0 open findings** (F57–F60 answered by A2-E42 … A2-E51); 9 flags, all reviewed consistent.
- Author findings open: F3, F7, F8, F10, F23; λ_allo/τ_allo membership. Closed this round by decision at the author's instruction: **F57, F58, F59, F60, B-13, B-16 task 23**, and the procedure for B-16 task 25.

## Round 93 addendum (2026-11-30, 07:35 ET; docs and one report generator, no registry or Lean change)

The author asked Claude to verify that the papers are ready for v1.2 submission, to suggest a handling for λ_allo/τ_allo, and to finish this list. Registry, SSOT, drafts and Lean are unchanged, so the registry hash (841c0c00…) and the round-92 verify_all results above still hold.

- **Push status corrected.** The author reported all repositories pushed; `git ls-remote` (2026-11-30 12:38 UTC) shows apgi-lean origin HEAD **4d6e711**. The round-92 commits c882f86, fb6f682, 0934fd0 and 7783dcf, and this round's commit, are **not on GitHub**; CI has not run on them.
- **Defects fixed.** (1) This file was committed in 7783dcf with four unfilled template markers (SSOT hash, registry hash, final checks, test count); they now carry the round-92 values, each checked against the tree (sha256 of the SSOT draft, `specHash` in Apgi/Spec.lean, .verify.log of the 01:35 run). (2) docs/v1.2-update-plan.md §3 and §4 still called F53 and F54 open; both were decided in round 89 (f15a1fb; EQ-MS-5, EQ-RESET-2, KC-U-INPUT) and the drafts carry them. Corrected.
- **New: v1.2 submission readiness per deposit file** (verification/python/submission_readiness.py; verification/reports/submission-readiness.json, docs/v1.2-submission-readiness.md; added to verify_all.ps1 after the release-corpus step; test_submission_readiness.py, 11 tests). For each of the 20 deposit files: draft present, version line now and the rule that governs it, drafting marks (TODO/TBD/FIXME, ??, Word reference errors, template markers; base64 images ignored), uncited corpus hits, Amendment-2 dependency (update plan §2.3), and the open release gates. Result: **not ready to submit** (B-11, B-14, B-16 open). Content-ready (only release steps remain): **6** (Competing-Theories, Glossary, Mathematical-Specifications, Paper 2, Paper 3, Thermodynamic-Grounding). Draft with Amendment-2 wording to add: **5** (Dynamical-Formulation, Notation-Appendix, Paper 1, Paper 4, Supplementary-Materials). Not drafted: **5** (Advances, Figures, Protocols, Protocols-JSON, Theoretical-Positioning). Generated at release: **3** (References.bib, README, CHANGELOG). Locked: **1** (OSF; stays v1.1, Amendment 2 beside it). No draft has a drafting mark.
- **Version lines (expected, not a defect).** Eight drafts still read "Version 1.1 · October 22, 2026" (Dynamical-Formulation, Math Spec, Notation, Papers 1–4, and OSF by design); Competing-Theories, Glossary and Thermodynamic-Grounding read "1.2 (working draft, unreleased)"; Specifications has none. The update plan sets "Version 1.2 · <release date>" at §5 step 5, and the pinned drafts must then be re-pinned (task 25).
- **Not checked this round:** the .docx sources in C:\Claude\Projects\APGI-November-2026 and the v1.1 deposit in ZENODO (folder access for this session was refused). Figures and Theoretical-Positioning drafts need the v1.1 PDFs, so they stay open.
- **Python suite** on the Cowork Linux VM (Python 3.10.12, requirements.txt pins): 649 passed, 2 skipped, 1 environment-only failure (test_references_check reads the Windows path C:\Claude\Projects\Neuro-Brain; it passes on Windows). No `lake build` here (no Lean toolchain on the VM); no Lean file changed.
- **Recommendation for the author: λ_allo / τ_allo membership** (see the Author list).

## Done this round (2026-11-30, round 92)

The author pushed round 91 (origin/main 4d6e711; CI green) and asked Claude to decide F57–F60, B-13 and B-16 to fit the series and to finish this list. Each decision follows a rule the series already uses; where the record states a criterion more fully in one place, the other places are aligned to it.

- **F57–F60 decided as Amendment 2 errata A2-E42 … A2-E51** (specification/hypotheses.json; added to the Amendment 2 working draft §A2.6 table, with the basis and timing paragraphs updated to A2-E51). Each erratum is bound to the exact locked words it corrects (`check_consistency.py` erratum check: 0 problems), and the v1.2 OSF draft carries the corrected cells (Tables 9, 10, 12, 19). No locked record was edited.
  - **F57 (Pred 4.A) → A2-E42.** Table 12 H6's falsifier becomes the A2.4 falsifier the author accepted on 2026-11-29: (a) Scenario E on Δc, (b) a liberal shift, (c) absorption by arousal covariates (reduction Δηₚ² ≥ 0.02, Table 17's quantity). "Δηₚ² < 0.02" goes; one Δηₚ² remains for the code. No new number.
  - **F58 (Pred 5.C) → A2-E43.** Table 9's "η² ≥ 0.10" becomes "η² > 0.10": Table 19 (5.C) and every statement of the sibling code 5.D (Tables 9, 19; §7 p. 118) are strict, so Protocol 5 states one floor. The only decision change in this round: η² = 0.10 exactly is now indeterminate. The falsifier η² < 0.04 is unchanged.
  - **F59 (Pred 7.G) → A2-E44, A2-E45.** Table 12 H14 states each code's criterion under its code: 7.A as registered; 7.G as Tables 11, 15 and 19 state it (LRT p < 0.048; ΔR² = 0.05 the reported smallest effect of interest; falsifier: 90% CI of ΔR² wholly below 0.05 and BF₀₁ ≥ 6). No number changes.
  - **F60 (Pred 6.A, 6.B) → A2-E46 … A2-E51.** Protocol 6 §8 (pp. 122, 124) is the fullest statement: 6.A = ΔBIC > 10 with a parametric-bootstrap LRT p < 0.05 and a dip test p < 0.05 (B6c-3); regional specificity belongs to 6.B ("dwell-time constraint AND bimodality specificity", B6c-6 … B6c-9, B6a-4), as Table 19 already has it. Tables 10 and 19 are aligned to §8. Reading the cells for this decision also showed that Tables 10 and 19 let a nonsignificant occipital dip test (Hartigan p > 0.20) confirm, which §8 (B6c-9) and Table 10's own falsifier call indeterminate; A2-E46 and A2-E51 remove that. No number changes.
  - osf_crosscheck.py: the three stale dispositions removed; the two Pred 7.A/7.G flags of H14 (one row, two codes) reviewed as consistent; the report lists how each finding closed (`resolved_findings`). New test `test_round91_findings_reappear_without_the_round92_errata` shows the errata, not a parser change, closed them. New test file test_errata_r92.py (9 tests: binding and ownership, one assertion block per finding, the v1.2 draft's four tables carry the corrected cells).
- **B-13 closed** (blockers.json; gate commit dde6cf3, the round-91 commit whose ms-event-rate report gives the stimulus-free rates). The v1.2 release is a specification released before any protocol collects data, so a fitted r_max cannot be a release condition. Closure evidence is now the declared operating point with its floor (0.0095) and both stimulus-free rates (single level 0.130 s⁻¹, multi-scale 0.092 s⁻¹). r_max = 10 s⁻¹ stays a **design value**: OP-V12 `fit_status` is unchanged ("declared; r_max fit pending data"), and every prediction reported at OP-V12 must say so. The fit is kept below as an estimation task. R1 (revisions.json) records the closure.
- **B-16 task 23 decided and done.** The v1.2 deposit keeps the v1.1 deposit names (APGI-<Document>.pdf, no version in the name; the version is in each file's version line and the Zenodo record). In source-manifest.json, every pin that is byte-identical to a v1.1 deposit file now names that file (SRC-NOTATION, -MATHSPEC, -DYN, -OSF, -PRED-REG, -PAPER1); the older corpus names are kept as `corpus_file`. No hash changed, and extraction finds files by hash.
- **B-16 task 25 decided and mechanized.** New verification/python/release_repin.py (report verification/reports/release-repin-plan.json, docs/release-repin-plan.md; run by verify_all.ps1): 9 pins, each with its v1.2 deposit file; 44 parameter rows sourced only to the SSOT draft, of which 34 have their symbol written in the v1.2 Notation Appendix or Mathematical Specification draft (re-source candidates, to be read in the published file) and 10 that neither states keep the SSOT, which becomes a published source when its PDF is deposited (B-11). At the release, `release_repin.py --release <folder>` lists every pin whose sha256 changes; it writes nothing. test_release_repin.py (6 tests).
- **Defect fixed:** ms_event_rate.py crashed after writing its report when the console was cp1252 (non-interactive PowerShell), so verify_all.ps1 showed exit 1 for that step; it now sets UTF-8 output. Report rerun (event counts unchanged; only the source hash moved).
- Tests updated for the new errata: test_errata_r88.py (its range ends at A2-E41), test_admissibility.py (decision date per erratum), test_blockers.py (13 closed), test_osf_crosscheck.py (no open findings).

## Independent end-to-end audit

- **Baseline.** origin/main 4d6e711 equalled local main at the start; working tree clean; CI green on 4d6e711.
- **Final tree, full routine:** numbers at the top of this file, from the second full verify_all.ps1 run.
- **Defects found this round:** (1) the cp1252 crash in ms_event_rate.py above (pre-existing; round 91 ran in a UTF-8 console); (2) in this round's work, a test that read Table 8's falsifier from a column the table does not have (Table 8 uses `falsifying`), caught on the first run; (3) the first wording of A2-E48 and A2-E51 said "one-component model" where §8 says "one-component alternative", caught by the test that compares them with B6c-8 and corrected; (4) the first full run failed two tests (the fixed date check in test_admissibility.py, and the ms-event-rate source hash after the UTF-8 fix); both fixed and the routine rerun.
- **Limits.** The same agent made the decisions, did the work and ran the audit, on one PC. The F57–F60 decisions are Claude's, made at the author's instruction; they stay open to revision until Amendment 2 is filed. The task-25 candidates are symbol matches, not verified statements. No clean-clone run this round; CI has not run on the round-92 commits.

## Previous rounds

Round 91 (2026-11-29): F56 decided and proved (reduced cusp); γ_M^θ/γ_A^θ memberships; round-88 answers confirmed; multi-scale stimulus-free event rate at OP-V12; OSF Tables 5–11 and 19 cross-checked against 12 and 17 (F57–F60 found); references 77 of 77. Round 90: Amendment 2 cards accepted, F55, F31, all records approved. Round 89: F53, F54. Round 88: F37–F39, F50, F36. Round 87: F46–F52. Rounds 81–86: the OSF record registered. Details in git history (4d6e711, dde6cf3, 128fa85, ae7cba0, 873a6c5, 3a7d4eb, f16be93).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-92 commits and the round-93 commit; GitHub still shows 4d6e711) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then file Amendment 2 on 2026-12-01 at osf.io/yk29g from the working draft, which now carries A2-E1 … A2-E51.

### Author (Owner: Uxod)
**Review A2-E42 … A2-E51** in the Amendment 2 draft §A2.6 before filing (Claude's decisions at your instruction; A2-E43 is the only one that moves a boundary).
**File Amendment 2** on 2026-12-01 at osf.io/yk29g; then give Claude the amendment DOI: the registry closes B-14, KC-OSF-TIER-1F, KC-OSF-TIER-H5 and KC-OSF-T17-SEVERITY, and updates R4, R8, R10, the Table 12/15 records and the A2.6 errata.
**Membership: λ_allo and τ_allo** (round 93 recommendation; one word from you settles it). No v1.2 equation, SSOT module, Lean theorem or test uses them; they appear only in the Glossary entry "Allostatic meta-learning" (dθ_slow/dt = λ_allo·(θ_target − θ_slow) + γ_SM·M̂) and in the Notation Appendix rows they were registered from (round 89). Recommended: membership **"Descriptive: Glossary and Notation only (no v1.2 equation)"**. It states a checked fact, adds no model claim, keeps the extraction check on the Notation values, and can be changed later. Not recommended: "Extension: Temporal strata" (the Glossary calls it "the Level-1 approximation" of the hierarchy, but no source maps τ_allo onto a stratum, so that would add a claim), or deregistering (drops the check). Applying it edits two rows of parameters.json, so the registry hash moves: next Windows round runs generate_lean.py, `lake build --wfail` and verify_all.ps1.
**Specifications draft (new item, from update plan §3).** Decide whether APGI-Specifications ships in v1.2 and under which deposit name; it is not in the v1.1 deposit list and has no version line.
**O1.** Delete the stale APGI-November-2026 SSOT .docx if wanted (labelled, not removed).
**B-16 task 25 at release.** Run `release_repin.py --release <v1.2 folder>`, re-pin the listed sources, re-source the 34 candidate rows after reading them in the published files (docs/release-repin-plan.md).
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI; render the SSOT PDF from the current draft and deposit it (it becomes the published source of the 10 SSOT-only rows).

### Machine (next rounds)
**v1.2 drafts**, in the update plan §6 order: Figures (regenerate every simulation figure with the v1.2 core at OP-V12, stating the mode and that r_max is a design value; needs the figure list from the v1.1 APGI-Figures.pdf), then Advances, Protocols and Protocols-JSON after B-14 is filed; Theoretical-Positioning; References.bib, README and CHANGELOG at release.
**After the filing:** register the Amendment 2 DOI, close B-14 and the three known conflicts; rerun osf_crosscheck.py on the amended record.
**TC-21 remainder, 62b remainder, 70 remainder, 61b, TC-25** as before.
**Appendix-A r_max wording (LOW, round 93).** The SSOT's sentence on the Appendix-A simulation (line "trial-window read-out, per-step hazard, τ_S = 300 ms, γ_sig = 5, r_max = 10 s⁻¹") and the same sentence in APGI-Specifications state r_max = 10 s⁻¹ without "design value"; Specifications also has "r_max = 20 s⁻¹" in the γ_sig band note. These are simulation settings, not OP-V12 predictions, so B-13's rule does not strictly apply; add "(design value)" at the next SSOT edit (re-pin and SSOT routine apply).
**Submission readiness at release:** rerun `submission_readiness.py` after `release_corpus.py --zenodo <v1.2 folder>`; the verdict must read "release gates closed" and every file content-ready or generated.

### Estimation tasks (need data; not release conditions)
**r_max fit (from B-13).** Fit r_max when the first data set that identifies the stimulus-free event rate exists; until then OP-V12's r_max = 10 s⁻¹ is a design value (configurations.json `fit_status`).

## Rating (1–100) against the SSOT

Three columns: round 91 as recorded → initial (round 91's tree re-rated: pushed, CI green on 4d6e711) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one more report generator in the established pattern (hashes, `--check`, tests); no new mechanism.
- Mathematical correctness 97 → 97 → 97: no equation or proof changed.
- Specification coverage 99 → 99 → 99: TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 92 → 92 → 92: 218 theorems.
- Testing 98 → 98 → 98: 719 + 15 tests; each decision has its own test, and the cross-check test shows the round-91 findings return without the errata.
- Reproducibility 96 → 97 → 96: round 91 pushed with CI green (re-rated up); round 92 is local until pushed; no clean-clone run; one console-encoding crash fixed.
- Documentation 98 → 98 → 98: release re-pin plan added; Amendment 2 draft carries all 51 errata.
- Publication readiness 89 → 89 → 90: the four record disagreements resolved in the amendment before filing; blockers 13 of 18; task 23 done and task 25 reduced to one command. Still not filed or tagged, no reviewers, 8 drafts missing.
- **Overall 96 → 96 → 96.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records decisions, not truth.

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (if the parallel Lean build fails with "failed to read file … .olean", it rebuilds one module at a time, round 83) (SSOT tables, SSOT section index, release corpus, extraction, generate_lean, lake build, consistency, release manifest, traceability, approval list, recovery, multi-scale event-rate, OSF cross-check, references and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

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
python verification\python\ms_event_rate.py   # round 91: SSOT §9.5 / TC-14 multi-scale stimulus-free event rate at OP-V12, about 30 s
python verification\python\osf_crosscheck.py   # round 91: OSF Tables 5–11, 19 vs 12, 17 (fails the test on an unreviewed flag)
python verification\python\references_check.py --corpus C:\Claude\Projects\Neuro-Brain\Neuro-Input --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib   # round 91: OSF references vs the bib
python verification\python\release_repin.py   # round 92: B-16 tasks 23 and 25 (deposit file names; v1.2 re-pin and re-source plan); at the release: --release <v1.2 folder>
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

`generate_lean.py` hashes all thirteen registry files (now including blockers.json), so regenerate and rebuild after changing a production pin. If `test_production.py::test_production_run_report_is_current` fails, production or the pin changed: rerun production_report.py with APGI_IMPL_PATH at the pin and review the diff. If `test_recovery_pipeline.py::test_report_is_current` fails, the study design or code changed: rerun make_recovery_report.py and review the report diff (and GATE_EXPECTED if a gate outcome flips). If `test_osf_crosscheck.py::test_every_flag_is_reviewed` fails, a register cell or erratum changed a number that another OSF table states: read both cells and add a disposition in osf_crosscheck.py (consistent, with the reason, or a finding for the author); never edit the record. If `test_release_repin.py::test_report_is_current` fails, a source pin, a parameter source or a v1.2 Notation or Math Spec draft changed: rerun release_repin.py and read the diff. If `test_ms_event_rate.py::test_report_is_current` fails, the study design, the script or one of its apgi_ref primitives changed: rerun ms_event_rate.py and review the diff. If `check_consistency.py` reports `extraction_unverified`, `bridge_unverified`, `prediction_unverified` or `prediction_register_unverified`, a registry value, bridge record or prediction row changed without re-running extraction. If it reports `register_tier_conflict` or `register_code_unregistered`, Table 12 and Table 15 of the locked record disagree: that is an author item to acknowledge in known-conflicts.json, never something to fix by editing a verbatim cell. To find an evidence quote, run `python verification\python\find_quote.py SRC-ID "regex"`; to check one, run `python verification\python\find_quote.py SRC-ID --check "quote" PAGE`. A `declared_variant` divergence needs `module` and `model_form` fields, and the module must export that MODEL_FORM. New register tables go in hypotheses.json `registers` (table description with `columns`, rows with verbatim cells and page evidence; a page-split row as head and tail `cells`); extraction then verifies them with `verify_table`. New Lean theorems need an equation link in equations.json and a `#guard_msgs` axiom pin; `axiom_check` rejects any axiom outside [propext, Classical.choice, Quot.sound].

After editing a v1.2 draft, re-pin it in source-manifest.json (`test_v12_draft_pins_are_the_live_drafts` fails otherwise) and keep backups outside docs/apgi-v-1-2/ and the corpus: extraction finds pinned files by hash anywhere in the corpus, so a backup there can satisfy a stale pin. After a bibliography change, run `python verification\python\check_dois.py --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib --md docs\apgi-v-1-2 --write` (needs the network; Windows reaches Crossref, the VM does not).

After renumbering or restructuring the SSOT, run `ssot_locators.py`: it lists every registry or source locator that no longer names an existing section or no longer points at the section holding its record. Write SSOT references as `SSOT §n` (the resolver does not see a bare `§n`).

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The round-86 registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
