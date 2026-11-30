# APGI verification: remaining tasks

State as of 2026-11-29 23:25 ET (round 91, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **46217ed6…**, pinned as SRC-SSOT-V12D; was cabc7939…: `make_ssot_tables.py` rewrote its registry-derived parts, no hand edit). Mathematical Specification draft unchanged (SRC-MATHSPEC-V12D 302b91f9…). Registry spec 0.7.0, thirteen files, registry hash **d5b75db6…** (Apgi/Spec.lean; was 6e4569b8…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **ae7cba0** (round 90, pushed by the author; `git ls-remote` 2026-11-29); GitHub Actions "APGI verification" **success** on ae7cba0 (also f16be93, 3f88bf6). Local, **not pushed**: the round-91 commits (listed in "Done this round").
  - apgi-implementation: origin/main 1078826, unchanged.
  - apgi-validation: origin/main 604a3d9, unchanged.
- Round 91 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 23:00–23:22): SSOT tables rewritten and re-pinned (46217ed6…); section index **0 problems**; release corpus exit 0 (**12 of 20** deposit files with a v1.2 draft, **0 uncited hits**, 0 pin problems); extraction **2,140 verified, 0 failed**; `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback; consistency **7 open (acknowledged), 0 unacknowledged, 0 stale**; multi-scale event-rate study, OSF cross-check and references check written; pytest with production **703 passed, 1 skipped** (start of round 672 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report: **218 theorems** axiom-audited, pilot criteria 6 of 7.
- Rating against the SSOT (1–100, nine dimensions): **overall 96 (round 90) → 96 (re-rated) → 96**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: file Amendment 2 on 2026-12-01 at osf.io/yk29g), B-16 (author: tasks 23 and 25 at the release), B-17 (external: reviewers).
- v1.2 documents (docs/v1.2-release-corpus.md): **12 of 20** deposit files have a v1.2 working draft; the Glossary and Thermodynamic-Grounding drafts are now **reviewed and accepted by the author**. Without a draft: Advances, Figures, Protocols, Protocols-JSON.zip, Theoretical-Positioning, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts** (**16** patterns; KC-TG-CUSP-MARGIN added).
- Conformance tests TC-01…TC-26: **24 pass, 1 partial (TC-21: 8 deposit files without a draft), 1 not implemented (TC-25, application layer)**. TC-14 now also covers the multi-scale stimulus-free rate at OP-V12.
- Lean: **218 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration.
- Equations: 61 of 61 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented). Parameters: 101 (69 with an approved `membership`, 30 counted in CFG-CORE, **2 unassigned**: λ_allo, τ_allo). Known conflicts: 3 open entries, 7 detections. Records: **2,206, all approved**. Errata: 41 (A2-E1 … A2-E41), decided, filed with Amendment 2; A2-E36 … A2-E41 now confirmed.
- OSF record: all 23 tables and all prose registered and PDF-verified; **the References (77 entries, pp. 148–155) are now checked against APGI-References.bib: 77 of 77 present, 0 DOI conflicts**.
- Author findings open: **F57, F58, F59, F60** (new, OSF tables), F3, F7, F8, F10, F23; λ_allo/τ_allo membership. Closed this round by author decision: **F56**, γ_M^θ/γ_A^θ membership, the round-88 answers, the two drafts.

## Done this round (2026-11-29, round 91)

The author pushed round 90 (origin/main ae7cba0; CI green) and decided: F56 confirmed; γ_M^θ and γ_A^θ are a declared reduced form of the core update; λ_allo and τ_allo not yet decided; the round-88 answers (A2-E36 … A2-E41, the F36 choice, the Supplementary mapping, the ten dispositions) and the Glossary and Thermodynamic-Grounding drafts confirmed.

- **F56 decided and formalized.** Apgi/Core.lean: `reducedCuspU` (U(x) = ¼x⁴ − ½S·x² + θ·x) and four theorems, all axiom-pinned: `reducedCuspU_eq_cuspV` (it is the canonical `cuspV` with a = −S), `reduced_cusp_bistable_iff` (three equilibria iff 4S³ > 27θ²), `reduced_cusp_negative_equilibrium` (at θ > 0 an unignited equilibrium x < 0 exists for every S, by the intermediate value theorem), `reduced_cusp_tilt` (U(−x) = U(x) − 2θx < U(x) for x > 0). These are the paragraph's own claims, so the draft's "in this reduced form ignition requires θ_t to fall below zero" is now a theorem. Float twins `apgi_ref.reduced_cusp_U` and three Hypothesis tests in test_twins.py; linked under EQ-CUSP-1 (claim `reduced_form_F56`). New corpus pattern **KC-TG-CUSP-MARGIN** catches the retired v1.1 form (U_t/U_o, U(x) = θ_t − S_t) in .docx-derived text; seeded fixture line added; 0 hits in every v1.2 draft.
- **Memberships.** parameters.json: γ_M^θ and γ_A^θ get `membership` "Declared reduced form of the core threshold update (EQ-ALLO-R1)"; docs/extension-membership-proposal.md records the decision. λ_allo, τ_allo stay unassigned (author).
- **Round-88 confirmations.** hypotheses.json: A2-E36 … A2-E41 `decided_by` now "confirmed by the author 2026-11-29 (round 91)" (was "open to revision until Amendment 2 is filed"). docs/v1.2-update-plan.md: F36, the Supplementary symbol mapping and the §6 dispositions marked confirmed; Glossary and Thermodynamic-Grounding marked reviewed and accepted.
- **Multi-scale stimulus-free event rate at OP-V12 (SSOT §9.5, F53 follow-up).** New verification/python/ms_event_rate.py, built only from the Lean-twinned apgi_ref primitives (EQ-DRIVE-1, EQ-LEAK-1, EQ-RESET-1/2, EQ-MS-3, EQ-MS-5, EQ-IGN-2, EQ-HAZARD-1); 8 seeds × 1,000 s (60 s burn-in), dt 0.01 s, four levels τ_ℓ = τ₀·k^ℓ, w_ℓ = 1/4, Ψ off, Π = Γ = 1, θ_eff = θ₀ = 0.62 AU. Report verification/reports/ms-event-rate.json:
  - floor hazard r_max·σ(−4.65) = **0.0947 s⁻¹**;
  - single-level core: **0.130 s⁻¹** (981 events / 7,520 s; 95% CI 0.122–0.139), 1.38 × the floor (noise in S, sd 0.107 AU, raises the rate as SSOT §9.3 says);
  - multi-scale, Level-1 reset (the v1.2 rule): **0.092 s⁻¹** (694 events; CI 0.085–0.099), at the floor; S sd 0.0036 AU, 30 × smaller than single level (τ₁ = 6.65 s against τ_S = 0.3 s, weights 1/4);
  - all-level reset 0.092 s⁻¹, no reset 0.092 s⁻¹: stimulus-free, the reset rule changes the rate by < 0.2%; the Level ℓ ≥ 2 share of S that survives a reset is too small at initial weights to matter. Interval clustering (≤ 0.5 s) matches Poisson in every mode.
  test_ms_event_rate.py (16 tests): report current (design and source hashes), run 0 of each mode reproduced exactly, OP-V12 values, an independent Gauss–Hermite approximation r_max·E[σ(γ_sig(S − θ₀))] inside every interval, single-level rate above the floor, multi-scale at the floor, EQ-RESET-2 leaves G_ℓ≥2 identical (msStepL1_higher_indep), τ_ℓ geometric. Linked from EQ-RESET-2 and REQ-TC-14. Windows and the Cowork VM gave identical event counts.
- **OSF Tables 5–11 and 19 against Tables 12 and 17.** New verification/python/osf_crosscheck.py: reads the pinned registers, applies the 37 Amendment 2 errata that name a cell, extracts every numeric criterion per code and role, and compares tables that state the same quantity. 42 codes, 21 also in Table 12 or 17; **11 flags, each with a reviewed disposition: 7 consistent, 4 findings (F57–F60)**. Report verification/reports/osf-table-crosscheck.json and docs/osf-table-crosscheck.md; test_osf_crosscheck.py fails on any new unreviewed flag (a planted change of one bound is caught).
- **References.** New verification/python/references_check.py: finds SRC-OSF by its sha256, splits the References (pp. 148–155) into entries (Table 15 text-layer glyph map), and matches them to APGI-References.bib by DOI, then by first author and year (title used to break ties). **77 record entries: 71 matched by DOI, 6 by author and year, 0 missing, 0 DOI conflicts**; 460 bib entries serve other documents. docs/references-check.md; test_references_check.py (recomputes when corpus and bib are present).
- verify_all.ps1 runs the three new scripts.

## Findings this round

- **F57 (author; Pred 4.A).** Table 12 H6 falsifies on "no change … (Δηₚ² < 0.02)"; Table 17 (allostatic) counts the interaction as absorbed by arousal when the covariate *reduction* is Δηₚ² ≥ 0.02. Two different quantities share one symbol, and Tables 8 and 19 state neither (both use Scenario E). The Pred 4.A re-registration (Amendment 2, R8) is the place to name one estimand.
- **F58 (author; Pred 5.C).** Table 9 confirms at η² ≥ 0.10, Table 19 at η² > 0.10. Boundary only; an erratum candidate.
- **F59 (author; Pred 7.G).** Table 12 H14 covers 7.A and 7.G but states only the 7.A criterion (four-group and patient-only McFadden ΔR² ≥ 0.05). Tables 11 and 19 confirm 7.G, the Amendment 1 confirmatory primary, on LRT p < 0.048, with ΔR² = 0.05 a reported smallest effect of interest. Table 12 does not state its own confirmatory primary's decision criterion.
- **F60 (author; Pred 6.A).** Table 10 attaches the occipital control (Hartigan p > 0.20) to 6.A; Table 19 attaches it to 6.B and confirms 6.A on the dip test plus a mixture ΔBIC > 10 that Table 10 omits.
- F57–F60 are disagreements inside the locked record. If the author wants them corrected, they can go into Amendment 2 as errata (A2-E42 …) **before the 2026-12-01 filing**; otherwise they stay findings. Nothing in the record was edited.
- **Observation (event rate).** Stimulus-free, at OP-V12 and initial weights, the multi-scale model fires at the floor hazard and the single-level core at 1.38 × the floor. A prediction reported at OP-V12 should state which mode it uses.

## Independent end-to-end audit

- **Baseline.** origin/main ae7cba0 equalled local main at the start; working tree clean; CI green on ae7cba0.
- **Final tree, full routine:** numbers at the top of this file. The new Lean block was built first on its own (`lake build Apgi.Core --wfail`, 7227 jobs), then in the full parallel build.
- **Defects found this round:** four numeric disagreements in the locked OSF tables (F57–F60). In this round's own work: (1) an EQ-RESET-2 Python link to a non-twin function (`ms_event_rate.run`), caught by `test_registry_state_is_fully_acknowledged` and removed; (2) a too-narrow first version of the cross-check that compared only codes present in Table 12 or 17 and so missed F58, widened to every code in two or more tables; (3) an inaccurate first disposition note on Pred 6.C, corrected after reading the cell; (4) two file transfers to this PC that delivered a stale copy of references_check.py, caught by checking the file on disk and re-sent before any run.
- **Limits.** The same agent did the work and the audit, on one PC. The cross-check is a numeric screen: criteria stated only in words are not compared (their text is in the JSON report for reading). The references match is heuristic (an author-year match is a candidate). The event-rate study fixes Π, Γ and w at initial values and θ_eff at θ₀; a fitted model can differ. No clean-clone run this round; CI has not run on the round-91 commits.

## Previous rounds

Round 90 (2026-11-29): Amendment 2 cards accepted (A2.1–A2.4), A2-E3 confirmed, F55 = zₜ, F31 (task 22 satisfied), all 2,206 records approved (61a), 67 memberships; Glossary and Thermodynamic-Grounding drafts; HTML indices in the corpus scan; F56 found. Round 89: F53 decided (EQ-MS-5, EQ-RESET-2), F54 decided, λ_allo and τ_allo registered. Round 88: F37–F39 and F50 answered as A2-E36…A2-E41; F36 decided; membership proposal. Round 87: F46–F52 answered (A2-E9…A2-E35). Rounds 81–86: the OSF record registered. Details in git history (ae7cba0, 873a6c5, 3a7d4eb, f16be93, f15a1fb, 3f88bf6, f0ac439, e5f0603).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-91 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then decide F57–F60 (add them to Amendment 2 as errata, or leave them as findings) **before** filing Amendment 2 on 2026-12-01.

### Author (Owner: Uxod)
**F57–F60.** Erratum or finding, per item (docs/osf-table-crosscheck.md). Decide before the filing if they are to be errata.
**File Amendment 2** on 2026-12-01 at osf.io/yk29g; then give Claude the amendment DOI: the registry closes B-14, KC-OSF-TIER-1F, KC-OSF-TIER-H5 and KC-OSF-T17-SEVERITY, and updates R4, R8, R10, the Table 12/15 records and the A2.6 errata; the Thermodynamic Grounding draft then names Amendment 2 in its companion line.
**Membership.** λ_allo and τ_allo (the θ_slow baseline of the Glossary's "Allostatic meta-learning"; no SSOT §11 module names it).
**O1.** Delete the stale APGI-November-2026 SSOT .docx if wanted (labelled, not removed).
**B-16 at release.** Tasks 23 (file names) and 25 (re-hash and re-source).
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI; re-render the SSOT PDF from the current draft (46217ed6…): the PDF in ZENODO renders an older draft.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**v1.2 drafts**, in the update plan §6 order: Figures (regenerate every simulation figure with the v1.2 core at OP-V12, stating the mode; needs the figure list from the v1.1 deposit), then Advances, Protocols and Protocols-JSON after B-14 is filed; Theoretical-Positioning; References.bib (v1.2 companion entries and DOI), README and CHANGELOG at release.
**After the filing:** register the Amendment 2 DOI and close B-14 and the three known conflicts; rerun osf_crosscheck.py on the amended record.
**TC-21 remainder, 62b remainder, 70 remainder, 61b, TC-25** as before.

## Rating (1–100) against the SSOT

Three columns: round 90 as recorded → initial (round 90's tree re-rated: pushed, CI green on ae7cba0) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: no new mechanism; three report generators in the established pattern (hashes, `--check`, tests).
- Mathematical correctness 97 → 97 → 97: F56's reduced cusp now proved to be the canonical cusp at a = −S, with its bistability and θ > 0 results; no open claim changes.
- Specification coverage 99 → 99 → 99: SSOT §9.5's reporting requirement met; TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 92 → 92 → 92: 218 theorems; the four new ones concern a v1.1 analogy, not an open claim.
- Testing 98 → 98 → 98: 703 tests; each new report has a staleness test and an independent check (Gauss–Hermite rate, planted register change).
- Reproducibility 96 → 97 → 96: round 90 pushed with CI green (re-rated up); round 91 is local until pushed; no clean-clone run.
- Documentation 98 → 98 → 98: two drafts accepted; two new generated documents (cross-check, references).
- Publication readiness 89 → 89 → 89: memberships, F56 and the reviews done, and the references verified; four new disagreements in the locked record found; nothing filed or tagged; blockers 12 of 18.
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

`generate_lean.py` hashes all thirteen registry files (now including blockers.json), so regenerate and rebuild after changing a production pin. If `test_production.py::test_production_run_report_is_current` fails, production or the pin changed: rerun production_report.py with APGI_IMPL_PATH at the pin and review the diff. If `test_recovery_pipeline.py::test_report_is_current` fails, the study design or code changed: rerun make_recovery_report.py and review the report diff (and GATE_EXPECTED if a gate outcome flips). If `test_osf_crosscheck.py::test_every_flag_is_reviewed` fails, a register cell or erratum changed a number that another OSF table states: read both cells and add a disposition in osf_crosscheck.py (consistent, with the reason, or a finding for the author); never edit the record. If `test_ms_event_rate.py::test_report_is_current` fails, the study design, the script or one of its apgi_ref primitives changed: rerun ms_event_rate.py and review the diff. If `check_consistency.py` reports `extraction_unverified`, `bridge_unverified`, `prediction_unverified` or `prediction_register_unverified`, a registry value, bridge record or prediction row changed without re-running extraction. If it reports `register_tier_conflict` or `register_code_unregistered`, Table 12 and Table 15 of the locked record disagree: that is an author item to acknowledge in known-conflicts.json, never something to fix by editing a verbatim cell. To find an evidence quote, run `python verification\python\find_quote.py SRC-ID "regex"`; to check one, run `python verification\python\find_quote.py SRC-ID --check "quote" PAGE`. A `declared_variant` divergence needs `module` and `model_form` fields, and the module must export that MODEL_FORM. New register tables go in hypotheses.json `registers` (table description with `columns`, rows with verbatim cells and page evidence; a page-split row as head and tail `cells`); extraction then verifies them with `verify_table`. New Lean theorems need an equation link in equations.json and a `#guard_msgs` axiom pin; `axiom_check` rejects any axiom outside [propext, Classical.choice, Quot.sound].

After editing a v1.2 draft, re-pin it in source-manifest.json (`test_v12_draft_pins_are_the_live_drafts` fails otherwise) and keep backups outside docs/apgi-v-1-2/ and the corpus: extraction finds pinned files by hash anywhere in the corpus, so a backup there can satisfy a stale pin. After a bibliography change, run `python verification\python\check_dois.py --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib --md docs\apgi-v-1-2 --write` (needs the network; Windows reaches Crossref, the VM does not).

After renumbering or restructuring the SSOT, run `ssot_locators.py`: it lists every registry or source locator that no longer names an existing section or no longer points at the section holding its record. Write SSOT references as `SSOT §n` (the resolver does not see a bare `§n`).

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The round-86 registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
