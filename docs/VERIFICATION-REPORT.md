# APGI formal verification: report (round 94, 2026-11-30)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 c9a18ead… (round 94 labelled two Appendix-A r_max settings;
registry-derived tables regenerated, no other hand edit). Production code is checked through
pinned cross-tests: apgi-implementation at 7ec6313 (run here at 1078826, which adds only a lint
fix) and apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is
checked through its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo
deposit manifest (10.5281/zenodo.23551315, 20 files), read directly from the ZENODO folder this
round.

Round 94 delta (details in docs/REMAINING-TASKS.md):
- The author confirmed the push (origin 608a3b4, CI green) and decided two items: λ_allo and τ_allo are *Descriptive* (no parameter unassigned), and APGI-Specifications stays internal.
- Two more v1.2 drafts (Figures, Theoretical-Positioning; 14 of 20).
- The audit found that Paper 1's recovery and sensitivity results (Stan fits, R̂ < 1.01, a 10,000-run sweep) have no executed analysis in the code release they cite (**F61**, now a P0 corpus pattern). It also found that the SSOT PDF in the ZENODO folder renders an older draft. A current rendering was made and passes the export check.

Round 95 addendum (2026-11-30, 14:00 ET): F61 decided (withdraw, SSOT §17) and applied to the Paper 1 draft, so the release corpus has 0 uncited corpus-pattern hits again. All 15 v1.2 drafts were converted to .docx (docs/apgi-v-1-2-docx; every .md text block found in its .docx; a cell-splitting `|` defect in Competing-Theories Table 1 fixed in the converter), and PDFs were delivered to C:\Claude\Projects\Zenodo-version1-2. They are working-draft renderings, not final deposit files: version lines, the v1.2 DOI and the Amendment-2 wording come at the release. The SSOT PDF there passes the export check; the OSF PDF is the locked v1.1 record, unchanged. No Lean, registry or production file changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. An approval records an author's decision, not a truth. Every figure below
has a numerator and a denominator. Earlier reports are in git history (608a3b4, 4d6e711).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.**

