# APGI verification: remaining tasks

State as of 2026-11-29 01:10 ET (round 83, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 bb7dbab2…, pinned as SRC-SSOT-V12D; D14, D15 and D16 applied; unchanged this round). Registry **spec 0.6.0**, thirteen files, registry hash **7aa77883…** (Apgi/Spec.lean; was 8f03f414…, changed by the Appendix E items).

- Repositories, all `main` only:
  - apgi-lean: origin/main **b520dcf** (round 82, pushed by the author). **CI green on b520dcf and on 77bc571** (round 81): all five check runs succeeded on each (Lean `lake build --wfail` with the axiom audit, Python tests 3.11 and 3.12, the apgi-validation cross-check, the verification report; GitHub check-runs API, completed 03:10 and 02:01 UTC on 29 Nov). Local, **not pushed**: db985e0 (OSF Appendix E), 42f2645 (verify_all Lean fallback), 52372d8 (twin-test float fix) and the round-83 docs commit.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 83 final checks (this PC, Windows, Python 3.12.9; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826): SSOT tables current; section index **240 registry locators, 0 problems**; release corpus **20 deposit files, 10 with a v1.2 draft, 0 uncited hits, 0 pin problems**; extraction **231 verified, 0 failed** (start of round 215); `lake build --wfail` **Build completed successfully (7248 jobs)** (see Findings: the parallel build failed twice on this PC; the module-by-module build completed, and the routine's build then passed); consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **469 passed, 1 skipped** (start of round 453 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): 198 theorems axiom-audited, 367 of 368 test functions passed (one skipped). Final run 01:09–01:22 on 52372d8 plus the docs.
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 82) → 94 (re-rated) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged). No draft yet: Advances, Figures, Glossary, Protocols, Protocols-JSON, Theoretical-Positioning, Thermodynamic-Grounding, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**; the deposit files still without a draft carry no uncited hit.
- SSOT locators: **240 of 240** registry locators resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **22 pass, 3 partial (TC-01 approvals; TC-21: 10 deposit files without a draft; TC-26: the exclusion and admissibility rules and the methods), 1 not implemented (TC-25, application layer)**.
- OSF record registered and PDF-verified: **6 of the 6 TC-26 tables** (12, 13, 15, 16, 17, 19) **and the Appendix E concordance** (15 items). TC-26 still lists the exclusion and admissibility rules and the methods.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (round 83 touched no Lean source; Spec.lean carries the new registry hash).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **393** (378 + 15 Appendix E items), 0 approved (61a).

## Done this round (2026-11-29, round 83)

No author decision was pending for machine work, so the round took the machine item named in round 82: the Appendix E crosswalk. The author pushed round 82 (origin/main b520dcf) before the round started; CI is confirmed green on it and on round 81 (above), the first CI result confirmed from a session.

**TC-26, sixth slice: OSF Appendix E registered (db985e0).** "Hypothesis ↔ Prediction-Code Concordance", pp. 147–148 of the pinned SRC-OSF PDF: a lead-in sentence and 15 bulleted items "● H<n> ↔ <target>" (H1, H2 on p. 147; H3–H15 on p. 148), registered in hypotheses.json as OSF-AE, one record per item (h, target verbatim; codes read literally from the target). Items taken from the v1.2 draft and verified against the PDF (builder: .scratch/r83/build_ae.py). Two new options of `verify_table`, defaults unchanged so Tables 12–19 verify exactly as before: `row_prefixes` (the literal "●" and "↔" around the cells, matched in the source like a cell) and `header_repeats: false` (the lead-in sentence opens the list on its first page only); a split item is refused in a register with prefixes. All 15 items matched on the first pass and the items reproduce the list on both pages (231 verified, 0 failed). The v1.2 draft's Appendix E equals the v1.1 locked list.

