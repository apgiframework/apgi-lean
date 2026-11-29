# APGI verification: remaining tasks

State as of 2026-11-29 16:36 ET (round 88, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **036b4dae…**, pinned as SRC-SSOT-V12D; was 91128209…: `make_ssot_tables.py` rewrote its registry-derived parts from this round's registry; no hand edit). Registry **spec 0.6.0**, thirteen files, registry hash **3298c4f2…** (Apgi/Spec.lean; was 5b7abbe0…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **f0ac439** (round 87, pushed by the author). Local, **not pushed**: the round-88 commits. CI has not run on them.
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 88 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 16:15–16:36): SSOT tables rewritten and re-pinned (036b4dae…); section index **240 registry locators, 0 problems**; release corpus exit 0 (**0 uncited hits**; the Dynamical Formulation, Competing-Theories, OSF and Supplementary drafts re-hashed); extraction **2,138 verified, 0 failed**; `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback (an earlier run of this round needed the sequential fallback of round 83); consistency **7 open (acknowledged), 0 unacknowledged, 0 stale** (no `erratum_unbound`, no `orphan_theorem`); pytest with production **668 passed, 1 skipped** (start of round 656 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): **205 theorems** axiom-audited (203 + 2).
- Rating against the SSOT (1–100, nine dimensions): **overall 95 (round 87) → 95 (re-rated) → 95**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2, with §A2.6), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.1 → v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged); the other 10 now each have a proposed disposition (docs/v1.2-update-plan.md §6: all revision, none carry-forward).
- Corpus-pattern hits: **0 uncited in the v1.2 drafts**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **23 pass, 2 partial (TC-01 approvals; TC-21: 10 deposit files without a draft), 1 not implemented (TC-25, application layer)**.
- OSF record registered and PDF-verified: every table (1–23) and every prose passage from p. 1 to the end of Appendix E. Not registered: the References.
- Lean: **205 theorems in 10 modules** (203 + 2 in Apgi/Coverage.lean: the F36 relation between per-level integration and one leak), all axiom-pinned; no sorry, admit or axiom declaration.
- Equations: 59 of 59 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (38 pass, 2 partial, 3 open, 1 not implemented). Parameters: 99. Known conflicts: **3 open entries, 7 detections** (KC-OSF-T17-SEVERITY added: F38 acknowledged). Records: 2,202, 0 approved (61a). Errata: **41** (A2-E1 … A2-E41; F37–F52), Proposed.
- Author findings still open: **F53, F54** (new this round), A2.1–A2.4 design values, F31, F3, F7, F8, F10, F23. Closed this round by an adopted answer: F36, F37, F38, F39, the Supplementary symbols, O1.

## Done this round (2026-11-29, round 88)

The author pushed round 87 and asked for the best answers to the remaining author items, implemented. Each answer is either an Amendment 2 entry in `hypotheses.json` `errata` (bound to the locked words by `check_consistency.py`), an edit of an untracked v1.2 draft, or a proved Lean statement. Proposed by Claude and adopted at the author's instruction; open to revision until Amendment 2 is filed.

- **A2.6 review (F47, F48, F50 first).** Each round-87 reading was re-checked against the record's own rules and kept. F47: Pred 7.A already holds the univariate HEP model inside its four-group analysis, so moving the MCS vs. VS/UWS contrast to descriptive reporting there removes no falsification route from the series. F48: the interval rule is the series' convention on both sides (Pred 0.A and Pred 1.E state it for confirmation and falsification), and confirmation still needs Scenario A, so the reading does not make confirmation easier than falsification. F50: one refinement, **A2-E36**: Table 10's Pred 6.C direction cell ("Both measures show critical slowing") would still read as a conjunctive rule; it now names AC1 as the decision criterion and RT as the behavioral tier. A2-E3 (per-session gate, participant excluded) reviewed and kept: it is the only reading that keeps the four-session crossover balanced.
- **F38 (A2-E37 … A2-E39; KC-OSF-T17-SEVERITY).** Rule (note after Table 17): a row carries the Table 15 tier of the code whose pre-registered falsifier it states; codes cited only as confirming or convergent evidence keep their own tier. Every other Table 17 row already obeys it. The interoceptive-precision row becomes Severity B (Pred 1.F, as A2.1 does for H4). The ignition row's falsifier is α_psy (Pred 1.E, tier A), so in the locked record it agrees with Table 15; because A2.3 moves Pred 1.E to B, its grade follows A2.3 (A through the proposed neural steepness test once registered, B until then). New detector `check_consistency.t17_severity_check` reports the four literal disagreements; KC-OSF-T17-SEVERITY acknowledges them until filing.
- **F39 (A2-E40).** Note after Table 19: where Table 15 states a criterion that the code's Table 19 row omits, the Table 15 criterion applies as stated; the note names all five remaining omissions (0.A–0.C ≥ 2-failure rule, 2.D permutation test, 3.A ΔR² > 0.02, 3.C contrast null p > 0.20, 4.A–4.C BF₁₀ ≥ 100; 2.C closed by A2-E21). Keeps the locked Table 19; no decision rule changes.
- **F37 (A2-E41; Competing-Theories draft).** The OSF's Table 1 drive u(t) is mapped to SSOT S_inst(t) (EQ-DRIVE-1), with SSOT's u(t) named as urgency. The Competing-Theories v1.2 draft writes Eq. 1 as S_inst,t, says why the v1.1 uₜ is retired, and states Eq. 3 as the minimal-core form, equal to θ_eff(t) with the read-out extensions at their SSOT defaults (§8.5).
- **F36 (Dynamical Formulation draft; Lean).** Canonical form: Math Spec Eqs. 52–53, which SSOT §12.6 already names (EQ-MS-3, integrate-then-weight, no second leak). DF Eq. 22 and §19 Table 3 Steps 9, 14 and 15 now state per-level integrators and the weighted read-out. **Lean (Apgi/Coverage.lean, 2 theorems, axiom-pinned, linked to EQ-MS-3):** `msLevelStep_agg_of_common_rate` (with one rate for all levels, per-level integration then weighting equals one leak on the aggregate) and `msLevelStep_ne_singleLeak` (with two different level rates, no single leak at any rate reproduces it); float64 twin `test_twin_ms_level_step_vs_single_leak`.
- **Supplementary symbols (Supplementary Materials draft).** ρ_S → ρ_retain on the reservoir state (Notation Appendix v1.2: "ρ_S is not used"), in four P2 sheets; η_B → δ_ref (fast post-ignition threshold elevation, 0 by default, [0.1, 0.5] AU when on; the unsourced 0.05 lower bound dropped); λ_allo kept (already the Notation Appendix symbol, λ_allo = 1/τ_allo, τ_allo = 6–16 h). F52's η_Π, ρ_Π, Πⁱ_opt stay record-only (they exist only in the OSF variant that A2-E35 maps).
- **O1.** The APGI-MD-1-1 copy no longer exists. The remaining stale copy, `C:\Claude\Projects\APGI-November-2026\APGI-Single-Source-of-Truth.docx` (2026-11-25, sha256 2572664d…), now has a sidecar `…docx.STALE-NOT-CANONICAL.txt` naming the pinned draft; the file itself is untouched (deleting it is the author's call).
- **v1.2 documents.** docs/v1.2-update-plan.md §6: a proposed disposition for each of the 10 deposit files without a draft (all revision, with what changes and in which order).
- **61a, second part.** docs/extension-membership-proposal.md: each of the 69 manifest-free parameters placed by the SSOT §11 module table or its role (11 core, 38 in named SSOT §11 modules, 18 measurement, observation or record; 2 need an author decision: γ_M^θ, γ_A^θ of the reduced allostatic form). Nothing is approved or assigned in the registry.
- **Amendment 2 working draft** (https://claude.ai/artifact/KoqCqBjwHTPNSG5Swghgqn) §A2.6: six rows added (A2-E36 … A2-E41), heading, basis and timing lines updated. blockers.json B-14 names A2-E1 … A2-E41.
- **Tests.** New test_errata_r88.py (12 cases): every answer bound and owned; Pred 6.C's three Table 10 cells agree; with the errata applied every Table 17 row's grade equals the tier of its falsifier's code; the F39 note lists exactly the omissions recomputed on the corrected Table 19; the Table 1 mapping names EQ-DRIVE-1 and EQ-URG-1; the draft carries each answer. Two draft-fidelity tests (Tables 17 and 19) now skip note rows; test_errata_f46_f52.py scopes itself to A2-E9 … A2-E35.

## Findings this round

- **F53 (author).** Math Spec v1.2 multi-scale mode leaves two choices open, now visible in DF §12: whether the valence transform Ψ enters the integrated drive (Eq. 52 integrates |z_ℓ|_ex; Eq. 20 applies Ψ to the instantaneous salience), and which level integrators the post-ignition reset S ← ρ_retain·S scales (all levels, or Level 1 only; resetting identity-scale strata at every perceptual ignition is a strong commitment).
- **F54 (author).** u(t) has three meanings in the v1.2 corpus: urgency (SSOT EQ-URG-1, symbol table), the reservoir input (SSOT EQ-RES-1, Math Spec §13 Step 17) and the Level-0 sensory input (Math Spec §8.4, DF Table 3 Step 1). A2-E41 fixes the OSF's fourth meaning (the drive); one of the remaining two needs another name in the SSOT and Math Spec.
- **Observation.** Pred 3.C confirms specificity by "contrast null p > 0.20" (Table 15), with no equivalence bound, while the series reads every other null by an interval rule. No erratum proposed: an equivalence bound would be a new assumption.

## Independent end-to-end audit

- **Baseline.** origin/main f0ac439 equalled local main at the start; working tree clean.
- **Final tree, full routine:** numbers at the top of this file.
- **Defects the tools caught this round:** four, all in my own work; none in existing code, proofs or tests. `--wfail` rejected an unused simp argument in the new theorem (removed). Two draft-fidelity tests indexed note rows that the new notes added (they now skip notes). My F39 recomputation first counted codes Table 19 does not hold (2.G, MS-H1/H2) because it used a different number pattern from F39's own test (now the same pattern and filter). The first full run failed `test_every_cited_prediction_code_is_registered`: my known-conflicts text named the unregistered code "Pred 1.G" (reworded; full routine rerun).
- **Limits.** The same agent did the work and the audit, on one PC. The round-88 commits are not pushed, so CI has not run on them. The answers are readings of the record's own rules (Table 15 governs tiers, one estimand per code, the interval rule) and of SSOT §12.6; the author confirms or revises them before filing. The drafts that carry them are untracked, so their checks run locally only. No clean-clone run this round.

## Previous rounds

Round 87 (2026-11-29): F46–F52 answered as Amendment 2 errata A2-E9…A2-E35; the OSF precision variant proved (5 theorems). Round 86: the rest of the OSF record registered (2,202 records); F46–F52 found. Round 85: F40–F45 answered (A2-E1…A2-E8); 68 prose registers. Round 84: OSF Table 3 and the exclusion passages. Round 83: OSF Appendix E; verify_all Lean fallback. Round 82: OSF Table 19; F39. Round 81: D16; DF §19 aligned; Competing-Theories and Supplementary drafts; OSF Table 17; F36–F38, O1. Details in git history (f0ac439, e5f0603, 2a065bb, f1c0d48, 05952a6, c545dcd).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-88 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then read §A2.6 rows A2-E36 … A2-E41 of the Amendment 2 draft and confirm or revise them.

### Author (Owner: Uxod)
**A2.1–A2.4 design values (B-14).** Pred 1.F's estimand (A2.1); the atomoxetine arm (A2.2); the code, method, statistic, rule, falsifier and N of the neural steepness test (A2.3, which also sets the Table 17 ignition row's grade, A2-E37); the criterion-shift rule and falsifier (A2.4). Then confirm no Protocol 0, 1, 4 or 6 data exist, file on OSF, and give Claude the DOI and date.
**F53.** Ψ inside the integrated drive; which integrators the reset scales.
**F54.** Rename one of the two remaining u(t) meanings (reservoir input or sensory input).
**Confirm round-88 answers.** A2-E36 … A2-E41, the F36 choice, the Supplementary mapping, the 10-file dispositions (update plan §6), the 69-parameter proposal (docs/extension-membership-proposal.md).
**O1.** Delete the stale APGI-November-2026 SSOT .docx if wanted (labelled, not removed).
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**61a.** Approve records per register (2,202) and the membership proposal. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**Register λ_allo and τ_allo** from SRC-NOTATION (v1.0 p. 14; the PDF text layer drops "×", so the quote binds the page, not the numbers).
**v1.2 drafts**, in the update plan §6 order: Glossary and Thermodynamic-Grounding first.
**Cross-check Tables 5–11 and 19 against Tables 12 and 17** (numbers per code, pinned and read).
**References.** Register the record's reference list and compare it with APGI-References.bib.
**TC-21 remainder, 62b remainder, 70 remainder, 61b, TC-25** as before.

## Rating (1–100) against the SSOT

Three columns: round 87 as recorded → initial (round 87's tree re-rated: pushed; no new defect found in it) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one new detector (Table 17 tiers) on the existing reconcile mechanism.
- Mathematical correctness 95 → 95 → 96: the F36 choice rests on a proved equivalence condition and a proved separation, not on wording.
- Specification coverage 99 → 99 → 99: TC-01 and TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 90 → 90 → 91: 205 theorems; open claims unchanged.
- Testing 98 → 98 → 98: 12 new cases; F38 now detected by the consistency check, not only pinned in a test.
- Reproducibility 96 → 96 → 96: round 88 is local until pushed; no clean-clone run this round.
- Documentation 97 → 97 → 97: per-file plan for the 10 missing drafts; membership proposal.
- Publication readiness 86 → 86 → 87: every author item the record mirror and the drafts raised through F52 has an adopted, tested answer; Amendment 2 waits only on the four design values and filing. Blockers 12 of 18.
- **Overall 95 → 95 → 95.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records record decisions, not truth.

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
