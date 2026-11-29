# APGI verification: remaining tasks

State as of 2026-11-29 08:35 ET (round 85, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **221a5f91…**, pinned as SRC-SSOT-V12D; was bb7dbab2…: `make_ssot_tables.py` rewrote its registry-derived parts (conformance and blocker tables) from this round's registry; no hand edit). Registry **spec 0.6.0**, thirteen files, registry hash **5cd91929…** (Apgi/Spec.lean; was c87a4d6c…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **4e04359** (round 84, pushed by the author). **CI green on 4e04359**: all five check runs succeeded (Lean `lake build --wfail` with the axiom audit, Python tests 3.11 and 3.12, the apgi-validation cross-check, the verification report; GitHub check-runs API, completed 12:02–12:03 UTC on 29 Nov). Local, **not pushed**: c545dcd (errata and prose registers) and the round-85 docs commit.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 85 final checks (this PC, Windows, Python 3.12.9; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 07:54–08:21 on the final registry): SSOT tables rewritten and re-pinned (221a5f91…); section index **240 registry locators, 0 problems**; release corpus **20 deposit files, 10 with a v1.2 draft, 0 uncited hits, 0 pin problems**; extraction **1,687 verified, 0 failed** (start of round 268); `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **589 passed, 1 skipped** (start of round 519 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): 198 theorems axiom-audited, 433 of 434 test functions passed (one skipped).
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 84) → 94 (re-rated) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2, now with §A2.6), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged; the OSF draft now carries the A2.6 errata).
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **22 pass, 3 partial (TC-01 approvals; TC-21: 10 deposit files without a draft; TC-26: Tables 4–11, 14, 18 and 20–23), 1 not implemented (TC-25, application layer)**.
- OSF record registered and PDF-verified: the **8 tables** (3, 12, 13, 15, 16, 17, 19 and Appendix E), the **7 round-84 rule passages** and, new, **68 prose registers (1,351 records)**: §7 complete (the 8 protocol bodies, pp. 84–135, without a gap), §3–§4 between their tables (pp. 17–71) and Appendices A–C (pp. 135–143). Not registered: Tables 4–11, 14, 18, 20–23, §1–§2 (background), Appendix D (glossary), the references.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (no Lean source change; Spec.lean carries the new registry hash).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **1,773** (422 + 1,351 prose records), 0 approved (61a). Errata: **8** (A2-E1 … A2-E8), Proposed.

## Done this round (2026-11-29, round 85)

The author pushed round 84 (origin/main 4e04359; CI green) and asked for the best answers to F40–F45 and the TC-26 remainder, implemented.

**F40–F45 answered (author decision by instruction, 2026-11-29; Amendment 2 §A2.6).** Each answer corrects the locked wording to the rule the record states most specifically or most often, and changes no threshold, sample size, α or decision rule. Registered as `errata` in specification/hypotheses.json (finding, register, record, column, registered words, corrected words, reason, decision owner and date, amendment), applied to the v1.2 OSF draft, and written into the Amendment 2 working draft as §A2.6 (table of eight errata, consequences, timing; purpose, timing, basis and checklist updated). The locked records are not edited.
- **F40 → A2-E1, A2-E2.** Protocol 6's 30% gate counts every rejected trial (interictal discharge within ±500 ms **or** channel |z| > 6), as the Protocol 6 gate (p. 122) and §4.3.2(a) (p. 71) define rejection and every statement of the gate counts rejected trials. Table 3's Protocol 6 cell and the exclusion thresholds (p. 125) are corrected to name both criteria.
- **F41 → A2-E3 (clarification; the author confirms before filing).** Protocol 4 applies the gate to each of its four sessions; a participant with > 30% rejection in any session is excluded from all Protocol 4 confirmatory analyses and retained for sensitivity analyses. Reason: every Protocol 4 contrast is within-subject, and artifact load (movement, sweat) can follow the metabolic state, so dropping only the failed session would make missingness depend on the manipulated factor. Alternative left to the author: drop only the failed session.
- **F42 → A2-E4.** "Data-Admissibility Gate (§3.5.2)" → "(§4.2.1)".
- **F43 → A2-E5.** §4.3.2(a) names the §4.2.1 pipeline (the 150 µV criterion, muscle-artifact detection, the HEP-specific artifact control) as the only scalp-EEG trial rule; "No further trial-level trimming is permitted" stays.
- **F44 → A2-E6, A2-E7.** The sample sizes stay (64 / 55 / 48, Table 12 Min n); "15% attrition" → "≈ 14% attrition" in Table 3 and in the Protocol 4 design paragraph (found this round: the methods repeat the figure). 64 × 0.86 = 55.04 ≥ 55.
- **F45 → A2-E8.** A note after Table 3: the gate applies to every participant of an EEG-dependent protocol (0, 1, 4, 5, 6, 7) whether or not its cell names it; no cell changes.
- Code: `extract_sources.errata()` and `apply_errata()`; `check_consistency.erratum_check()` (check `erratum_unbound`: each erratum names an existing record and column, its registered words occur exactly once in that locked cell, and it carries finding, owner, date and amendment). B-14's decision text and artifacts updated.

