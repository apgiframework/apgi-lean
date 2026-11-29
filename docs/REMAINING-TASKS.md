# APGI verification: remaining tasks

State as of 2026-11-28 22:10 ET (round 82, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 bb7dbab2…, pinned as SRC-SSOT-V12D; D14, D15 and D16 applied; unchanged this round). Registry **spec 0.6.0**, thirteen files, registry hash **8f03f414…** (Apgi/Spec.lean; was 3c3e48ea…, changed by the Table 19 rows).

- Repositories, all `main` only:
  - apgi-lean: origin/main **77bc571** (round 81, pushed by the author at 20:55). Its CI run is not confirmed from here: the GitHub pages this session can reach are cached from 27 Nov, and this shell has no SSH key for `git fetch`. Local, **not pushed**: be07705 (draft-table separator rule), bc61303 (OSF Table 19) and the round-82 docs commit.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 82 final checks (this PC, Windows, Python 3.12.9; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826): SSOT tables current; section index **240 registry locators, 0 problems**; release corpus **20 deposit files, 10 with a v1.2 draft, 0 uncited hits, 0 pin problems**; extraction **215 verified, 0 failed** (start of round 174); `lake build --wfail` **Build completed successfully (7248 jobs)** (see the note under Findings: the run inside verify_all crashed once, the standalone rebuild passed); consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **453 passed, 1 skipped** (start of round 445 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): 198 theorems axiom-audited, 351 of 352 test functions passed (one skipped).
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 81) → 94 (re-rated) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged). No draft yet: Advances, Figures, Glossary, Protocols, Protocols-JSON, Theoretical-Positioning, Thermodynamic-Grounding, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**; the deposit files still without a draft carry no uncited hit.
- SSOT locators: **240 of 240** registry locators resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **22 pass, 3 partial (TC-01 approvals; TC-21: 10 deposit files without a draft; TC-26: the H↔Pred crosswalk, rules and methods), 1 not implemented (TC-25, application layer)**.
- OSF tables registered and PDF-verified: **6 of the 6 TC-26 names** (Tables 12, 13, 15, 16, 17, 19). TC-26 still lists the crosswalk (Appendix E, p. 148), the exclusion and admissibility rules, and the methods.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (round 82 touched no Lean source; Spec.lean carries the new registry hash).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **378** (338 + 40 Table-19 rows), 0 approved (61a).

## Done this round (2026-11-28, round 82)

No author decision was pending for machine work, so the round took the machine item named in round 81: OSF Table 19.

**Latent defect fixed first (be07705).** `extract_sources.draft_table_rows()` took a Markdown row for the separator when its first cell's characters were a subset of ":-". An empty cell passes that test, so a draft row with an empty first cell was dropped without notice. Table 19 leaves the Protocol cell blank after each protocol's first row: its draft copy read as 9 rows instead of 40, and a draft-equals-record test built on it would have compared 9 rows. A separator now needs a non-empty run of ':' and '-' in every cell. The draft copies of Tables 12, 13, 15, 16 and 17 have no empty first cell and read as before (12, 3, 34, 3 and 11 body rows), so no earlier "draft equals record" result changes.

**TC-26, fifth slice: OSF Table 19 registered (bc61303).** Prediction protocols, pp. 72–84 of the pinned SRC-OSF PDF, 40 rows (Pred 0.A to 7.G), five columns (protocol, code, claim, confirming, falsifying), cells verbatim (taken from the v1.2 draft and verified against the PDF). The Protocol cell is filled only in each protocol's first row, as in the source. Nine rows are split by page breaks (1.D 73/74, 3.C 75/76, 4.B 76/77, 5.E 78/79, 6.B 79/80, 7.B 80/81, 7.D 81/82, 7.F 82/83, 7.G 83/84) and registered as head and tail cells, cut by the same search as Table 17 (builder: .scratch/r82/build_t19.py). The glyph map is Table 17's plus two code points fixed by context: E097 = "<" ("(binomial p < 0.01) <60% of ignition events", Pred 2.G, its only occurrence in the document) and E1DC = "↔" ("PAC↔CRS-R r ≥ 0.30", Pred 7.E; also in Table 15, p. 57). All 40 rows matched on the first pass; extraction verified every row and the table on all 13 pages (215 verified, 0 failed). The v1.2 draft's Table 19 equals the v1.1 locked table.

**Tests.** test_prediction_protocols.py, 8 tests: locked record (40 rows, pp. 72–84, record hashes); split rows join; ids follow from the code cell; the codes are exactly Table 15's 40 protocol codes (all but MS-H1, MS-H2), each once; read downwards, the Protocol cell names the protocol whose number the code carries, and that is the protocol Table 15 gives the code; the literal order of Protocol 1 (1.A, 1.F, 1.B, …); F39 as an exact set; the v1.2 draft's copy. Planted faults, each failing as it should: one number changed (0.A 0.35 → 0.36: "row not on page 72"), a row dropped, two rows swapped, E1DC removed from the glyph map (7.E fails), a split tail corrupted (7.G: "head + tail != cell"). make_traceability.py renders the table; REQ-TC-26 limitation and test list updated; README and REPRODUCIBILITY name Table 19.

