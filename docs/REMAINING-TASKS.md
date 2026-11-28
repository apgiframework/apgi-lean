# APGI verification: remaining tasks

State as of 2026-11-28 17:30 ET (round 80, closed after the author's decisions on D14 at 16:00 and the author name at 16:43). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, now sha256 d701dfe0…, pinned as SRC-SSOT-V12D; D14 and D15 applied). Registry **spec 0.6.0**, thirteen files, registry hash in Apgi/Spec.lean.

- Repositories, all `main` only (pushed by the author on 2026-11-28):
  - apgi-lean: origin/main 14b8dcb; CI **green** (run 46192811167; 12a6279 in 46188609250, 265f6ff in 46187153676). Local, **not pushed**: 60fa9f4 (D15) and 04c39f8 (docs).
  - apgi-implementation: origin/main **1078826** (B-13 pin 7ec6313 plus the lint fix); CI **green** (run 46172623145), including the mypy gate.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 80 final checks (this PC, Windows, Python 3.12.9; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, after D14): SSOT tables current; section index **239 registry locators, 0 problems**; release corpus **20 deposit files, 8 with a v1.2 draft, 0 uncited hits in the drafts, 0 pin problems** (exit 0); extraction **162 verified, 0 failed**; `lake build --wfail`: **Build completed successfully (7248 jobs)**; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **434 passed, 1 skipped** (start of round: 409 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report: 198 theorems axiom-audited. SSOT PDF rendered from d701dfe0… passes `release_corpus.py --export`; the copy in the ZENODO folder (rendered from a2293b40…, before D15) fails it with "rendered from draft a2293b409e6b…, current pin d701dfe0f8e5…". apgi-implementation `mypy .` clean at the CI pins (also green in its CI).
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 79, as recorded) → 93 (re-rated after this round's audit findings) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (new, docs/v1.2-release-corpus.md): **8 of 20** v1.1 deposit files have a v1.2 working draft (Dynamical Formulation, Mathematical Specifications, Notation Appendix, OSF Pre-registration, Papers 1–4); the SSOT and the Specifications draft have no v1.1 deposit file. No draft yet: Advances, Competing-Theories, Figures, Glossary, Protocols, Protocols-JSON, Theoretical-Positioning, Thermodynamic-Grounding, Supplementary-Materials, References.bib, README, CHANGELOG.
- Corpus-pattern hits in the v1.2 drafts (TC-21 wants 0 in the release corpus): **0 uncited** (after D14), 6 cited (the SSOT names the retired forms to forbid them). Start of round: 3 uncited by the same rule (two in the Notation Appendix draft, F32; one in the SSOT, D14). In the v1.1 files still without a draft: 3 uncited (Competing-Theories 2 × KC-LAMBDA-THETA; Supplementary Materials 1 × KC-LOOPGAIN-NO-TAU).
- SSOT locators: **239 of 239** registry locators resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 Tables 17 and 19), 1 not implemented (TC-25, application layer)** (TC-21 pass → partial: see below).
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (round 80 touched no Lean source).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections (KC-OSF-TIER-1F, KC-OSF-TIER-H5). Records: 327, 0 approved (61a).

## Done this round (2026-11-28, round 80)

**Release corpus (new).** `verification/python/release_corpus.py` defines the v1.2 release corpus as the v1.1 Zenodo deposit (DOI 10.5281/zenodo.23551315; its SHA256SUMS file committed verbatim as `verification/data/zenodo-v1.1-SHA256SUMS.txt`, 20 files) plus the v1.2 working drafts. Per deposit file it reports the v1.2 draft (if any) and its sha256, the source-manifest record that pins the v1.1 file, and corpus-pattern hits in the draft and, with `--zenodo DIR`, in the v1.1 file. A hit is *cited* when the pattern's own ID is written within 160 characters of the match (the text names the retired form to forbid it); every other hit is a defect. Every PDF source pin must be a deposit file or carry a `deposit` note saying why not. Output: `verification/reports/v12-release-corpus.json`, `docs/v1.2-release-corpus.md`; `verify_all.ps1` runs it after the section index. test_release_corpus.py: 12 tests, including planted faults (another pattern's ID nearby, the ID out of the window, an undeclared foreign pin, a deposit note on a real deposit pin, a defect inside a .zip member).