**TC-26, eighth slice: the prose of the locked record (68 registers, 1,351 records).** Builders .scratch/r85/build_methods.py (§7; `--rest` for the B family) and build_general.py (§3–§4; `--appendices`), run on the v1.2 draft as it stood before the errata; records are one per heading, sentence or bullet, columns heading, marker ('●'), label (a run-in bold label) and text; a sentence split by a page break is registered as head and tail cells (34 such rows). Each register is a maximal run between two items it does not hold and reproduces its passage between a start and an end anchor. All 68 verified against the pinned text layer on the first full pass after the anchors were fixed; extraction **1,687 verified, 0 failed** on Windows.
- **OSF-M0a … M7d** (28 registers, 482 records): the methods of the protocol bodies (design, conditions, tasks, procedures, safety, analysis plans, sample-size rationales), cut at each protocol heading.
- **OSF-B0a … B7c** (19 registers, 422 records): the Predictions, Falsification Criteria and Competing-theory subsections and the eight figure captions. With M and the round-84 passages, **§7 is registered without a gap** (`sections` OSF-S7, 52 registers in document order; consecutive registers meet exactly or share one heading).
- **OSF-G3a … GCa** (21 registers, 447 records): the prose of §3 (sampling plan, sequential analysis, hypothesis mapping, open science and ethics, discordance protocol, analysis classes), §4 (acquisition, pre-processing, APGI-specific steps, multiple comparisons) and Appendices A–C (ERP windows, Bayesian specifications, analysis manifest), between their tables (`sections` OSF-S3-4 and OSF-S-APX-AC name the unregistered Tables 4–11, 14, 20–22 as gaps).
- Seven private-use glyphs new in these pages, fixed by context and recorded in each register's map note: E083 '[', E084 ']', E09F '×', E1D7 '→' (§7); E085 '{', E086 '}', E09A '≥', E09B '=', E0A4 '*', E1DC '↔' (§3–§4, appendices).
- **Tests.** test_methods.py (34 functions): every register verified and hashed in the report; ids, shapes, page order; the gap-free chains of OSF-S7, OSF-S3-4 and OSF-S-APX-AC; one protocol heading per protocol; eight captions in order; the 40 body Pred titles are Table 19's codes (1.F after 1.E in the body, between 1.A and 1.B in Table 19); the methods' sample sizes are Table 3's; recomputed: Protocol 0 Fisher-z n = 114.4 → 115; Protocol 1 trial arithmetic (6 × 60 + 120 = 480, 25% catch, 0.7 × 480 = 336, 480 + 80 + 30 = 590) and the replication pool (Σ(nᵢ − 3) ≥ 190 is the 95% bound at R² = 0.02: 189.5; one sample of 62 bounds R² at 0.062; the replication needs 134 after 62 and 148 after 48, both exact); Protocol 2 blocks (5 × 100); Protocol 3 (paired t N = 34; r = 0.40 power 0.68 at N = 36; 62 for 90%; 2 × 100 trials; 2 × 26 min); Protocol 4 levels one geometric step (1/√2, √2); Protocol 5 (160 + 40, 75% of 160, 4 × 200 = 800); Protocol 6 (150 + 150 + 300, 75 per contrast, 18–19 and 37–38 per block, ten 50-ms windows); α allocations (0.05/4 = 0.0125; 0.05/3 = 0.0167); the six discordance scenarios partition the (p, BF₁₀) plane; the DSMB interim (40 of 80); the seed list (P_k = k × 10101); the PSD resolution (1/4 s = 0.25 Hz). Six planted faults on a synthetic text layer (a number, a dropped and an invented sentence, a split-row edit, a bullet marker, a heading). test_admissibility.py: six tests that each answer is bound to the locked text and says what it claims; the v1.2 draft tests now compare the draft with the record plus errata. Planted faults on the **real** text layer (.scratch/r85/faults.py): **12 of 12 caught** (800 → 900 trials, 480 → 400, BF 1/6 → 1/3, α 0.0125 → 0.025, a dropped, a swapped and an invented sentence, E09B removed from the map, a bullet marker removed, a heading edited, a split row moved a page, an end anchor moved inside the register).
- make_traceability renders the prose registers as one list (pages, size, headings) and the errata; REQ-TC-26 limitation and test list updated (status stays partial); README and REPRODUCIBILITY name the slice.

## Findings this round

