# APGI verification: remaining tasks

State as of 2026-11-29 19:49 ET (round 89, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **d09d1577…**, pinned as SRC-SSOT-V12D; was 036b4dae…: hand edits for F53 and F54, then `make_ssot_tables.py` rewrote its registry-derived parts). Mathematical Specification draft re-pinned (SRC-MATHSPEC-V12D **302b91f9…**; was 7121224b…). Registry **spec 0.7.0** (was 0.6.0), thirteen files, registry hash **1a2ba63f…** (Apgi/Spec.lean; was 3298c4f2…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **3f88bf6** (round 88, pushed by the author; `git ls-remote` read 2026-11-29). Local, **not pushed**: the round-89 commits. CI has not run on them; this session could not read the Actions status of 3f88bf6 (no API access).
  - apgi-implementation: origin/main 1078826, CI green (run 46172623145). Unchanged.
  - apgi-validation: pin 604a3d9, unchanged.
- Round 89 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 19:25–19:49): SSOT tables rewritten and re-pinned (d09d1577…); section index **244 registry locators, 0 problems**; release corpus exit 0 (**0 uncited hits**, 0 pin problems; the new pattern KC-U-INPUT included); extraction **2,140 verified, 0 failed** (100 parameters); `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback; consistency **7 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **670 passed, 1 skipped** (start of round 668 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report (`--lean-ok`): **214 theorems** axiom-audited (205 + 9).
- Rating against the SSOT (1–100, nine dimensions): **overall 95 (round 88) → 95 (re-rated) → 95**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: Amendment 2; filing planned 2026-12-01 at osf.io/yk29g), B-16 (author: tasks 23 and 25; task 22 see F31), B-17 (external: reviewers).
- v1.2 documents (docs/v1.2-release-corpus.md): **10 of 20** deposit files have a v1.2 working draft (unchanged). Glossary and Thermodynamic-Grounding now have a change list each (see below), not a draft.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts** (15 patterns; KC-U-INPUT added).
- SSOT locators: **244 of 244** resolve and pass their anchor checks.
- Conformance tests TC-01…TC-26: **23 pass, 2 partial (TC-01 approvals; TC-21: 10 deposit files without a draft), 1 not implemented (TC-25, application layer)**.
- OSF record registered and PDF-verified: every table (1–23) and every prose passage from p. 1 to the end of Appendix E. Not registered: the References.
- Lean: **214 theorems in 10 modules** (205 + 9 in Apgi/Coverage.lean for F53), all axiom-pinned; no sorry, admit or axiom declaration.
- Equations: **61 of 61** with a Lean-backed statement (EQ-MS-5 and EQ-RESET-2 added). Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (38 pass, 2 partial, 3 open, 1 not implemented). Parameters: **101** (λ_allo, τ_allo added). Known conflicts: 3 open entries, 7 detections. Records: 2,202, 0 approved (61a). Errata: 41 (A2-E1 … A2-E41), Proposed.
- Author findings still open: **F55** (new), A2.1–A2.4 (proposals laid in the draft, awaiting acceptance), A2-E3 confirmation, F31, F3, F7, F8, F10, F23. Closed this round by author decision: **F53, F54**.

## Done this round (2026-11-29, round 89)

The author pushed round 88 and asked Claude to implement the proposed fixes for F53 and F54, record the filing answers, suggest how to handle the Amendment 2 open items, and continue the backlog.

- **F53, part 1: Ψ inside the integrated drive (EQ-MS-5).** The multi-scale integrator takes the level input a_ℓ = |Ψ(z_ℓ)|_ex when the valence transform is on and |z_ℓ|_ex when it is off. Reason: SSOT EQ-MS-1 already puts Ψ in the level salience, and SSOT §12.6's statement that EQ-MS-3 and EQ-MS-2 agree under slowly varying gains holds only if both use the same input; Ψ is pointwise nonlinear, so it cannot act after integration. Default unchanged (Ψ off). Edited: SSOT §12.6 (new display EQ-MS-5 and the G_ℓ sentence), Math Spec §8.3 (Eq. 52 and text) and its v1.2 change list, Dynamical Formulation §12 (Eq. 22 and the open-points sentence) and §19 Table 3 Step 15, Notation Appendix G_ℓ row and aggregation row.
- **F53, part 2: the multi-scale reset acts on states (EQ-RESET-2).** On B(t) = 1 in multi-scale mode: G₁ ← ρ_retain·G₁ and x ← ρ_retain·x (reservoir active); G_ℓ for ℓ ≥ 2 unchanged. Reason: S is a read-out with no state of its own; resetting every level would cap every stratum's memory at about 1/(ν·ln(1/ρ_retain)), 4.3–14.4 s at ν = 0.1 s⁻¹, below the Level-2 band. Edited: SSOT §9.5 (EQ-RESET-2 and its paragraph) and §10 Step 12, Math Spec §13 multi-scale mode, Dynamical Formulation §12 and Table 3 Step 14. SSOT §9.5 now requires the stimulus-free event rate in multi-scale mode at the declared operating point to be reported (the Level ≥ 2 share of S survives a reset).
- **Lean (Apgi/Coverage.lean, 9 theorems, axiom-pinned).** `msLevelInput_off`, `msLevelInput_on`, `msLevelStep_fixed`, `ms_stationary_agree` (at the stationary point with constant gains, EQ-MS-3 equals EQ-MS-2 of the same input), `ms_stationary_agree_iff` (and only for the same input), `msResetL1_higher`, `msAgg_resetL1` (the read-out falls by (1 − ρ)·c₁·G₁ only), `msStepL1_higher_indep` (Levels ℓ ≥ 2 evolve as if no event occurred), `msResetAll_iterate` (an all-level reset leaves ρ^k of every stratum after k events). Python twins: `apgi_ref.ms_level_input`, `ms_level_step`, `ms_reset_level1`, `ms_reset_all`; tests `test_twin_ms_level_input_stationary`, `test_twin_ms_reset_level1` (the latter also recomputes the 4.3/14.4 s memory bound).
- **F54: u(t) is urgency only.** The Level-0 sensory input is written as the registered observations xᵉₜ, xⁱₜ; the reservoir input is the stacked error vector zₜ = [zᵉₜ, zⁱ_eff,t]ᵀ, which is how Math Spec §10 already defined it. No new letter. Edited: SSOT symbol table (u(t) row; new zₜ row) and EQ-RES-1 with its paragraph; Math Spec symbol row, §8.4, Eq. 57 and text, the amplification form, Table 3 Step 17; Dynamical Formulation line 87, Eq. 34, Table 3 Steps 1 and 19, the masking passage; Notation Appendix rows for zₜ, W_in, ρ_eff, the heterogeneous-τ note and the reservoir rows; Paper 2 (§4 Eq. 1, Eq. A.5, the appendix loop, two prose mentions); APGI-Specifications.md EQ-RES-1. Registry: EQ-RES-1 latex, symbols.json (u_urg meaning, new z_vec, a rule), new corpus pattern **KC-U-INPUT** (P1) with seeded and clean fixtures; Lean `resStep` binder renamed; `apgi_ref.reservoir_step` argument renamed. The SSOT's quotation of the proposed-SSOT interface "R(r, u; W, τ_r)" is a quotation and stays.
- **λ_allo and τ_allo registered** from SRC-NOTATION (v1.0 p. 14 definition; p. 38 table), spec 0.7.0. τ_allo is stored in s (21,600–57,600) with both range ends verified from the p. 14 quote through a new `units.json` scale (h → s); λ_allo's range [1.7×10⁻⁵, 4.6×10⁻⁵] s⁻¹ binds the page only, because the PDF text layer writes × as a private-use glyph.
- **Amendment 2 (author's answers recorded).** Filing planned 2026-12-01 at osf.io/yk29g; no Protocol 0, 1 or 4 data collected before filing (blockers.json B-14 gate; status text). Draft (https://claude.ai/artifact/KoqCqBjwHTPNSG5Swghgqn): five suggestion cards from the start of round 89 hold the A2.1–A2.4 proposals; six more cards update the open-items list (lead sentence; the A2-E3 recommendation; the no-data item ticked; the planned date; the DOI step; a Timing sentence noting that the proposed Pred 1.G block makes A2.3 precede Protocol 1 data collection). Nothing is accepted on the author's behalf.
- **A2-E3 recommendation: confirm it.** Everywhere else the record states the 30% gate per participant (pp. 67, 71, 91, 122); every Protocol 4 contrast is within-subject across the four sessions, so dropping one session would make missingness depend on the metabolic state. The session-only reading can run as a sensitivity analysis on the retained data.
- **Glossary and Thermodynamic-Grounding (update plan §6, first in order).** Both exist in the deposit only as PDFs whose text layers split words and drop brackets and sub/superscripts, so a converted draft would not be faithful. Delivered instead as change lists for the source documents: `Claude outputs/APGI-Glossary-v1.2-changes.md` (version line; the LNN entry's u(t) → zₜ; new entries Bₜ, OP-V12, u(t), Π_rel, κ_up, θ_floor, zₜ, a_ℓ, multi-scale reset) and `Claude outputs/APGI-Thermodynamic-Grounding-v1.2-changes.md` (cusp in the canonical form V = x⁴/4 + a·x²/2 + θ̃·x with a < 0, which removes the v1.1 symbol u_t; "recovers the gate" only as a → 0⁻; κ_syn for the registered band; citations).

## Findings this round

- **F55 (author).** What drives the reservoir: Math Spec §10 feeds it the standardized errors [z_e, z_i^eff]; the v1.1 Paper 2 (Eq. 1, appendix loop: "acquire sensory and interoceptive input u(t)") and the v1.1 Notation Appendix ("input signal (exteroceptive or interoceptive)") read as raw input. Round 89 follows the Math Spec, which is the only source that defines the input, and writes zₜ in every draft; if the author chooses observations instead, the reservoir input becomes the pair xᵉₜ, xⁱₜ, again with no new symbol.
- **Observation.** The Thermodynamic Grounding's adopted cusp uses u_t = θ_t − S_t, a fourth v1.1 meaning of u; the change list replaces it with θ̃ (SSOT EQ-CUSP-1, D5).
- **Observation.** `C:\Claude\Projects\ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf` renders an earlier SSOT draft; `release_corpus.py --export` will reject it until it is re-rendered from d09d1577….

## Independent end-to-end audit

- **Baseline.** origin/main 3f88bf6 equalled local main at the start; working tree clean.
- **Final tree, full routine:** numbers at the top of this file.
- **Defects the tools caught this round:** all in my own work; none in existing code, proofs or tests. `--wfail` rejected one proof (`msAgg_resetL1`: a deprecated `if_pos` left an `if True` goal; fixed with `↓reduceIte`). The first full run failed 7 tests: my two new parameters had been inserted into `retired_parameters` instead of `parameters` (extraction found no entry; moved); the seeded corpus lacked a KC-U-INPUT example (added, with a clean counter-example); the crosswalk titles of SSOT Step 12 and Dynamical Formulation Step 1 were stale (updated); the SSOT equation list of test_registry_files lacked EQ-MS-5 and EQ-RESET-2 (added; 55); APGI-Specifications.md still wrote W_in u(t) (fixed); the Spec.lean and release-corpus reports were stale (regenerated). The second full run passed.
- **Limits.** The same agent did the work and the audit, on one PC. F53 and F54 are author decisions on Claude's proposals; the Lean theorems prove the stated algebra (stationary agreement, reset scope), not that the multi-scale model describes the brain. The 4.3–14.4 s memory bound is a mean-field estimate for Poisson events. The drafts are untracked, so their checks run locally only. No clean-clone run this round.

## Previous rounds

Round 88 (2026-11-29): F37, F38, F39 and the F50 direction cell answered as A2-E36…A2-E41; F36 decided (integrate-then-weight; 2 theorems); Supplementary symbols mapped; 10-file dispositions; 69-parameter membership proposal. Round 87: F46–F52 answered as Amendment 2 errata A2-E9…A2-E35; the OSF precision variant proved (5 theorems). Round 86: the rest of the OSF record registered (2,202 records); F46–F52 found. Round 85: F40–F45 answered (A2-E1…A2-E8); 68 prose registers. Round 84: OSF Table 3 and the exclusion passages. Round 83: OSF Appendix E; verify_all Lean fallback. Round 82: OSF Table 19; F39. Round 81: D16; DF §19 aligned; Competing-Theories and Supplementary drafts; OSF Table 17; F36–F38, O1. Details in git history (3f88bf6, f0ac439, e5f0603, 2a065bb, f1c0d48, 05952a6, c545dcd).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-89 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then read the Amendment 2 draft's suggestion cards (A2.1–A2.4 and the open-items list) and accept or revise each one.

### Author (Owner: Uxod)
**A2.1–A2.4 (B-14).** Accept or revise the proposal cards: Pred 1.F's estimand (and its single-sample falsification limit), the atomoxetine arm, Pred 1.G (method, statistic, rule, falsifier, N; relation to Pred 6.A), the criterion-shift rule (and its power at N = 55). Confirm A2-E3 (recommended) or choose the session-only reading.
**File Amendment 2** on 2026-12-01 at osf.io/yk29g; then give Claude the amendment DOI: the registry closes B-14, KC-OSF-TIER-1F and KC-OSF-TIER-H5, and updates R4, R8, R10, the Table 12/15 records and the A2.6 errata.
**F55.** Reservoir input: standardized errors zₜ (Math Spec §10; round 89 default) or the observations xᵉₜ, xⁱₜ (the v1.1 Paper 2 reading).
**Glossary and Thermodynamic-Grounding.** Apply the two change lists in `Claude outputs/` to the source documents, or send the sources (.docx) so Claude can make the drafts.
**Confirm round-88 answers.** A2-E36 … A2-E41, the F36 choice, the Supplementary mapping, the 10-file dispositions (update plan §6), the 69-parameter proposal (docs/extension-membership-proposal.md; λ_allo and τ_allo are now registered and need a module too).
**O1.** Delete the stale APGI-November-2026 SSOT .docx if wanted (labelled, not removed).
**F31 / B-16.** Confirm task 22 is satisfied by the v1.1 APGI-Advances; tasks 23 and 25 at the release.
**61a.** Approve records per register (2,202) and the membership proposal. Closes TC-01.
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI; re-render the SSOT PDF from the current draft.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**Multi-scale event rate (F53 follow-up).** Simulate the stimulus-free event rate in multi-scale mode at OP-V12 with the Level-1 reset and report it, as SSOT §9.5 now requires.
**v1.2 drafts**, in the update plan §6 order: Figures (needs the core rerun), then Advances, Protocols and Protocols-JSON after B-14 is filed.
**Cross-check Tables 5–11 and 19 against Tables 12 and 17** (numbers per code, pinned and read).
**References.** Register the record's reference list and compare it with APGI-References.bib.
**TC-21 remainder, 62b remainder, 70 remainder, 61b, TC-25** as before.

## Rating (1–100) against the SSOT

Three columns: round 88 as recorded → initial (round 88's tree re-rated: pushed; no new defect found in it) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one new corpus pattern on the existing scan; no new mechanism.
- Mathematical correctness 96 → 96 → 97: the two multi-scale choices the Math Spec left open are fixed and backed by proved statements (stationary agreement only for the same input; reset scope and the all-level erosion).
- Specification coverage 99 → 99 → 99: TC-01 and TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: reference functions added; no production change.
- Proof completeness 91 → 91 → 92: 214 theorems; open claims unchanged.
- Testing 98 → 98 → 98: 2 new twin tests; the u(t) collision is now a corpus check, not only a reading.
- Reproducibility 96 → 96 → 96: round 89 is local until pushed; no clean-clone run.
- Documentation 97 → 97 → 97: F53/F54 carried into five drafts; two change lists for drafts the PDFs cannot supply.
- Publication readiness 87 → 87 → 88: every Amendment 2 value has a literature-based proposal in the draft and the filing date is set; nothing is filed yet. Blockers 12 of 18.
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