**SSOT export check (F30).** `release_corpus.py --export FILE.pdf` checks a PDF rendering of the SSOT against the committed section index: it must state the current registry version and carry every numbered section title and every registered equation ID. The `APGI-Single-Source-of-Truth.pdf` found today in `C:\Claude\Projects\ZENODO` (sha256 617384f0…, 60 pages, saved 2026-11-28 12:24) **fails**: it states registry 0.3.1 (current 0.6.0) and lacks §1 Document control and §32 Gate records. A token-level diff against the pinned draft (similarity 0.81) shows an export from before roughly round 40: r_max "100 is a software placeholder", PD-LOOP-GAIN xfailed, 116 pytest, 39 of 39 extractions, open blockers that are now closed, no OP-V12, none of D1–D13. It is not in the v1.1 SHA256SUMS. A fresh rendering of the pinned draft (pandoc → Edge) passes the same check: `Claude outputs/APGI-Single-Source-of-Truth-v1.2-draft-5f11f6fd.pdf` (53 pages, sha256 14046cf2…); superseded after D14 by the a2293b40 rendering below).

**Notation Appendix v1.2 draft (F32, fixed; approved class of draft edit, backup in .scratch/r80).** The γ_NE row said "Sign estimated (default > 0; …)" and "ℝ; default > 0", against SSOT R6 and the v1.2 Math Spec draft (no default sign, prior symmetric about 0). Now "Sign estimated (Mathematical Specification §4.4); no default sign, prior symmetric about 0 (SSOT R6)" and "ℝ; no default sign". One line; the draft is not pinned.

**source-manifest.json (F33, fixed).** `release.concept_doi` held 10.5281/zenodo.23551315, which is the v1.1 version DOI (D13 corrected the SSOT, not this record). Now `doi` 23551315, `concept_doi` 21632263, plus the committed SHA256SUMS path and hash. SRC-ADVANCES carries a `deposit` note: it pins the 23-page v1.0 APGI-Advances (f27876a7…), not the 46-page v1.1 deposit file (00f6509e…); no registry entry cites it.

**Task 22 (F31).** The sentence task 22 removes ("Biological overhead ≈ 1.7 × 10³ … κ = 100 ÷ 0.06", p. 13) is in the v1.0 Advances only. The v1.1 deposit's APGI-Advances.pdf has no match for "overhead" or "1.7 × 10" on any of its 46 pages and no KC-KAPPA-OVERHEAD hit. The B-16 decision text is the author's and is unchanged; the evidence is added to B-16's artifacts. Author: confirm task 22 is satisfied by the v1.1 file.

**TC-21 re-rated pass → partial.** Its earlier "pass" scanned only the folders configured for extraction. Against the release corpus defined above it is partial: at that point 1 uncited hit in the v1.2 drafts (removed by D14, below) (the SSOT sentence "The dimensionless “overhead ≈ 1.7 × 10³” is R_L under a deprecated meaning of κ (task 22)" names no pattern ID), 12 deposit files without a draft, and 2 KC-LAMBDA-THETA hits in the v1.1 Competing-Theories file.

**TC-26, third slice: OSF Table 16 registered.** The framework-level falsifiers F1, F2 and F_res (pp. 58–59 of the pinned SRC-OSF PDF; the F_res row is split by the page break and registered as head and tail cells) are in `hypotheses.json` `registers` as OSF-T16, cells verbatim, with the same private-use glyph map as Tables 12, 13 and 15. Extraction verified all three rows and the table on the first run (162 verified, 0 failed). test_framework_falsifiers.py: 6 tests (locked record, ID cells, split row, F2's ΔBIC ≤ 0 rule, the v1.2 draft's copy, the SSOT §21.2 condensation).

**17-step vs 15-step pipeline (crosswalk).** The Math Spec v1.2 draft §13 Table 3 has 17 rows (minimal loop 1–4 and 6–16, extensions 5 and 17); SSOT §10 has 15 steps (it merges somatic marker and β_DA into step 5, the threshold step into 10, statistics and predictions into 14, and adds acquisition, the refractory update and logging). EQ-PIPE-1 now carries the crosswalk, titles verbatim from both drafts; test_pipeline_crosswalk.py (6 tests) checks it is total, order-preserving, has a 15-step minimal loop, keeps ignition before the threshold step, reset and accumulation, and matches the drafts' row titles. The "17-step" order of the proposed SSOT (CL-33) stays rejected; it is a different order from Table 3.

**Production mypy gate (environment note of round 79, resolved).** In a fresh venv at the CI pins (mypy 1.19.0, numpy 1.26.4, `pip install -e ".[all]"`), `mypy .` at 1078826 reports no issues in 105 files. The round-79 `no-any-return` at engine/latent_state.py:73 came from the local numpy 2 stubs.

