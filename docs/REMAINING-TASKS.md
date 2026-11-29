# APGI verification: remaining tasks

State as of 2026-11-29 10:30 ET (round 86, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **7f96da0b…**, pinned as SRC-SSOT-V12D; was 221a5f91…: `make_ssot_tables.py` rewrote its registry-derived parts (conformance and blocker tables) from this round's registry; no hand edit). Registry **spec 0.6.0**, thirteen files, registry hash **40f38ce9…** (Apgi/Spec.lean; was 5cd91929…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **05952a6** (round 85, pushed by the author). **CI green on 05952a6**: all five check runs succeeded (Lean `lake build --wfail` with the axiom audit, Python tests 3.11 and 3.12, the apgi-validation cross-check, the verification report; GitHub check-runs API, read 29 Nov 14:11 UTC). Local, **not pushed**: f1c0d48 (TC-26 ninth slice) and the round-86 docs commit.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 86 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 09:38–10:01, then traceability, approval list, pytest and make_report rerun 10:03–10:06 after a fix to make_traceability.py): SSOT tables rewritten and re-pinned (7f96da0b…); section index **240 registry locators, 0 problems**; release corpus **20 deposit files, 10 with a v1.2 draft, 0 uncited hits, 0 pin problems**; extraction **2,138 verified, 0 failed** (start of round 1,687); `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback; consistency **3 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **638 passed, 1 skipped** (start of round 589 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): 198 theorems axiom-audited, 457 of 458 test functions passed (one skipped).
- Rating against the SSOT (1–100, nine dimensions): **overall 94 (round 85) → 94 (re-rated) → 94**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2, with §A2.6), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged).
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **23 pass, 2 partial (TC-01 approvals; TC-21: 10 deposit files without a draft), 1 not implemented (TC-25, application layer)**. TC-26 passes this round.
- OSF record registered and PDF-verified: **every table (1–23)** and **every prose passage from p. 1 to the end of Appendix E**, in six sections without a gap (`sections`: OSF-S0-2, S3-4, S5-6, S7, S-APX-AC, S-APX-DE). Not registered: the References.
- Lean: **198 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration. Unchanged (no Lean source change; Spec.lean carries the new registry hash).
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (**38 pass**, 2 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: 2 open entries, 3 detections. Records: **2,202** (1,773 + 169 table rows + 260 prose records), 0 approved (61a). Errata: 8 (A2-E1 … A2-E8), Proposed.

## Done this round (2026-11-29, round 86)

The author pushed round 85 (origin/main 05952a6; CI green, five of five check runs) and asked for the remaining tasks, implemented. The machine task was the TC-26 remainder.

**TC-26, ninth slice: the rest of the locked record (built by .scratch/r86/build_tables.py and build_front.py, merged by merge.py, merge12.py and merge_front.py).**
- **Cell registers, 16 tables, 169 rows** (13 split by page breaks), each verified against the pinned text layer with `verify_table` on the first full pass: OSF-T1 (8-parameter reduced model, pp. 8–9), T2 (research questions and differential predictions, pp. 9–11), T4 (stage alignment, pp. 23–24), T5–T11 (the per-protocol prediction tables, pp. 25–38), T14 (discordance decision matrix, pp. 51–52), T18 (protocol summary, pp. 71–72), T20–T22 (Appendices A–C, pp. 136–139), T23 (notation glossary, 72 symbols, pp. 143–147).
- **Prose registers, 6, 260 records:** OSF-G0a (title, OSF lock, participants, registration metadata, open science, blinding and §1 to Table 1; 123), G1a (§1.5.1 after Table 1 and §1.6; 15), G2a (§2; 117), G5a (§5 heading and lead-in; 3), G6a (§6 heading; 1), GDa (Appendix D heading; 1).
- **No gap left.** Every table of the record (1–23) is registered, and `sections` runs OSF-S0-2, S3-4, S5-6, S7, S-APX-AC, S-APX-DE from p. 1 to the end of Appendix E; consecutive registers meet without a gap (a table's start anchor is its caption, its end anchor opens the next prose register, whose start anchor is the table's last row). The twelve prose registers that follow a new table were re-anchored on that table's last row and re-verified. Only the References are not registered.
- **Extraction change** (extract_sources.table_segments, two cases, each with a synthetic test): a caption alone at the foot of a page whose table begins on the next (Table 14, p. 51), and an end anchor that opens the last page (Table 5, p. 28). Each such page holds no cell, and a cell planted on it fails.
- **Text-layer maps** are now computed from each register's span between its anchors, not from whole pages; no new private-use assignment was needed. The cell match confirms every assignment squash() keeps (≥, +, −, ±, *, ↔, :).
- **Tests.** test_tables.py (24 functions, 49 test cases): every new register verified and hashed in the report; ids, shapes, pages, split counts; every table registered; the section chain from p. 1 to Appendix E; Tables 5–11 hold exactly the Table 19 codes in Table 19's order and exactly the Table 15 codes; every number in Tables 5–11 that Table 19 does not state is pinned (14 codes, compared as exact fractions); Table 14 partitions the (p, BF₁₀) plane and gives the §3.5.2 scenarios; Tables 2, 3, 4, 18 and 19 name the same eight protocols and Table 4 stages each once; Table 23 states the registry's θ₀ band [0.25, 0.85] and default 0.35, θ_floor 0, γ_sig [2, 7.5], τ_θ 10–30 s and the α_psy floor 10, and its typical Πᵉ, Πⁱ and β_SM bands lie inside the registry ranges; Table 20's composite band is Table 10's Pred 6.D band; Table 21's θ₀ prior is Table 23's; the findings F46–F52 below, each pinned to the words that state it; planted faults on a synthetic layer for Tables 5, 14 and 23; where the draft exists, the v1.2 draft's tables equal the records and its prose contains every new prose register in order. test_methods.py updated (no named gaps; the G family grows by six). Planted faults on the **real** text layer (.scratch/r86/faults.py): **17 of 17 caught** (a changed threshold, scenario, version, band, prior, bound or deadline; a dropped row; an invented sentence; a planted cell on the caption-only page; text before the end anchor on Table 5's empty last page; a split row moved one word; '≥' removed from a map; an end anchor moved inside a table; a heading edited).
- **REQ-TC-26 → pass** (record side complete); limitation rewritten; make_traceability renders the new tables (one line per row) and the prose list; README and REPRODUCIBILITY name the slice.

