# APGI verification: remaining tasks

State as of 2026-11-29 02:30 ET (round 84, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 bb7dbab2…, pinned as SRC-SSOT-V12D; D14, D15 and D16 applied; unchanged this round). Registry **spec 0.6.0**, thirteen files, registry hash **c87a4d6c…** (Apgi/Spec.lean; was 7aa77883…, changed by the round-84 registers).

- Repositories, all `main` only:
  - apgi-lean: origin/main **de80056** (round 83, pushed by the author). **CI green on de80056**: all five check runs succeeded (Lean `lake build --wfail` with the axiom audit, Python tests 3.11 and 3.12, the apgi-validation cross-check, the verification report; GitHub check-runs API, completed 06:32–06:34 UTC on 29 Nov). Local, **not pushed**: b64da20 (exclusion and admissibility rules) and the round-84 docs commit.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 84 final checks (this PC, Windows, Python 3.12.9; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 01:54–02:16 on the registers, tests and generated files of b64da20): SSOT tables current; section index **240 registry locators, 0 problems**; release corpus **20 deposit files, 10 with a v1.2 draft, 0 uncited hits, 0 pin problems**; extraction **268 verified, 0 failed** (start of round 231); `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback needed; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **519 passed, 1 skipped** (start of round 469 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): 198 theorems axiom-audited, 392 of 393 test functions passed (one skipped). Clean clone of b64da20: **492 passed, 28 skipped** (below).
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 83) → 94 (re-rated) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged). No draft yet: Advances, Figures, Glossary, Protocols, Protocols-JSON, Theoretical-Positioning, Thermodynamic-Grounding, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**; the deposit files still without a draft carry no uncited hit.
- SSOT locators: **240 of 240** registry locators resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **22 pass, 3 partial (TC-01 approvals; TC-21: 10 deposit files without a draft; TC-26: the methods), 1 not implemented (TC-25, application layer)**.
- OSF record registered and PDF-verified: the **6 TC-26 tables** (12, 13, 15, 16, 17, 19), **the Appendix E concordance** (15 items), **Table 3** (8 rows) and **the exclusion and data-admissibility rules** (7 passages, 21 records). TC-26 still lists the methods.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (round 84 touched no Lean source; Spec.lean carries the new registry hash).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **422** (393 + 8 Table 3 rows + 21 rule records), 0 approved (61a).

## Done this round (2026-11-29, round 84)

No author decision was pending for machine work, so the round took the machine item named in round 83: the TC-26 exclusion and data-admissibility rules. The author pushed round 83 (origin/main de80056) before the round started; CI is green on it.

**TC-26, seventh slice: exclusion and admissibility rules registered (b64da20).** All passages located in the pinned SRC-OSF PDF before registering; every one equals the v1.2 draft. Builders: .scratch/r84/build_t3.py, build_rules.py, merge.py.
- **OSF-T3**, Table 3 "Protocol-Specific Sample Sizes", pp. 18–22, columns Protocol, Population, N (target), Power basis, Exclusion criteria; 8 rows (Protocols 0–7), three split by page breaks (P0 18/19, P6 20/21, P7 21/22; the split points found in squashed text and mapped back to the cells). Two private-use glyphs new in this table, fixed by context and recorded in the table's map note: **E098 = '>'** (the five rejection thresholds ">30% trial rejection", "(>25% error)", ">10% fMRI volumes", ">30% EEG trial rejection", ">30% trials with interictal discharges") and **E0A2 = '≈'** ("≈21/tertile", 62/3 = 20.7). Both are characters squash keeps, so the map carries weight here: a planted removal of E098 fails extraction.
- **Seven prose-rule registers**, table `shape` "prose" with an empty header, one record per sentence (per bullet for §4.2.1 with `row_prefixes` "●", per lettered clause for §4.3.2 with `clause` and `heading` cells), each verified to reproduce its passage between a start and an end anchor, so a rule cannot be dropped or invented: OSF-R421 (§4.2.1, the artifact-rejection and participant-gate bullets, p. 67), OSF-R432 (§4.3.2 outlier and influential-observation policy, lead-in and (a)–(e), p. 71), OSF-R-ADM1 (Protocol 1 Data-Admissibility Gate, p. 91; its end anchor opens p. 92), OSF-R-TRT1 (Protocol 1 trial rejection threshold, p. 97), OSF-R-AG4 (Protocol 4 artifact gating, p. 110), OSF-R-ADM6 (Protocol 6 Data-Admissibility Gate, p. 122), OSF-R-EXC6 (Protocol 6 exclusion thresholds, p. 125). The existing `verify_table` needed no change: an empty header and two anchors give the prose shape.
- Extraction **268 verified, 0 failed** (231 + 8 tables + 29 records), on the first full pass.

**Tests.** test_admissibility.py, 25 functions (50 cases), plus osf_power.py (exact noncentral-t power by numerical integration in mpmath, already pinned in requirements.txt; Fisher z; the one-df F test as a squared noncentral t with λ = f²N): record hashes and verified status for all eight registers; shapes, ids, pages; split rows join; Table 3's protocols are Table 19's in order; Table 3's sample sizes are the Table 12 Min n cells (P0 115; P1 62/48; P3 40/36; P4 64/55/48; P5 44/36; P6 20/12; P7 110); **every power statement of Table 3 recomputes** (14 cases): Fisher-z n = 114.4 → 115 (P0); smallest one-sample/paired-t N for 0.80 = 59 (P1), 34 (P3), 55 (P4); power 0.697 at N = 48 (P1, stated 0.70), 0.735 at N = 48 (P4, 0.74); tertiles 0.296 and 0.137 (stated 0.30, 0.14), 112 per tertile for 0.80; r = 0.40 at N = 36: 0.682 (≈ 0.68); P5 0.943/0.900/0.831 (0.94/0.90/0.83); P7 f² = 0.0769 (≈ 0.077), power 0.682 at N = 80 and 0.634 at N = 72 (≈ 0.68, ≈ 0.63; insensitive to the number of covariates). The design is the test's reading, stated beside each case, not the record's; the record names it only for P0 (Fisher z) and P3 (paired t). Enrollment arithmetic (62 × 0.95 = 58.9 → 59; 36/40; 64 × 0.85 = 54.4, F44); the participant gate is "> 30%" (strict) in all eleven records that state it and no other EEG percentage occurs; 150 µV in all five amplitude records, ±200 µV always an alert; ICLabel 0.80/0.8; ±500 ms and |z| > 6; cross-references (§4.3.2(a) → §4.2.1 and §Protocol 6; the gates → §4.2.1) resolve; F40–F45 pinned; seven synthetic-text-layer faults that run in CI (threshold changed, sentence dropped, unregistered rule in the source, sentences swapped, clause relabelled, bullet marker missing, a Table 3 cell edit inside a split row); the v1.2 draft's Table 3 and passages equal the record (local only). Planted faults on the real pinned text layer as well (.scratch/r84/faults.py), 12 of 12 caught: ADM6 30% → 25%, ADM1 150 → 100 µV, EXC6 ±500 → ±250 ms, R432 (b) relabelled (c), T3 P6 ">30%" → ">20%", a dropped sentence, swapped sentences, an invented sentence, E098 removed from the map, the "●" prefix removed, ADM1's end marker sought on p. 91, and a moved P0 split whose head and tail still join. REQ-TC-26 limitation and test list updated; make_traceability renders Table 3 and the rule registers; README and REPRODUCIBILITY name them.

## Findings this round

Six divergences inside the locked record, each pinned by a test in test_admissibility.py with the record's own words. None is fixed here: the locked PDF is evidence, and the corrections belong in Amendment 2 or the v1.2 draft (author).
- **F40 (medium): which trials count toward Protocol 6's 30%.** Table 3 ("> 30% trials with interictal discharges", p. 20/21) and the Protocol 6 exclusion thresholds (p. 125) count only interictal-discharge trials; the Protocol 6 gate (p. 122) rejects trials with a discharge within ±500 ms *or* a channel |z| > 6 and applies the 30% gate to rejected trials, as §4.3.2(a) (p. 71) does. A participant with 20% discharge trials and 15% |z| > 6 trials is kept under the first reading and excluded under the second.
- **F41 (medium): Protocol 4 gates per session.** "A session with > 30% trial rejection fails the Data-Admissibility Gate" (p. 110), in a crossover design, while the gate elsewhere is participant-level and "applied uniformly across all EEG-dependent protocols" (p. 91; §4.3.2(b), p. 71). What a failed session means for the participant (both arms excluded, or that arm only) is not stated.
- **F42 (low): wrong section reference.** The Protocol 1 trial rejection threshold (p. 97) says the 30% value is "defined by the Data-Admissibility Gate (§3.5.2)"; §3.5.2 is the Statistical Discordance Resolution Protocol (p. 50), which presupposes admissible data but defines no threshold. The gate is defined in the Protocol 1 subsection (p. 91) and §4.2.1 (p. 67).
- **F43 (low): "no further trial-level trimming".** §4.3.2(a) allows trial rejection only by the 150 µV criterion, the iEEG rule and the RT rule, "unless a protocol body specifies otherwise", then "No further trial-level trimming is permitted." The Protocol 1 gate and threshold (protocol bodies) add ICLabel muscle > 0.80; §4.2.1, not a protocol body, adds muscle detection by high-frequency power (> 3 SD) and the respiratory-phase exclusion from HEP analysis (p. 66). Whether artifact detection counts as trimming is not stated.
- **F44 (low): Protocol 4 attrition arithmetic.** "N = 55 analyzable; N = 64 enrolled to absorb 15% attrition": 64 × 0.85 = 54.4 < 55. 64 absorbs 14.1%; 15% needs 65. (Protocol 1's 62 for 59 at ~5% is consistent: 58.9 → 59.)
- **F45 (low): Table 3 names the gate for three protocols.** The gate applies to all EEG-dependent protocols (p. 91), and §4.2.1 makes HEP processing binding for Protocols 0, 1, 4, 5 and 7 (p. 66); Table 3's Exclusion criteria cells name the 30% gate for Protocols 1, 4 and 6 only (Protocol 7 lists "severe movement artifacts" without a threshold). Either the column is not exhaustive (say so) or rows 0, 5 and 7 omit it.
- **No numeric error in Table 3's power statements.** All 14 recompute to their stated precision under the textbook designs.
- Unchanged: F36, F37, F38, F39, O1, F31, F2 → B-13 declared, F3, F7, F8, F10, F23.

## Independent audit (end to end)

- **Baseline.** origin/main de80056 equals local main at the start of the round; working tree clean; CI green on de80056.
- **Final tree, full routine:** numbers at the top of this file. The parallel Lean build passed this time without the module-by-module fallback.
- **Clean clone of b64da20** (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **492 passed, 28 skipped** (520 in all, as locally: 519 + 1; eight more skips than round 83, exactly the eight v1.2-draft comparisons of test_admissibility.py). `lake build` was not repeated in the clone (it needs the Mathlib build cache); CI repeats it on push.
- **Limits.** The same agent did the work and the audit, on one PC. The round-84 commits are not pushed, so CI has not run on them. Records come from the v1.2 draft and verification compares squashed text, so a dash or bracket difference between draft and PDF would not be seen (as for Tables 12–19). The power recomputations rest on the designs the test names; a different design reading (e.g. a mixed model for Protocol 4) could give other numbers, and none is the record's claim. The findings F40–F45 are readings of the record's text; the author decides whether each is a defect.

## Previous rounds

Round 83 (2026-11-29): OSF Appendix E; twin-test float defect fixed; verify_all Lean fallback. Round 82: draft-table separator defect fixed; OSF Table 19; F39. Round 81: D16; deposit-folder SSOT PDF replaced; Dynamical Formulation §19 aligned to SSOT §10; v1.2 drafts of Competing-Theories and Supplementary Materials; OSF Table 17; F36–F38, O1. Round 80: release corpus defined and scanned; SSOT export check (F30, F35); OSF Table 16; 17/15-step crosswalk; F32–F34; D14, D15. Round 79: F26 closed, gate commits, F28, F29. Round 78: B-09 and B-18 closed; B-13 declared as OP-V12; D1–D6, D12, D13. Details in git history (de80056, b520dcf, 77bc571, 77e86e8, dbc3296, b9ef232, 60fa9f4, f55e02c, 351cad2).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (two commits: b64da20 and the round-84 docs commit) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then one decision: **F40** (which trials count toward Protocol 6's 30% gate), because it changes who is analysed.

### Author (Owner: Uxod)
**F40.** Protocol 6: does the 30% gate count all rejected trials (discharge or |z| > 6, as the gate and §4.3.2(a) say) or discharge trials only (Table 3, Exclusion thresholds)? Fix the other wording in Amendment 2 / the v1.2 draft.
**F41.** Protocol 4: state the consequence of a failed session (participant excluded, or that arm only).
**F42–F45.** §3.5.2 reference → the Protocol 1 gate; whether §4.2.1 artifact detection is exempt from "no further trimming"; 64 → 65 enrolled or "≈ 14%"; Table 3 gate wording for Protocols 0, 5 and 7. One edit each, in Amendment 2 or the v1.2 draft.
**F36.** Dynamical Formulation Eq. 22 (leak after aggregation) or Math Spec Eqs. 52–53 (per-level integration, no second leak): pick one or declare a variant.
**F38.** Table 17 severity vs Table 15 for Pred 6.A–6.C and 1.F: claim-level grade or erratum, in Amendment 2; then acknowledge it in known-conflicts.json.
**F39.** Table 15 thresholds missing from Table 19 (six rows): state that Table 15 governs, or add them to the v1.2 Table 19.
**F37.** Competing-Theories uₜ (drive) vs SSOT u(t) (urgency); and whether its Eq. 3 should use θ_eff.
**Supplementary symbols.** Map ρ_S, η_B and λ_allo (sheet P2-Model-Parameters) to registry symbols and ranges, or register them.
**O1.** Label or remove the stale SSOT copies in APGI-MD-1-1 and APGI-November-2026.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**v1.2 documents.** Ten deposit files still have no draft (list above): decide carry-forward (re-versioned) or revision per file; the Competing-Theories conversion needs a layout pass before rendering.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1 or 4 data exist, file on OSF; give Claude the DOI and date.
**61a.** Review docs/record-approval-list.md (now 422 records), assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**TC-26 remainder.** The methods (the protocol bodies' design, procedure and analysis-plan sections). Locate each passage in the pinned PDF first; the prose shape of round 84 (empty header, start and end anchors, a record per sentence) and `row_prefixes` for lists cover them without a verifier change. Then TC-26 passes on the record side; comparing analysis code with it stays with the application layer (TC-25).
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 83 as recorded → initial (round 83's tree re-rated with this round's findings: CI green on de80056; six divergences in the locked record's admissibility rules, none in this repository's code or proofs) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: a prose register shape from the existing verifier (empty header, two anchors), no second verifier.
- Mathematical correctness 94 → 94 → 94: no mathematical change; Table 3's 14 power statements recompute.
- Specification coverage 99 → 99 → 99: Table 3 and the exclusion and admissibility rules registered and cross-checked; the methods remain.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 89: open claims unchanged (CL-7, CL-26, CL-36 unresolved; CL-8, CL-46 assumed).
- Testing 98 → 98 → 98: 25 test functions (50 cases), a power module with exact noncentral t, seven planted faults in CI and twelve on the real text layer.
- Reproducibility 96 → 96 → 96: CI green on round 83; the parallel Lean build passed; round 84 itself is local.
- Documentation 96 → 96 → 96: report, README, REPRODUCIBILITY and this file current.
- Publication readiness 81 → 81 → 81: no deposit file changed; six new author items (F40–F45) for Amendment 2. Blockers stay 12 of 18.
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

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