**After the author's approval (16:00).**
- **D14 applied** (backup .scratch/r80/APGI-SSOT.pre-D14.md): SSOT §15.1 now ends the overhead sentence with "(corpus pattern KC-KAPPA-OVERHEAD)" in place of "(task 22)", in both SSOT copies; SRC-SSOT-V12D re-pinned 5f11f6fd… → a2293b40…; source-manifest revision note records D14. The last uncited hit in the drafts is gone.
- **Dynamical Formulation v1.2 draft (F34, fixed; backup .scratch/r80/APGI-Dynamical-Formulation.pre-r80b.md):** Eq. 31 now reads P(B(t) = 1) = 1 − exp(−r_max·Bₜ·dt), Bₜ = σ(γ_sig·Δ(t)); Eq. 32 samples Bernoulli(1 − exp(−r_max·Bₜ·dt)); §19 Table 3 step 15 likewise; "the 17-step canonical pipeline (Mathematical Specification §13)" now reads "the canonical pipeline (Mathematical Specification §13, Table 3; 15-step core, SSOT §10)". Bₜ means the propensity everywhere, as in the SSOT, Math Spec and Notation Appendix. Eq. 38 was left as is: the text already names it the trial-window form. The §19 step order is not changed: aligning it or declaring a variant is the author's choice (update plan §3).
- **Export check strengthened (F35, fixed):** version and headings alone could not tell two drafts apart after a one-sentence edit such as D14, so the ZENODO PDF would still have passed. `--export` now also requires the statement "SSOT draft sha256 <hash>" equal to the SRC-SSOT-V12D pin; the rendering puts it in the subtitle. New rendering: `Claude outputs/APGI-Single-Source-of-Truth-v1.2-draft-a2293b40.pdf` (53 pages, sha256 8078c246…).
- **.xlsx scanning:** release_corpus.py now scans the sheet XML and shared strings of an .xlsx, so the Supplementary Materials hit (sheet P2-Parameter-Estimation, retired loop-gain form) is reported by machine.
- **D15 (author decision, 16:43; backup .scratch/r80/APGI-SSOT.pre-D15.md):** the author's name is spelled "Dimitry Pesochin", as in all 20 v1.1 files and the other v1.2 drafts. SSOT §1 (both copies) now reads "Dimitry Pesochin"; this reverses the spelling part of D1. SRC-SSOT-V12D re-pinned a2293b40… → d701dfe0…. No other repository or draft used "Dmitry". New rendering: `Claude outputs/APGI-Single-Source-of-Truth-v1.2-draft-d701dfe0.pdf` (sha256 0e0fbf7a…). The strengthened export check caught the one-word change in the copied PDF, as intended.
- `--export` reports a missing file instead of a traceback. Tests: +3 (missing file, .xlsx, the draft-hash cases inside the export test).

## Findings this round

- **F30 (closed by the author):** stale SSOT PDF in the v1.1 deposit folder, replaced by the v1.2 rendering.
- **F31 (open, author):** task 22 targets a file that is not the v1.1 deposit.
- **F32 (fixed):** Notation Appendix v1.2 draft γ_NE default sign.
- **F33 (fixed):** DOI roles in source-manifest.json.
- **D14 (applied, author-approved 2026-11-28 16:00):** see above.
- **D15 (applied, author decision 2026-11-28 16:43):** author name spelled Dimitry Pesochin.
- **F34 (fixed):** Dynamical Formulation draft used Bₜ for the per-step probability.
- **F35 (fixed):** the export check could not tell drafts with identical headings apart.
- Unchanged: F2 → B-13 declared; F3, F7, F8, F10; F23.

## Independent audit (end to end)