**Tests.** test_concordance.py, 16 tests: locked record (15 items, pp. 147–148, record hashes); H1–H15 in order on their pages; codes are the target read literally (hand oracle, every code located in the text, no other code named); every code is a Table 15 code; the concordance equals the Table 12/13 Pred-ID cells except H5 (below); the tables the items name ("Table 12", "Table 13") hold those H numbers; the code-less items (H7 Bridge-T1, H10 τ-ordering at ℓ ≥ 2, H13 Math Spec §3, H15 no code) match their table cells; every number an item states (α_psy ≥ 10, ΔR² ≥ 0.05, ≥ 12 iEEG participants, 3-month CRS-R, ℓ ≥ 2, …) is stated by its Table 12/13, 15 or 19 rows; six planted faults on a synthetic text layer that runs in CI (number changed, item dropped, items swapped, "↔" missing, `header_repeats` true, split item), each failing as it should; the v1.2 draft's list. Planted faults on the real pinned text layer as well: 0.05 → 0.06 in H14, H9 dropped, H5/H6 swapped, the prefixes removed, and H5 "corrected" to 3.A–3.D each fail extraction. REQ-TC-26 limitation and test list updated; make_traceability renders the concordance; README and REPRODUCIBILITY name it.

**Twin-test float defect fixed (52372d8).** The clean-clone audit of 42f2645 failed one test of 470: `test_twins.py::test_drive_term_monotone_iff`, Hypothesis falsifying example z = 0.5, p₁ = 0.0, p₂ = 5e−324. Both products Π_rel·(|z| − m₀) round to −0.0, so the asserted strict float inequality fails, although `Apgi.driveTerm_strictAnti_of_lt` holds over ℝ; the test predates this round and could fail CI at random. The twin is now checked to be the correctly rounded exact product, the float values to be non-increasing, and the strict decrease on the exact rationals of the same inputs; the falsifying case is pinned with `@example`. The other strict float assertions in test_twins.py were reviewed: their inputs are bounded away from ties (gaps ≥ 0.05, `assume` guards).

**verify_all Lean fallback (42f2645). When the parallel `lake build --wfail` fails, verify_all now builds each module alone with `--wfail`, then the library, and reports the library build's exit code (see Findings).

## Findings this round

- **Twin-test float defect (fixed, machine):** above; no code or proof defect.
- **No new author finding.** Appendix E agrees with Tables 12, 13, 15 and 19 on every H number, every code-less target and every number it states, with one exception already on file: **H5 ↔ "Pred 3.A, 3.B, 3.D"** omits 3.C, which Table 12's H5 cell ("Pred 3.A–3.D (confirmatory)") includes. KC-OSF-TIER-H5 names this third reading, and the author decision of 2026-11-27 corrects the crosswalk to "H5 ↔ Pred 3.A–3.D" in Amendment 2 (B-14). It is now a machine-checked exact set (test_concordance.py, tied to the KC entry's note and decision); filing Amendment 2 does not change the locked PDF, so the test stays as it is.
- **Glyph map (observation).** `squash()` deletes the whole private-use range (U+E000–U+F8FF) as well as brackets and dashes. All six private-use glyphs in Appendix E stand for characters squash deletes, so there the map documents the reading and cannot change a result (a planted removal of E089 still verifies). The map carries weight only for glyphs that squash keeps (":", "+", "±", "~", "<", "↔", "’"), which is what round 82's "E1DC removed → 7.E fails" exercised. The OSF-AE note says so; the existing limitation (squashed comparison does not see dash or bracket differences) covers the rest.
- **Lake on this PC (observation, now handled).** In round 83 the parallel `lake build --wfail` failed twice with "failed to read file … .olean" (Mathlib and Lean-core .olean files, different ones each time) in Apgi.Dynamics, Apgi.Epistemic, Apgi.Core and Apgi.Extensions, none of which this round touched, and with no elaboration error. The PC has 7.5 GB of RAM, with 0.5–1.1 GB free during the builds. Building each module alone completed (about 5 minutes each, 7248 jobs in all), which supports the memory explanation; round 82's 0xC0000005 crash is probably the same. CI's runners build normally.
- Unchanged: F36, F37, F38, F39, O1, F31, F2 → B-13 declared, F3, F7, F8, F10, F23.

## Independent audit (end to end)

