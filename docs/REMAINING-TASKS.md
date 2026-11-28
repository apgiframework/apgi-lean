# APGI verification: remaining tasks

State as of 2026-11-28 07:40 ET (round 79). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, now sha256 68697dd1…, pinned as SRC-SSOT-V12D; only its registry-generated registers changed). Registry **spec 0.6.0**, thirteen files, registry hash 191f3964… in Apgi/Spec.lean.

- Repositories, all `main` only:
  - apgi-lean: round 77 (5802022) is on origin/main, CI green (run 46088485414). Rounds 78 and 79 are local, **not pushed**: 351cad2, 1971c02 (round 78), f55e02c (F26, gate commits) and the round 79 docs commit.
  - apgi-implementation: pin **7ec6313** (B-13), plus **1078826** (new, lint only), both local, **not pushed** (origin/main 28de9af).
  - apgi-validation: pin 604a3d9, unchanged.
  - **Push order: apgi-implementation first, then apgi-lean.** The apgi-lean CI checks out 7ec6313, which does not exist on GitHub until apgi-implementation is pushed. Pushing failed from this session (`Permission denied (publickey)`: the session's shell has no access to the author's SSH key), so the push is the author's step.
- Round 79 checks (this PC, Windows, Python 3.12.9, numpy 2.1.3; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, which equals the pin 7ec6313 except for one deleted blank line): SSOT tables current; section index written, **236 registry locators, 0 problems**; extraction **158 verified, 0 failed**; `lake build --wfail`: **Build completed successfully (7248 jobs)**; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **409 passed, 1 skipped** (start of round: 401 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report: 198/198 theorems axiom-audited. apgi-implementation at 1078826: `ruff check .` and `ruff format --check .` pass at the CI pin ruff 0.16.0; tests/test_core_config_schema.py 92 passed. Clean clone of f55e02c without drafts or corpus: see "Independent audit" below.
- Rating against the SSOT (1–100, nine dimensions): **overall 94 → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Every closed blocker now names its gate commit (B-09 and B-18: 351cad2). Open: B-07 (external: second reader; checklist ready), B-11 (author: v1.2 tag and Zenodo DOI, after release), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2 drafted, four values to set, then file), B-16 (author: tasks 23 and 25 at the release; 44 applied, 22 decided), B-17 (external: reviewers; packet ready).
- SSOT locators: **236 of 236** registry locators resolve and pass their anchor checks (round 78: about 200 stale, F26); every `SSOT §` locator in Apgi/*.lean, verification/python/*.py, README.md, docs/REPRODUCIBILITY.md and the CI workflow resolves.
- Conformance tests TC-01…TC-26: **23 pass, 2 partial** (TC-01: approvals, review list ready; TC-26: Tables 12, 13, 15 registered), **1 not implemented** (TC-25, application layer). Unchanged.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (round 79 touched Lean comments only).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (38 pass, 2 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections (KC-OSF-TIER-1F, KC-OSF-TIER-H5), decided by the author, open until Amendment 2 is filed. Records: 324, 0 approved (61a).

## Done this round (2026-11-28, round 79)

**F26 closed (registry).** 201 SSOT section locators in nine registry files (equations, requirements, epistemic-claims, bridges, configurations, known-conflicts, parameters, revisions, source-manifest) followed one of two older numberings: offset −2 (for example "§5.1" for the prediction errors, now §7.1; "§8" for the pipeline, now §10; "§9" for the configuration table, now §11) and offset −1 (for example "§23 TC-n", now §24; "§24.3 claim register", now §25.3; "§14.1" for the bridge definitions, now §15.1). Some strings mixed both, and some were already current (for example "SSOT §12.5", "§30.2", "§17"), so each locator was remapped by hand against the heading it names; no fixed offset was applied. Four bare locators that meant the SSOT ("the SSOT default is 0 (§4.2)", "§8 shortcuts", "registered in §15", "the §8 pseudocode") now carry the "SSOT" prefix, so the checker sees them. Two were corrected beyond renumbering: EQ-EMA-2 now cites its equation's section §7.3 as well as the parameter row §6.1, and the requirements note's "SSOT §3.4" (the statement that a proof is never evidence that APGI describes the brain) is §4.3.

**F26 closed (sources).** 45 stale locators in Lean docstrings (Core, Epistemic, Extensions, Pipeline, Stability), Python (apgi_ref, check_consistency, make_golden, make_release_manifest, make_traceability, production_report and nine tests), docs/REPRODUCIBILITY.md and the CI workflow, remapped the same way. Lean changes are comments only; the build re-elaborated the modules and passed with `--wfail`.

**Resolver and tests.** `verification/python/ssot_locators.py` parses the numbered SSOT into a section index (title; equation IDs; equation ranges such as "EQ-ERR-1 … EQ-ALLO-1"; the conformance tests a section defines) and checks every locator. Beyond existence it checks anchors: an equation's own `locator` must cite a section holding the equation (literally or inside a range of the SSOT's equation order); a requirement's `ssot` field must cite the section that defines each TC-n and holds each EQ ID it names; "SSOT §n claim register" must name §25.3; in a source line, "SSOT §n TC-mm" must cite the section defining TC-mm and "SSOT §n step k" must be §10. The SSOT draft is git-ignored, so the index is committed as `verification/reports/ssot-index.json`; where the draft exists the index is rebuilt and must match, and in CI the committed index must carry the SRC-SSOT-V12D hash. test_ssot_locators.py has 7 tests, including planted faults: offset −2 ("SSOT §5.1" on EQ-ERR-1), offset −1 ("SSOT §8.5" on EQ-RESET-1), an invented §40, "§23 TC-05", "§8 EQ-CUSP-1/2", "§24.3 claim register", and a planted Lean comment with "§23 TC-13", "§8 step 4" and "§41". All are caught. All seven tests also pass with the draft hidden (the CI path).

**Gate commits.** B-09 and B-18 carry 351cad2. test_blockers.py now requires a commit on every closed blocker and checks that each gate commit exists in history (skipped in a shallow checkout).

**apgi-implementation lint (new finding F28, fixed).** With ruff installed at the CI pin (0.16.0), `ruff check .` failed on the unpushed B-13 commit 7ec6313: I001 in core/config_schema.py (two blank lines after the import block). CI's blocking lint gate would have failed on push. Fixed in 1078826 (one deleted line; `ruff check .`, `ruff format --check .` pass; the schema tests pass). The apgi-lean pin stays 7ec6313: the fix changes no behaviour, and the production report records the registry pin.

**Routine.** `verify_all.ps1` now also runs `ssot_locators.py --write` (after the SSOT tables) and `make_approval_list.py` (after traceability). The missing approval-list step made `test_record_approval_list_is_current` fail after this round's registry edits until the list was regenerated (F29, fixed).

## Findings this round

- **F26 (fixed):** see above. The old estimate of "about 250" locators counted prefixed and bare matches together; the resolver counts 236 registry locators after the remap.
- **F28 (fixed):** ruff I001 in apgi-implementation 7ec6313, found before push.
- **F29 (fixed):** verify_all.ps1 did not regenerate docs/record-approval-list.md.
- **Environment note:** this PC's mypy is 1.16.1 with numpy 2.1.3; CI pins mypy 1.19.0 and numpy < 2. Here mypy reports one `no-any-return` in engine/latent_state.py:73, a file 7ec6313 does not touch. It is attributed to the local numpy 2 stubs, not confirmed against the CI environment; CI's mypy gate will show it.
- **Limit of the resolver:** it sees locators written "SSOT §n" (and the two SSOT-only fields). A bare "§n" that means the SSOT but lacks the prefix is not checked; the four known ones were prefixed this round.
- Unchanged: F2 → B-13 declared; F3, F7, F8, F10; F23 (Table 15 row order 2.F/2.G in the SSOT, cosmetic).

## Independent audit (end to end)

- **Baseline.** verify_all.ps1 on round 78's tip (1971c02) before any change: 401 passed, 1 skipped; build, extraction and consistency as in round 78. The D4 test failure in the old .verify.log predates commit 1971c02, which had fixed it.
- **Final tree, full routine** (numbers at the top of this file), run twice: the first run exposed F29.
- **Clean clone of f55e02c** (no v1.2 drafts, no corpus, no tracked SSOT copy: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` silent (in sync); `ssot_locators.py`: 236 registry locators, 0 problems against the committed index; pytest **399 passed, 11 skipped** (410 in all, as locally: 409 + 1; the skips are the nine draft-dependent checks, the index-freshness check and the validation module). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it.
- **Limits.** The same agent did the work and the audit, on one PC; rounds 78–79 have no CI run; the push needs the author's key; the second reader and the four reviewers are human steps this audit does not replace.

## Previous round (2026-11-27, round 78)

B-09 and B-18 closed; B-13 declared as OP-V12; blockers.json generates SSOT §30.1 and §32; SSOT corrections D1–D6, D12, D13; two Lean theorems. Details in git history (351cad2, 1971c02).

## Remaining tasks

### Next step (one at a time)

**Push apgi-implementation, then apgi-lean**, and confirm both CIs are green (apgi-implementation's lint gate now passes locally at the pinned ruff):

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

### Machine (next rounds)
**TC-26 remainder.** The H↔Pred crosswalk (p. 148), Tables 16, 17 and 19, the admissibility rules and the methods. Not started this round: the OSF text layer on pages 69–70 is split word by word and drops the private-use bracket glyphs, so each table needs its own page range, glyph map and row-splitting before `verify_table` can check it; a rushed registration would put unverified cells into the locked-record mirror.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).
**After the push:** observe both CIs; if apgi-implementation's mypy gate reports engine/latent_state.py:73, fix it there.

## Rating (1–100) against the SSOT

Initial (start of round 79: round 78 final, verified again at its tip 1971c02: 401 passed, 1 skipped; build and consistency as round 78) → final (this round, verified as stated above):
- Architecture 96 → 96: the resolver is one module with a committed index, used by CI and locally; no new structure otherwise.
- Mathematical correctness 94 → 94: no mathematical change.
- Specification coverage 99 → 99: F26 removed one deduction; TC-25, the rest of TC-26 and TC-01 approvals remain.
- Implementation 95 → 95: a lint failure that would have turned production CI red was fixed before push; behaviour unchanged.
- Proof completeness 89 → 89: open claims unchanged (CL-7, CL-26, CL-36 unresolved; CL-8, CL-46 assumed).
- Testing 98 → 98: 8 new cases, with planted faults for each anchor kind; the resolver does not see bare unprefixed § references.
- Reproducibility 93 → 94: the routine now regenerates everything the tests compare (approval list, section index), the index lets CI check locators without the draft, and the production lint gate was run at its pinned version. Rounds 78–79 are not pushed, so their CI is not observed.
- Documentation 95 → 96: every registry and source locator names the section it means, checked by machine.
- Publication readiness 80 → 80: blockers unchanged at 12 of 18; what is left is the author's filing and approvals, external review, the push, and fitting r_max.
- **Overall 94 → 94.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (SSOT tables, SSOT section index, extraction, generate_lean, lake build, consistency, release manifest, traceability, approval list, recovery and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

```powershell
cd C:\Claude\Projects\apgi-lake
# or: verification\verify_all.ps1 -Impl <apgi-implementation checkout at the pinned commit>
python verification\python\make_ssot_tables.py   # D10: SSOT registry-derived parts; re-pins SRC-SSOT-V12D
python verification\python\ssot_locators.py --write   # F26: section index for CI; lists any unresolved SSOT locator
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