- **Baseline.** verify_all.ps1 on round 79's tip (6c51961) before any change: 409 passed, 1 skipped; validation 15 passed, 2 skipped; build, extraction (158/0), consistency (3/0/0) and locators (236/0) as round 79. Only extraction.json's timestamp changed.
- **Final tree, full routine,** run twice (the second after the crosswalk and B-16 edits); numbers at the top of this file.
- **Clean clone of dbc3296** (first pass) (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 239 registry locators, 0 problems against the committed index; `release_corpus.py` keeps the committed report; pytest **417 passed, 16 skipped** (433 in all, as locally: 432 + 1; the skips are the draft-, corpus- and validation-dependent checks). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it.
- **Clean clone after D14:** clean clone of b9ef232 (no drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 239 registry locators, 0 problems; pytest **419 passed, 16 skipped** (435 in all, as locally: 434 + 1). `lake build` not repeated in the clone; the local `--wfail` build covers the same sources, and CI repeats it on push.
- **Defects the tools caught this round:** the release scan found the Notation default sign (F32) and the SSOT's uncited mention; the pin check found SRC-ADVANCES; the export check found F30; a hand check of the DOI roles prompted by the deposit README found F33; the first routine run with release_corpus.py crashed on a cp1252 console when printing a hit (fixed: UTF-8 stdout).
- **Limits.** The same agent did the work and the audit, on one PC (CI has since run green on 265f6ff); the second reader and the four reviewers are human steps this audit does not replace. The cited-mention rule trusts that a pattern ID near a match means the text forbids the form; a sentence that cites the ID while endorsing the form would pass.

## Previous rounds

Round 79 (2026-11-28): F26 closed (every SSOT locator resolves; 201 registry and 45 source locators remapped), gate commits on every closed blocker, F28 (production lint) and F29 (routine) fixed. Round 78: B-09 and B-18 closed; B-13 declared as OP-V12; D1–D6, D12, D13. Details in git history (f55e02c, 6c51961, 351cad2, 1971c02).

## Remaining tasks

### Next step (one at a time)

**Copy the d701dfe0 rendering into the deposit folder** and push apgi-lean:

```powershell
Copy-Item "C:\Claude\Projects\apgi-lake\Claude outputs\APGI-Single-Source-of-Truth-v1.2-draft-d701dfe0.pdf" C:\Claude\Projects\ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then one decision: the author e-mail address (below). After that, `docs/v1.2-update-plan.md` file by file.

### Author (Owner: Uxod)
**Author e-mail.** Name decided (Dimitry Pesochin, D15). The address still differs: the SSOT gives info@apgiframework.com, every other document dimitry@apgiframework.com. Pick one; Claude applies it to the drafts. (Local git commits in the three repositories are still authored "Dmitry Pesochin <info@apgiframework.com>" by git config; history is not rewritten.)
**SSOT PDF.** Re-render after any SSOT edit (pandoc → Edge, with "SSOT draft sha256 <hash>" in the subtitle) and check with `release_corpus.py --export`. If the SSOT is also kept in Google Docs, that copy predates rounds 40–80.
**Dynamical Formulation §19 step order.** Align Table 3 with Math Spec Table 3 / SSOT §10 (Π before the Σ update, reservoir advanced last, add the r(t) step, reference windows exclude εₜ) or declare the 19-step table a variant.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances (or name the passage to remove); then tasks 23 and 25 at the release.
**v1.2 documents.** Decide, per deposit file without a v1.2 draft, whether v1.2 carries it forward unchanged (re-versioned) or revises it. Competing-Theories must change: it writes λ_θ twice (KC-LAMBDA-THETA; use γ_θ or η_θ). Then `release_corpus.py --zenodo … --write` shows the release corpus.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1 or 4 data exist, and file on OSF; then give Claude the DOI and date.
**61a.** Review docs/record-approval-list.md, assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**TC-26 remainder.** Tables 17 and 19, the H↔Pred crosswalk (p. 148), the admissibility rules and the methods. Table 17 (pp. 59–61, six columns, cells split across lines) and Table 19 need their own page ranges and row splitting; Table 16 showed the glyph map carries over.
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 79 as recorded → initial (round 79's tree re-rated with this round's audit findings: F30–F33, TC-21 overstated, the 17/15-step mapping unrecorded) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one new module with a committed report, the same pattern as the section index.
- Mathematical correctness 94 → 94 → 94: no mathematical change.
- Specification coverage 99 → 98 → 99: TC-21's pass covered only the extraction folders; the Notation draft contradicted R6; the 17-row Table 3 and the 15-step SSOT pipeline had no recorded mapping. Now: Table 16 registered, the crosswalk checked, the Notation row fixed, TC-21 measured against the release corpus (partial).
- Implementation 95 → 95 → 95: no production change; the mypy gate is now shown green at the CI pins, which removes an open doubt but changes no code.
- Proof completeness 89 → 89 → 89: open claims unchanged (CL-7, CL-26, CL-36 unresolved; CL-8, CL-46 assumed).
- Testing 98 → 98 → 98: 22 new tests, with planted faults for the cited-mention rule, the pin check, the export check and zip members.
- Reproducibility 94 → 94 → 95: the v1.1 deposit hashes are committed and every published pin is checked against them; mypy reproduced at the CI pins. Rounds 78–80 are pushed and CI is green (run 46187153676).
- Documentation 96 → 95 → 96: the manifest's DOI roles were swapped (F33) and SRC-ADVANCES did not say it was not the deposit; both fixed, and the release corpus is documented per file.
- Publication readiness 80 → 78 → 80: a stale SSOT PDF sat in the deposit folder and 12 of 20 deposit files have no v1.2 draft; neither was tracked. Now both are tracked, the v1.2 drafts scan with 0 uncited hits, the export check names the exact draft, and one notation conflict in a draft is fixed. Blockers stay 12 of 18.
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