- **The methods repeat F44.** The Protocol 4 design paragraph (M4b-8, p. 108) also says "accounting for 15% attrition"; A2-E7 corrects it with Table 3.
- **No numeric error in the methods.** Every count, total, α allocation and power statement the tests recompute agrees with the record to its stated precision.
- **The body orders Pred 1.F after 1.E;** Table 19 lists it between 1.A and 1.B (known, test_prediction_protocols.py). Not a defect.
- Unchanged: F36, F37, F38, F39, O1, F31, F2 → B-13 declared, F3, F7, F8, F10, F23. F40–F45 answered (A2.6), pending filing.

## Independent end-to-end audit

- **Baseline.** origin/main 4e04359 equals local main at the start; working tree clean; CI green on 4e04359.
- **Final tree, full routine:** numbers at the top of this file.
- **Clean clone:** Clean clone of c545dcd (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **558 passed, 32 skipped** (590 in all, as locally: 589 + 1; four more skips than round 84, exactly the four v1.2-draft comparisons of test_methods.py).
- **Limits.** The same agent did the work and the audit, on one PC. The round-85 commits are not pushed, so CI has not run on them. Records come from the v1.2 draft and are compared with the PDF after squashing whitespace, brackets and dashes, so a dash or bracket difference would not be seen. The errata are Claude's proposals adopted at the author's instruction; A2-E3 changes how Protocol 4 handles a failed session and needs the author's confirmation before filing. The figure images and the unregistered tables are not compared.

## Previous rounds

Round 84 (2026-11-29): OSF Table 3 and the seven exclusion and admissibility passages; F40–F45. Round 83: OSF Appendix E; twin-test float defect fixed; verify_all Lean fallback. Round 82: draft-table separator defect fixed; OSF Table 19; F39. Round 81: D16; Dynamical Formulation §19 aligned to SSOT §10; v1.2 drafts of Competing-Theories and Supplementary Materials; OSF Table 17; F36–F38, O1. Round 80: release corpus; SSOT export check; OSF Table 16; F32–F34; D14, D15. Details in git history (4e04359, b64da20, de80056, b520dcf, 77bc571, 77e86e8).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-85 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then one decision: **confirm A2-E3** in the Amendment 2 draft §A2.6 (a Protocol 4 participant with any session above 30% is excluded from all confirmatory analyses), or choose the session-only reading; tell Claude, and the erratum is updated.

### Author (Owner: Uxod)
**A2.6.** Confirm A2-E3; review A2-E1, A2-E2 and A2-E4 to A2-E8 with the rest of Amendment 2.
**F36.** Dynamical Formulation Eq. 22 (leak after aggregation) or Math Spec Eqs. 52–53 (per-level integration, no second leak): pick one or declare a variant.
**F38.** Table 17 severity vs Table 15 for Pred 6.A–6.C and 1.F: claim-level grade or erratum, in Amendment 2; then acknowledge it in known-conflicts.json.
**F39.** Table 15 thresholds missing from Table 19 (six rows): state that Table 15 governs, or add them to the v1.2 Table 19.
**F37.** Competing-Theories uₜ (drive) vs SSOT u(t) (urgency); and whether its Eq. 3 should use θ_eff.
**Supplementary symbols.** Map ρ_S, η_B and λ_allo (sheet P2-Model-Parameters) to registry symbols and ranges, or register them.
**O1.** Label or remove the stale SSOT copies in APGI-MD-1-1 and APGI-November-2026.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**v1.2 documents.** Ten deposit files still have no draft: decide carry-forward (re-versioned) or revision per file.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1, 4 or 6 data exist, file on OSF; give Claude the DOI and date (the registry then marks the errata filed).
**61a.** Review docs/record-approval-list.md (now 1,773 records; the 1,351 prose records can be approved per register), assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**TC-26 remainder.** OSF Tables 4–11 (stage alignment; the per-protocol prediction tables), 14 (discordance matrix), 18 (protocol summary) and 20–23 as cell registers (verify_table, as Tables 12–19); cross-check Tables 5–11 against Tables 15 and 19. Then TC-26 passes on the record side; comparing analysis code with it stays with the application layer (TC-25).
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 84 as recorded → initial (round 84's tree re-rated: CI green on 4e04359; no new defect found in it) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one prose shape and one builder pattern cover 68 registers; errata are data bound to the locked words, not edits of the record.
- Mathematical correctness 94 → 94 → 94: no mathematical change; the methods' arithmetic and power statements recompute.
- Specification coverage 99 → 99 → 99: §7 complete, §3–§4 and Appendices A–C between their tables; Tables 4–11, 14, 18, 20–23 remain.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 89: open claims unchanged.
- Testing 98 → 98 → 98: gap-free chain tests, recomputations, 12 real-layer faults caught.
- Reproducibility 96 → 96 → 96: CI green on round 84; round 85 itself is local.
- Documentation 96 → 96 → 96: report, README, REPRODUCIBILITY and this file current; the Amendment 2 draft has §A2.6.
- Publication readiness 81 → 81 → 82: F40–F45 have drafted answers in Amendment 2 (one confirmation left instead of six decisions). Blockers stay 12 of 18; nothing is filed.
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

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