## Findings this round

- **F39 (open, author):** Table 15 (Master Prediction Register) states numbers that the matching Table 19 rows omit, in six Table 15 rows: 0.A–0.C "≥ 2 failures" (the demotion rule); 2.C Kendall τ > 0.3; 2.D permutation p < 0.01 with 10,000 permutations; 3.A incremental R² > 0.02; 3.C contrast null p > 0.20; 4.A–4.C BF₁₀ ≥ 100. Where both tables state the same statistic they agree (0.A r > 0.35, 0.B ≥ 15%, 0.C r > 0.30, 4.B ≥ 1.5 µV, 5.A 15–25%), so these are omissions, not contradictions. The record names no precedence between the two tables (§6 says criteria "are given in Table 19 and the Master Prediction Register (Table 15)"; the only "this register governs" sentence is Table 12's rule on code membership). Either state in Amendment 2 that Table 15 governs thresholds, or add the six to Table 19 in the v1.2 draft. Recorded as an exact set in test_prediction_protocols.py; not added to known-conflicts.json.
- **Lake crash (observation):** inside verify_all, `lake build --wfail` exited with 0xC0000005 (access violation) while compiling Apgi.Extensions, which this round did not touch, with no elaboration error. The standalone rebuild right after passed (7248 jobs, 21:48), and make_report was rerun with `--lean-ok`. Probably memory pressure from the Mathlib build running alongside the other steps; if it recurs, run `lake build` before the Python steps.
- Unchanged: F36, F37, F38, O1, F31, F2 → B-13 declared, F3, F7, F8, F10, F23.

## Independent audit (end to end)

- **Baseline.** origin/main 77bc571 equals local main at the start of the round; working tree clean.
- **Final tree, full routine:** numbers at the top of this file.
- **Clean clone of bc61303** (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **435 passed, 19 skipped** (454 in all, as locally: 453 + 1; the skips are the draft-, corpus- and validation-dependent checks, one more than round 81: the Table 19 draft copy). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it on push.
- **Limits.** The same agent did the work and the audit, on one PC. The three round-82 commits are not pushed, so CI has not run on them, and CI for round 81's push is unconfirmed from here. Table 19's cells come from the v1.2 draft; verification compares squashed text (whitespace, brackets and dashes removed), so a dash or bracket difference between draft and PDF would not be seen, as for Tables 12–17. The glyph assignments E097 and E1DC rest on context.

## Previous rounds

Round 81 (2026-11-28): D16; deposit-folder SSOT PDF replaced; Dynamical Formulation §19 aligned to SSOT §10 with a tested crosswalk; v1.2 drafts of Competing-Theories and Supplementary Materials; OSF Table 17; F36–F38, O1. Round 80: release corpus defined and scanned; SSOT export check (F30, F35); OSF Table 16; 17/15-step crosswalk; F32–F34; D14, D15. Round 79: F26 closed, gate commits, F28, F29. Round 78: B-09 and B-18 closed; B-13 declared as OP-V12; D1–D6, D12, D13. Details in git history (77bc571, 77e86e8, dbc3296, b9ef232, 60fa9f4, f55e02c, 351cad2).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (three commits) and check its CI, including round 81's run:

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
**TC-26 remainder.** The H↔Pred crosswalk (Appendix E, p. 148: a bulleted list, H1–H15 → Pred codes; register it and check it against Table 12's Pred-ID cells and Table 13), then the exclusion and admissibility rules and the methods.
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 81 as recorded → initial (round 81's tree re-rated with this round's findings: the draft-table reader could drop rows silently, though no registered table was affected; F39 unrecorded) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one more register table on the existing pattern; one rendering branch.
- Mathematical correctness 94 → 94 → 94: no mathematical change.
- Specification coverage 99 → 99 → 99: Table 19 registered and verified, so all six TC-26 tables are in; the crosswalk, rules and methods remain.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 89: open claims unchanged (CL-7, CL-26, CL-36 unresolved; CL-8, CL-46 assumed).
- Testing 98 → 97 → 98: the separator defect weakened every draft-copy check; fixed, plus 8 tests with five planted faults.
- Reproducibility 95 → 95 → 95: round 81 is pushed, but no CI result is confirmed from here and round 82 is local.
- Documentation 96 → 96 → 96: report, README, REPRODUCIBILITY and this file current.
- Publication readiness 81 → 81 → 81: no deposit file changed. Blockers stay 12 of 18.
- **Overall 94 → 94 → 94.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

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
