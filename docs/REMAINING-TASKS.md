# APGI verification: remaining tasks

State as of 2026-11-28 21:15 ET (round 81, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, now sha256 bb7dbab2…, pinned as SRC-SSOT-V12D; D14, D15 and D16 applied). Registry **spec 0.6.0**, thirteen files, registry hash 3c3e48ea… (Apgi/Spec.lean).

- Repositories, all `main` only:
  - apgi-lean: origin/main **77e86e8** (round 80 pushed by the author; its CI run not checked from here; 14b8dcb green in run 46192811167). Local, **not pushed**: d74992d (D16, §19 crosswalk), 4dac695 (release corpus), 515ed58 (OSF Table 17) and the round-81 docs commit.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 81 final checks (this PC, Windows, Python 3.12.9; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826): SSOT tables current; section index **240 registry locators, 0 problems**; release corpus **20 deposit files, 10 with a v1.2 draft, 0 uncited hits in the drafts, 0 pin problems**; extraction **174 verified, 0 failed** (start of round 162); `lake build --wfail`: **Build completed successfully (7248 jobs)**; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **445 passed, 1 skipped** (start of round 434 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report: 198 theorems axiom-audited, 343 of 344 test functions passed (one skipped). SSOT PDF rendered from bb7dbab2… passes `release_corpus.py --export`, and so does the copy now in `C:\Claude\Projects\ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf`.
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 80) → 93 (re-rated after this round's findings) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (round 80: 8). New: Competing-Theories, Supplementary-Materials (.xlsx). No draft yet: Advances, Figures, Glossary, Protocols, Protocols-JSON, Theoretical-Positioning, Thermodynamic-Grounding, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**; the three uncited hits of the v1.1 files (Competing-Theories 2 × KC-LAMBDA-THETA, Supplementary 1 × KC-LOOPGAIN-NO-TAU) are fixed in their drafts. The deposit files still without a draft carry no uncited hit.
- SSOT locators: **240 of 240** registry locators resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **22 pass, 3 partial (TC-01 approvals; TC-21: 10 deposit files without a draft; TC-26: Table 19, the p. 148 crosswalk, rules and methods), 1 not implemented (TC-25, application layer)**.
- OSF tables registered and PDF-verified: **5** (Tables 12, 13, 15, 16, 17) of the 6 TC-26 names; Table 19 remains.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (round 81 touched no Lean source; Spec.lean carries the new registry hash).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **338** (327 + 11 Table-17 rows), 0 approved (61a).

## Done this round (2026-11-28, round 81)

Author decisions taken at the start of the round (19:40): e-mail **dimitry@apgiframework.com** for every v1.2 document; **align** the Dynamical Formulation §19 table with SSOT §10; **make minimal fix drafts** of Competing-Theories and Supplementary Materials (registered canonical forms only).

**D16 applied** (backup .scratch/r81/APGI-SSOT.pre-D16.md): SSOT §1 author row "… · dimitry@apgiframework.com", both SSOT copies; SRC-SSOT-V12D re-pinned d701dfe0… → bb7dbab2…; the source-manifest revision note records D16. Rendered (pandoc in the VM, Edge on Windows): `Claude outputs/APGI-Single-Source-of-Truth-v1.2-draft-bb7dbab2.pdf` (sha256 2a5de896…), `--export` OK.

**Deposit-folder SSOT PDF replaced.** `ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf` was the a2293b40 rendering (sha256 8078c246…, byte-identical to `Claude outputs/…-a2293b40.pdf`, so nothing was lost) and failed `--export` ("rendered from draft a2293b409e6b…, current pin d701dfe0f8e5…"). It is now the bb7dbab2 rendering and passes. This closes the "copy the PDF" step of round 80 for the current draft.

**Dynamical Formulation §19 aligned** (git-ignored draft; backup .scratch/r81/APGI-Dynamical-Formulation.pre-r81.md; the draft is not a pinned source). Table 3 keeps 19 multi-scale steps in the SSOT §10 order: errors against the predictions made at the end of t − 1; z-scoring against windows that exclude εₜ and are separate from the uncertainty estimate; Πₜ from Σₜ₋₁; gains with the NE bound; gate, level salience, S_global; θ_eff read-out; hazard sampling from the existing S(t); allostatic step, decay and floor; r(t) as its own step; broadcast with the reset; leak; statistics with εₜ; action; predictions for t + 1; reservoir last. Every core row names its SSOT step. The intro now says the table follows SSOT §10 and MS §13. A sentence after Eq. 6 says the precision used at t comes from Σₜ₋₁. Four in-text step references renumbered: §6 "§19, Step 5" → 3, §16 "§19, Step 16" → 12, and two Math Spec references in §7 that were already wrong (somatic-marker composite MS Step 6 → 5; decay MS Step 13 → 12).

**Crosswalk and tests.** EQ-PIPE-1 `crosswalk.dynform_table3` maps the 19 rows to SSOT §10 (extensions: signed transform, synchrony gate, action, reservoir; SSOT step 15 not represented). test_pipeline_crosswalk.py +3: total and order-preserving; every draft row starts with the recorded text and cites exactly its mapped SSOT steps; Π before the statistics update, the decision before reset, leak, statistics, predictions and the reservoir. Planted fault: pointed at the pre-alignment backup, the row test fails at row 1.

**Competing-Theories v1.2 draft** (new, `docs/apgi-v-1-2/APGI-Competing-Theories.md`). Source: `C:\Claude\Projects\APGI-November-2026\APGI-Competing-Theories.docx` (22 Oct 2026 16:53, copied, sha256 3fa44982…), converted with pandoc 2.9 (gfm). Its words match the deposit PDF's text layer (token similarity 0.86; the differences are table reading order and link URLs; every probed passage occurs once in each). Changes: Eq. 4 is the canonical EQ-ALLO-1 form, θₜ₊₁ = max(θ_floor, θ₀ + [θₜ + η_θ·(Cₜ − Vₜ) + δ_reset·B(t) − θ₀]·e^(−dt/τ_θ)); the λ_θ gloss now defines τ_θ, the decay and θ_floor = 0 (SSOT EQ-ALLO-1; MS §13, Steps 11–12); version line "1.2 (working draft, unreleased)". Nothing else.

**Supplementary Materials v1.2 draft** (new, `docs/apgi-v-1-2/APGI-Supplementary-Materials.xlsx`). The deposit workbook (sha256 e1c117f0…) re-zipped with two parts changed: sheet P2-Parameter-Estimation cell E12 now reads "stability condition ((C_down·τ_Π)·(C_up·τ_Π)·γ_ψ² < 1; precision-coupling constants, MS §3.4)" (canonical form, author decision 2026-11-25), and docProps title "Version 1.2, working draft". The other 100+ package parts are byte-identical (checked); openpyxl opens all 46 sheets.

**release_corpus.py:** `draft_for()` accepts a draft of the deposit file's own name when the deposit file is not a PDF and has no .md draft; a PDF never counts as a draft. test_release_corpus.py +1 (tmp-dir cases). Result: 10 of 20 files with a draft, 0 uncited hits.

**TC-26, fourth slice: OSF Table 17 registered.** Falsification criteria by epistemic tier and severity, pp. 59–64 of the pinned SRC-OSF PDF, 11 rows, cells verbatim (taken from the v1.2 draft and verified against the PDF). Four rows are split by page breaks (59/60, 60/61, 61/62, 63/64) and registered as head and tail cells. The cut points were found by a search that requires the heads to fill the rest of the page exactly and the tails to open the next page. The glyph map is Table 16's plus two code points fixed by context: E0A3 = "~" ("~24 per site", "~3.2 Hz"; the draft writes "~") and U+02BC = "’" (the Google Docs PDF renderer writes U+02BC for the right single quote; the v1.1 Competing-Theories PDF does the same against its .docx). Extraction verified all 11 rows and the table on all six pages on the first run (174 verified, 0 failed). test_falsification_criteria.py, 7 tests: locked record; split rows; cross-references are Table 15 codes and Table 16 falsifiers; the two Severity-B rows; the v1.2 draft's copy; and F38 as an exact set. make_traceability.py renders the table; REQ-TC-21 and REQ-TC-26 limitations updated.

**Update plan** (docs/v1.2-update-plan.md) updated: §1 lists 10 drafts; §2.2 author line settled; §3 Dynamical Formulation done except F36; §4 Competing-Theories and Supplementary remaining items; §5 steps 1 and 3 done.

## Findings this round

- **F36 (open, author):** two multi-scale integration forms. Dynamical Formulation Eqs. 21–22 sum the level saliences into S_global and then apply the leak (S(t+1) = (1 − λ)·S(t) + λ·S_global(t)). Math Spec §13 "Multi-scale mode" and Eqs. 52–53 integrate per level and state that S_global "already integrates, so no second leaky step is applied". With Γ and Π_rel applied before integration in one and after it in the other, these are different models. Choose one for both documents or declare the Dynamical Formulation form a variant.
- **F37 (open, author):** Competing-Theories Eq. 1 calls the instantaneous drive uₜ; in the SSOT u(t) is the urgency read-out inside θ_eff and the drive is S_inst. Its Eq. 3 compares Sₜ with θₜ rather than θ_eff(t) (a minimal-core reading; state it if kept).
- **F38 (open, author):** OSF Table 17's row-level severity, read literally, disagrees with Table 15's per-code tier twice. The "Discrete (all-or-none) ignition" row (Severity A) cites Pred 6.A–6.C (Table 15: B, CE), and the "Interoceptive precision gates access" row (Severity A) cites Pred 1.F (Table 15: B; the known KC-OSF-TIER-1F, author decision: B governs). Either the Table 17 severity is a claim-level grade (then say so in Amendment 2) or the rows need the erratum that H4 gets. Recorded as an exact set in test_falsification_criteria.py; not added to known-conflicts.json, since acknowledging it is the author's step.
- **O1 (observation):** `C:\Claude\Projects\APGI-MD-1-1\APGI-Single-Source-of-Truth.md` (saved 2026-11-28 12:24, sha256 18951b65…) states registry 0.3.1: it is the source of the stale PDF of F30. `APGI-November-2026\APGI-Single-Source-of-Truth.docx` (25 Nov) also predates rounds 78–81. Neither is the pinned draft; label or delete them so they are not rendered again.
- Unchanged: F31 (task 22 target), F2 → B-13 declared, F3, F7, F8, F10, F23.

## Independent audit (end to end)

- **Baseline.** verify_all.ps1 on round 80's tip (77e86e8) before any change reproduced round 80 exactly: 434 passed, 1 skipped; validation 15/2; build green; extraction 162/0; consistency 3/0/0; locators 239/0. Only report timestamps changed (reverted).
- **Final tree, full routine** after all edits: numbers at the top of this file.
- **Clean clone of 515ed58** (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync (exit 0); `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **428 passed, 18 skipped** (446 in all, as locally: 445 + 1; the skips are the draft-, corpus- and validation-dependent checks). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it on push.
- **Planted faults:** the pre-alignment Dynamical Formulation table fails the row-citation test; release_corpus's new draft rule is tested on .md precedence, .xlsx acceptance and PDF refusal; Table 17's split cuts are checked twice (the builder's search and extraction's own head + tail join), and F38 is pinned as an exact set so a new discordance fails.
- **Limits.** The same agent did the work and the audit, on one PC; the seven local commits are not pushed, so CI has not run on them. The Competing-Theories draft is a pandoc conversion: its words were checked against the deposit PDF, its layout was not. The Table 17 glyph assignments E0A3 and U+02BC rest on context, as the earlier ones did. The second reader and the four reviewers are human steps this audit does not replace.

## Previous rounds

Round 80 (2026-11-28): release corpus defined and scanned; SSOT export check (F30, F35); OSF Table 16; 17/15-step crosswalk; F32–F34; D14, D15. Round 79: F26 closed (every SSOT locator resolves), gate commits, F28, F29. Round 78: B-09 and B-18 closed; B-13 declared as OP-V12; D1–D6, D12, D13. Details in git history (dbc3296, b9ef232, 60fa9f4, f55e02c, 351cad2).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then one decision: **F36** (which multi-scale integration form both documents use).

### Author (Owner: Uxod)
**F36.** Dynamical Formulation Eq. 22 (leak after aggregation) or Math Spec Eqs. 52–53 (per-level integration, no second leak): pick one or declare a variant.
**F38.** Table 17 severity vs Table 15 for Pred 6.A–6.C and 1.F: claim-level grade or erratum, in Amendment 2; then acknowledge it in known-conflicts.json.
**F37.** Competing-Theories uₜ (drive) vs SSOT u(t) (urgency); and whether its Eq. 3 should use θ_eff.
**Supplementary symbols.** Map ρ_S, η_B and λ_allo (sheet P2-Model-Parameters) to registry symbols and ranges, or register them.
**O1.** Label or remove the stale SSOT copies in APGI-MD-1-1 and APGI-November-2026.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**v1.2 documents.** Ten deposit files still have no draft (list above): decide carry-forward (re-versioned) or revision per file; the Competing-Theories conversion needs a layout pass before rendering.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1 or 4 data exist, file on OSF; give Claude the DOI and date.
**61a.** Review docs/record-approval-list.md (now 338 records), assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**TC-26 remainder.** Table 19 (Prediction Protocols, from p. 64 of the locked record onward; long, multi-page rows: same builder as Table 17), the H↔Pred crosswalk (p. 148), the admissibility rules and the methods.
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 80 as recorded → initial (round 80's tree re-rated with this round's findings: the Dynamical Formulation §19 order contradicted SSOT §10 and two of its Math Spec references were wrong; F36, F38 unrecorded; the deposit-folder PDF was stale) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one new helper in release_corpus.py and one more register table on the existing pattern.
- Mathematical correctness 94 → 94 → 94: no mathematical change; Competing-Theories now states the canonical threshold update.
- Specification coverage 99 → 98 → 99: Table 17 registered and verified; the Dynamical Formulation pipeline mapped and checked against SSOT §10; F36–F38 recorded. Table 19 still missing.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 89: open claims unchanged (CL-7, CL-26, CL-36 unresolved; CL-8, CL-46 assumed).
- Testing 98 → 98 → 98: 11 new tests, with planted faults for the row-citation rule and the draft rule.
- Reproducibility 95 → 95 → 95: the deposit-folder PDF now matches the pinned draft, and the clean-clone path is repeated; but the four round-81 commits are unpushed, so CI has not confirmed them.
- Documentation 96 → 96 → 96: update plan, report and this file current; the stale SSOT copies are named (O1).
- Publication readiness 80 → 79 → 81: 10 of 20 deposit files have a v1.2 draft, the v1.1 corpus hits are all fixed in drafts, the author line is settled and the deposit-folder SSOT PDF is current. Blockers stay 12 of 18.
- **Overall 94 → 93 → 94.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (SSOT tables, SSOT section index, release corpus, extraction, generate_lean, lake build, consistency, release manifest, traceability, approval list, recovery and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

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