- Every proof builds with `lake build --wfail`, and every theorem's axioms are pinned (218).
- CI is green on 608a3b4; the round-94 commits are local.
- 13 of the 18 SSOT release blockers are closed. Of the 5 open, 3 wait on the author (B-11, B-14, B-16 task 25) and 2 on external people (B-07, B-17).
- 14 of the 20 v1.1 deposit files have a v1.2 draft.
- Conformance: 24 of 26 pass. TC-21 is partial (6 drafts missing; 7 uncited F61 hits in the Paper 1 draft), and TC-25 is not implemented (application layer).
- F61 is decided (round 95): the Paper 1 recovery and sensitivity numbers are withdrawn in the v1.2 drafts.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM), `verification/verify_all.ps1`
with apgi-implementation at 1078826:
- Baseline on 608a3b4 (08:07–08:23): every step exit 0; 12 drafts, 0 uncited hits; extraction 2,140 / 0; lake 7248 jobs green; pytest 730 passed / 1 skipped; validation 15 / 2.
- Final registry (08:25–08:48):
  - `make_ssot_tables.py` re-pinned the SSOT ad5b40ff… → c9a18ead…; `ssot_locators.py --write` exit 0.
  - `release_corpus.py --zenodo … --write`: **14 of 20** drafted, **7 uncited hits** (all KC-UNEXEC-SIM, Paper 1), 0 pin problems; exit 1 by design.
  - Extraction: **2,140 verified, 0 failed**. `generate_lean.py`: registry hash 841c0c00… → 7163863e….
  - **`lake build --wfail`: Build completed successfully (7248 jobs)**; 218 theorems.
  - `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**.
  - `osf_crosscheck.py`: 9 flags, 0 unreviewed, 0 findings. `references_check.py`: 77 of 77. `release_repin.py`: 9 pins, 44 rows (34 candidates).
  - `submission_readiness.py`: not ready (B-11, B-14, B-16); 6 content-ready, 7 work remaining, 3 not drafted, 3 at release, 1 locked.
  - pytest with production: **731 passed, 1 skipped**. test_production_validation.py at 604a3d9: **15 passed, 2 skipped**. make_report: pilot 6 of 7.
- `release_corpus.py --export`:
  - `ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf` is **STALE** (registry 0.6.0; draft bb7dbab2; EQ-RESET-2 and EQ-MS-5 missing).
  - `Claude outputs\APGI-Single-Source-of-Truth-v1.2-draft-c9a18ead.pdf` is **OK**.
- F61 evidence: apgiframework/apgi-framework cloned at tag v1.1.0 (0594501). figures/v1_0/paper1/generate_figS1.py and generate_figS2.py were read; figures/v1_1/README.md and MANIFEST.json state P1S1/P1S2 pending; apgi-implementation gates/k7c-results.json was read.
- P2F4: `mask_model.crit_isi` at tag v1.1.0 with G = 0.96716 gives 8.75 / 26.0 / 89.75 / 131.0 / 167.0 ms for ρ_res = 0.70 / 0.80 / 0.90 / 0.92 / 0.93, the deposit's values after rounding.
- GitHub Actions "APGI verification": success on 608a3b4 (run 46424405261), 4d6e711, ae7cba0, f16be93, 3f88bf6 (API read 2026-11-30 13:05 UTC).
- Clean clone: fresh clone of fe0d649 (09:00–09:23 ET, .scratch/r94/clone94.log): `lake exe cache get` 9,116 Mathlib files; `generate_lean.py` leaves no diff; **`lake build --wfail` green (7248 jobs)**; consistency 7 / 0 / 0; traceability and approval list regenerate with no diff; pytest **662 passed, 70 skipped, 0 failed** (the skips need the untracked drafts or the corpus, as in CI).

## 3. Proof and test coverage

- Theorems: **218 in 10 modules**; all axiom-audited; no sorry, admit or axiom declaration.
- Registered equations with a Lean-backed statement: 61 of 61.
- Parameters: 101, each with verified evidence or a computed rule. Membership: 30 counted in CFG-CORE, **71 assigned (author-approved), 0 unassigned**.
- Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented).
- Conformance tests: **24 pass, 1 partial (TC-21), 1 not implemented (TC-25)**.
- Release blockers: **13 of 18 closed**.
- OSF record registered and PDF-verified: all 23 tables and all prose from p. 1 to the end of Appendix E; the References (77) checked against APGI-References.bib.
- v1.1 deposit files with a v1.2 draft: **14 of 20**.
- Claims: 46 (41 proved, 2 assumed, 3 unresolved). Records: 2,206, all approved. Errata: 51.
- Known conflicts: 3 open entries, 7 detections, all acknowledged. Corpus patterns: **17**.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **A stated simulation result needs its run.**
   - Paper 1 (v1.1 and the v1.2 draft) and APGI-Figures v1.1 report recovery correlations, Stan convergence and Monte-Carlo pass rates.
   - The cited release synthesizes the S1 scatter to preset correlations and hard-codes the S2 percentages, and its own figure manifest calls both pending.
   - The one executed recovery in the series' code (apgi-implementation K7c, a reduced four-parameter model) does not recover θ_base or β from behavior alone.
   - KC-UNEXEC-SIM now finds every such statement in the drafts. The Figures draft withdraws the S1/S2 numerical panels; the Paper 1 text is the author's decision.
2. **"Regenerate every simulation figure at OP-V12" has a smaller scope than planned.**
   - No deposited figure simulates the APGI core.
   - P2F3 and P2F4 are deterministic reduced models, so SSOT §10.1 and OP-V12 do not apply; P2F4's numbers reproduce from the cited code.
   - S1 and S2 have no analysis to rerun.
3. **The two new drafts state the v1.2 core.**
   - Theoretical-Positioning replaces per-step Bernoulli(Bₜ) with the dt-invariant hazard and names OP-V12 with r_max as a design value.
   - Both drafts use the EQ-DRIVE-1 drive and the κ_syn band.
   - Table A1 agrees with registry 0.7.0.
4. **The SSOT PDF must be rendered from the pinned draft at the release.** The copy beside the v1.1 deposit is three drafts old.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- F61: decided in round 95 (withdraw). F62 (author): the v1.2 code citation.
- Amendment 2 is accepted but not filed; A2-E42 … A2-E51 stay open to revision until the filing. The Amendment-2 wording waits in 7 drafts.
- The event-rate study fixes Π, Γ and w at initial values and θ_eff at θ₀; r_max is a design value, and its fit is an estimation task.
- The task-25 re-source candidates are symbol matches; each must be read in the published file.
- The cross-check compares numbers only. No analysis code is compared against the record (TC-25).
- The figure artwork is v1.1's; only P2F4's numbers were recomputed this round.
- Unchanged:
  - Trajectory theorems assume `PipeAdmissible`.
  - Lyapunov is proved only at loop gain 0 (CL-26).
  - H10 is a hypothesis (CL-36).
  - The Tier-3 → Tier-2 bridge is unresolved, and κ has no value.
  - No theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** Local main equalled origin/main 608a3b4; working tree clean; CI green; full routine green.
- **Defects found:**
  1. F61 (pre-existing since v1.0).
  2. The stale ZENODO SSOT rendering, which the update plan said passed.
  3. The update plan's code-repository statement (F62).
  4. REQ-TC-01's stale limitation.
  5. In this round's own work: a sentence-joining error in the first TP edit, and uncited new-pattern hits in the first Figures notes. Both were fixed before the final run.
- **Clean clone:** fresh clone of fe0d649 (09:00–09:23 ET, .scratch/r94/clone94.log): `lake exe cache get` 9,116 Mathlib files; `generate_lean.py` leaves no diff; **`lake build --wfail` green (7248 jobs)**; consistency 7 / 0 / 0; traceability and approval list regenerate with no diff; pytest **662 passed, 70 skipped, 0 failed** (the skips need the untracked drafts or the corpus, as in CI).

Limits:
- The same agent made the decisions, did the work and ran the audit, on one PC.
- CI has not run on the round-94 commits.
- F61 rests on the cited release; fits held elsewhere would answer it.
- The second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 93 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 97 → 97 → 97
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 92 → 92 → 92
- Testing 98 → 98 → 98
- Reproducibility 96 → 97 → 97
- Documentation 98 → 98 → 98
- Publication readiness 90 → 88 → 89
- **Overall 96 → 96 → 96**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author:
  - Push apgi-lean (round 94).
  - Decide F61 and F62.
  - Review A2-E42 … A2-E51; file Amendment 2 on 2026-12-01 and give the DOI (B-14).
  - Replace or re-render the SSOT PDF.
  - Release steps (B-11; B-16 task 25).
- External: the second reader (B-07); four reviewers (B-17).
- Machine, next: after the filing, Amendment-2 wording in 7 drafts and the Advances, Protocols and Protocols-JSON drafts. F61 runs if the author chooses option (a).
- Data: the r_max fit (estimation task from B-13).
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