## Findings this round (author items; reported, not resolved)

- **F46 (Pred 1.B, HIGH).** Table 5 (p. 26) and the §7 body (B1c-18, p. 92) falsify on "interaction p > 0.15"; Table 19 says "A nonsignificant interaction alone is indeterminate" and requires positive evidence of a negligible effect. Table 5's own Pred 1.A cell states the general rule that nonsignificant tests alone do not establish falsification. Suggested reading: Table 19's (the record's stated falsification standard, §3.5.2 Scenario E); an erratum to Table 5 and B1c-18.
- **F47 (Pred 7.B, HIGH).** Tables 11 and 15 and §7 (B7b-23–25) define 7.B as the DMN↔PCI vs DMN↔HEP dissociation (r_PCI > 0.50 AND r_HEP < 0.20; indeterminate between bounds). Table 19's 7.B also requires HEP MCS > VS/UWS (p < 0.05, d > 0.5) and a four-group gradient, and names "No significant HEP difference" its primary falsifier. Two estimands under one code break the naming convention (G3c-6: one estimand, one decision rule). Suggested reading: Tables 11/15 and §7; Table 19's group-discrimination criterion cited as context or moved to the code that owns it.
- **F48 (Pred 5.A/5.B, MEDIUM).** The falsifiers differ by table: Table 9 "Either reduction < 10%" (5.B) and "PCI change < 5%" (5.A); Table 12 H11 "No dissociation … or positive evidence of a HEP-suppressing dlPFC effect; BF₀₁ < 3 alone is indeterminate"; Table 19 "Uniform suppression of both P3b streams; or HEP equally reduced by dlPFC". §7 (B5b-12) states their union. Suggested reading: the §7 union, with point cutoffs read under the registered equivalence rule.
- **F49 (Pred 2.C, MEDIUM).** Table 6 and Table 15 make the median within-seed Kendall τ > 0.3 the confirmatory statistic and the fraction of events with M̂ leading a separate summary; Table 19 confirms on "M̂ leads by ≥ 1 trial in ≥ 75% of events"; §7 (B2b-14) states both. Suggested reading: Tables 6/15.
- **F50 (Pred 6.C and 7.C, LOW).** Table 10 lists the quadratic RT fit as a threshold and an RT falsification route; §7 (B6c-15) says RT "carries no discriminating weight" and AC1 governs, which Table 19 follows. Table 11 falsifies 7.C on "No differential effect (η² < 0.06)", Table 19 on "No significant PCI change post-stimulation in MCS". Suggested reading: AC1 governs 6.C; 7.C's Scenario E clause (in both tables) governs falsification.
- **F51 (κ band, MEDIUM; record vs SSOT).** The record attaches the [10, 10⁴] ATP/bit band to κ (Tables 13 H7, 17 and 23); SSOT v1.2 attaches it to κ_syn (R12) and gives κ the sensitivity span 3 × 10³ to 10⁹. Options: an Amendment 2 clarification that the record's κ band is κ_syn's, or an SSOT change.
- **F52 (reduced-model precision equation, MEDIUM; record vs SSOT).** OSF Table 1: dΠⁱ/dt = η_Π·(|εⁱ| − Πⁱ) + ρ_Π·(Πⁱ_opt − Πⁱ). SSOT EQ-PREC-ODE-1 at one level without coupling: dΠ/dt = −Π/τ_Π + α_Π·|ε|. With α_Π = η_Π and 1/τ_Π = η_Π + ρ_Π they agree only if ρ_Π·Πⁱ_opt = 0 (checked exactly in test_tables.py); η_Π, ρ_Π and Πⁱ_opt have no registry symbol. Options: declare the OSF reduced model a named variant, or map it to EQ-PREC-ODE-1 with Πⁱ_opt = 0.
- **Consistent, checked:** Tables 5–11 and Table 19 list the same codes in the same order (Pred 1.F after 1.A in both); Table 14 agrees with the §3.5.2 scenarios; Table 23's θ₀, θ_floor, γ_sig, τ_θ and α_psy entries equal the registry; Table 21 and Table 23 state the same θ₀ prior.
- Unchanged: F36, F37, F38, F39, O1, F31, F2 → B-13 declared, F3, F7, F8, F10, F23; A2-E3 awaits confirmation.

## Independent end-to-end audit

- **Baseline.** origin/main 05952a6 equalled local main at the start; working tree clean; CI green on 05952a6 (five of five).
- **Final tree, full routine:** numbers at the top of this file.
- **Clean clone:** Clean clone of f1c0d48 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **587 passed, 52 skipped** (639 in all, as locally: 638 + 1; 20 more skips than round 85, exactly the round-86 draft comparisons: 16 tables, 3 headings, 1 front-matter chain).
- **Defects the tools caught this round:** two in my own work, none in the existing code, proofs or tests. make_traceability.py had no rendering branch for Tables 1 and 2 (the routine's traceability step failed, so pytest's traceability-current test failed; fixed and rerun: 638 passed). Before merge the builders' own verification rejected four first-pass registers (a Table 1 end anchor that recurs in three of its cells, an Appendix D start anchor that recurs earlier on p. 142, and the two page-boundary shapes of Tables 5 and 14, which led to the table_segments change); each was fixed at the builder or in the segmenter, not in a record.
- **Limits.** The same agent did the work and the audit, on one PC. The round-86 commits are not pushed, so CI has not run on them. Records are compared with the PDF after squashing whitespace, brackets and dashes, so a dash or bracket difference would not be seen. The numeric cross-check of Tables 5–11 against Table 19 compares numbers, not wording; the readings of F46–F52 are mine and the author decides them. The figure images are not compared.

## Previous rounds

Round 85 (2026-11-29): F40–F45 answered as Amendment 2 errata A2-E1…A2-E8; 68 prose registers (1,351 records). Round 84: OSF Table 3 and the seven exclusion and admissibility passages; F40–F45. Round 83: OSF Appendix E; twin-test float defect fixed; verify_all Lean fallback. Round 82: draft-table separator defect fixed; OSF Table 19; F39. Round 81: D16; Dynamical Formulation §19 aligned to SSOT §10; v1.2 drafts of Competing-Theories and Supplementary Materials; OSF Table 17; F36–F38, O1. Details in git history (05952a6, c545dcd, 4e04359, b64da20, de80056, b520dcf, 77bc571).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-86 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then one decision: **F46–F52** (the record's disagreements found this round). Either tell Claude to draft them as Amendment 2 errata A2-E9 onward with the suggested readings above (as for F40–F45), or give your own reading per item. A2-E3 still waits for your confirmation.

### Author (Owner: Uxod)
**F46–F52.** Decide each (suggested readings in "Findings this round"); F51 and F52 may instead be SSOT decisions.
**A2.6.** Confirm A2-E3; review A2-E1, A2-E2 and A2-E4 to A2-E8 with the rest of Amendment 2.
**F36.** Dynamical Formulation Eq. 22 (leak after aggregation) or Math Spec Eqs. 52–53 (per-level integration, no second leak): pick one or declare a variant.
**F38.** Table 17 severity vs Table 15 for Pred 6.A–6.C and 1.F: claim-level grade or erratum, in Amendment 2; then acknowledge it in known-conflicts.json.
**F39.** Table 15 thresholds missing from Table 19 (six rows): state that Table 15 governs, or add them to the v1.2 Table 19.
**F37.** Competing-Theories uₜ (drive) vs SSOT u(t) (urgency); and whether its Eq. 3 should use θ_eff.
**Supplementary symbols.** Map ρ_S, η_B and λ_allo (sheet P2-Model-Parameters) to registry symbols and ranges, or register them (F52's η_Π, ρ_Π and Πⁱ_opt are the same kind of question).
**O1.** Label or remove the stale SSOT copies in APGI-MD-1-1 and APGI-November-2026.
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**v1.2 documents.** Ten deposit files still have no draft: decide carry-forward (re-versioned) or revision per file.
**B-14.** Set the four open values in the Amendment 2 draft, confirm no Protocol 0, 1, 4 or 6 data exist, file on OSF; give Claude the DOI and date (the registry then marks the errata filed).
**61a.** Review docs/record-approval-list.md (now 2,202 records; table rows and prose records can be approved per register), assign the 69 manifest-free parameters, approve. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**F46–F52 as errata** (on the author's instruction): bind each to the locked words (check `erratum_unbound`), apply to the v1.2 OSF draft, write them into Amendment 2 §A2.6.
**Cross-check Tables 5–11 and 19 against Tables 12 and 17** the way this round checked them against Table 19 (numbers per code, pinned and read).
**References.** Register the record's reference list and compare it with APGI-References.bib (check_dois.py); the only part of the record not yet registered.
**TC-21 remainder.** Rerun `release_corpus.py` as v1.2 drafts arrive; 0 uncited hits over all 20 deposit files closes it.
**62b remainder, 70 remainder, 61b, TC-25** as in round 77 (TC-25 belongs to the application layer).

## Rating (1–100) against the SSOT

Three columns: round 85 as recorded → initial (round 85's tree re-rated: CI green on 05952a6; no new defect found in it) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: the cell-register and prose-register shapes now cover the whole record; two page-boundary cases handled in one segmenter, not per table.
- Mathematical correctness 94 → 94 → 94: no mathematical change; F52 is a form difference between the record and the SSOT, stated exactly, not a defect of either's arithmetic.
- Specification coverage 99 → 99 → 99: TC-26 passes; TC-01 and TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 89 → 89 → 89: open claims unchanged.
- Testing 98 → 98 → 98: cross-table checks, 17 real-layer faults caught, segmenter cases tested.
- Reproducibility 96 → 96 → 96: CI green on round 85; round 86 itself is local.
- Documentation 96 → 96 → 96: report, README, REPRODUCIBILITY and this file current.
- Publication readiness 82 → 82 → 82: the record is mirrored in full, but the mirror shows seven disagreements (F46–F52, two of them HIGH) that the author must settle before Amendment 2 is filed. Blockers stay 12 of 18; nothing is filed.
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

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The round-86 registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