- **Baseline.** origin/main b520dcf equals local main at the start of the round; working tree clean; CI green on b520dcf.
- **Final tree, full routine:** numbers at the top of this file.
- **Clean clone of 52372d8** (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync (and test_traceability passes); `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **450 passed, 20 skipped** (470 in all, as locally: 469 + 1; the skips are the draft-, corpus- and validation-dependent checks, one more than round 82: the Appendix E draft copy). An earlier clean clone, of 42f2645, failed one test (the twin-test float defect, fixed in 52372d8). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it on push.
- **Limits.** The same agent did the work and the audit, on one PC. The round-83 commits are not pushed, so CI has not run on them. Appendix E's items come from the v1.2 draft; verification compares squashed text, so a dash or bracket difference between draft and PDF would not be seen, as for Tables 12–19. The full Lean build of round 83 ran module by module, not in one parallel run.

## Previous rounds

Round 82 (2026-11-28): draft-table separator defect fixed; OSF Table 19; F39. Round 81: D16; deposit-folder SSOT PDF replaced; Dynamical Formulation §19 aligned to SSOT §10; v1.2 drafts of Competing-Theories and Supplementary Materials; OSF Table 17; F36–F38, O1. Round 80: release corpus defined and scanned; SSOT export check (F30, F35); OSF Table 16; 17/15-step crosswalk; F32–F34; D14, D15. Round 79: F26 closed, gate commits, F28, F29. Round 78: B-09 and B-18 closed; B-13 declared as OP-V12; D1–D6, D12, D13. Details in git history (b520dcf, 77bc571, 77e86e8, dbc3296, b9ef232, 60fa9f4, f55e02c, 351cad2).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (four commits: db985e0, 42f2645, 52372d8 and the round-83 docs commit) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then one decision: **F36** (which multi-scale integration form both documents use).

### Author (Owner: Uxod)
**F36.** Dynamical Formulation Eq. 22 (leak after aggregation) or Math Spec Eqs. 52–53 (per-level integration, no second leak): pick one or declare a variant.
**F38.** Table 17 severity vs Table 15 for Pred 6.A–6.C and 1.F: claim-level grade or erratum, in Amendment 2; then acknowledge it in known-conflicts.json.
**F39.** Table 15 thresholds missing from Table 19 (six rows): state that Table 15 governs, or add them to the v1.2 Table 19.
**F37.** Competing-Theories uₜ (drive) vs SSOT u(t) (urgency); and whether its Eq. 3 should use θ_eff.
**Supplementary symbols.** Map ρ_S, η_B and λ_allo (sheet P2-Model-Parameters) to registry symbols and ranges, or register them.
**O1.** Label or remove the stale SSOT copies in APGI-MD-1-1 and APGI-November-2026.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**v1.2 documents.** Ten deposit files still have no draft (list above): decide carry-forward (re-versioned) or revision per file; the Competing-Theories conversion needs a layout pass before rendering.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1 or 4 data exist, file on OSF; give Claude the DOI and date.
**61a.** Review docs/record-approval-list.md (now 378 records), assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**TC-26 remainder.** The exclusion and data-admissibility rules, then the methods. Starting points in the v1.2 draft (locate each in the pinned PDF before registering): Table 3 "Protocol-Specific Sample Sizes" (§3.1.2, its Exclusion criteria column), the two "Data-Admissibility Gate (EEG Trial Rejection Threshold)" subsections (Protocol 1 and Protocol 6) and "Exclusion thresholds" (Protocol 6). Prose rules need a register shape of their own (a rule per sentence or per bullet with page evidence); list-shaped items can use `row_prefixes`.
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 82 as recorded → initial (round 82's tree re-rated with this round's findings: CI now confirmed green on b520dcf and 77bc571; a flaky twin test; the parallel Lean build is fragile on this PC; the glyph map is inert for squash-deleted glyphs) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one more register on the existing pattern, with two opt-in verify_table options rather than a second verifier.
- Mathematical correctness 94 → 94 → 94: no mathematical change.
- Specification coverage 99 → 99 → 99: Appendix E registered and cross-checked; the exclusion and admissibility rules and the methods remain.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 89: open claims unchanged (CL-7, CL-26, CL-36 unresolved; CL-8, CL-46 assumed).
- Testing 98 → 97 → 98: round 82's tree carried a twin test that float underflow could fail at random (found by this round's clean clone); fixed and pinned, plus 16 tests, with six planted faults running in CI on a synthetic text layer and five on the real one.
- Reproducibility 95 → 96 → 96: CI is confirmed green on the last two pushes, which round 82 could not show; the local Lean build needed the module-by-module path, now automatic in verify_all; round 83 itself is local.
- Documentation 96 → 96 → 96: report, README, REPRODUCIBILITY and this file current.
- Publication readiness 81 → 81 → 81: no deposit file changed. Blockers stay 12 of 18.
- **Overall 94 → 94 → 94.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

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

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
