# APGI verification: remaining tasks

State as of 2026-12-04, 00:20 ET (round 102c; earlier rounds below). SSOT v1.2 draft sha256 **6f95fc8e…** (round 102b: registry-derived tables regenerated for A2-E53 and 253 theorems; was 66e06860…), Mathematical Specification draft 302b91f9… (unchanged), registry spec 0.7.0, registry hash **eaa7b99c…** (round 102c: KC-BETA-SM-RANGE; 6f13d919… after 102b, d1e39284… before). Round 102b added erratum A2-E53, six Lean statements and the R8 load-factor choice; registry hash moved (Apgi/Spec.lean).

- Repositories, all `main` only: apgi-lean origin/main **9d857e5** (round 100 docs, pushed by the author; `git ls-remote` 2026-12-02); local adds the round-102 commit. apgi-implementation 1078826; apgi-validation origin da1999c, local checkout used by `verify_all.ps1` 604a3d9.
- Round 102c checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1` 23:35–00:12 ET): every step green (parallel Lean build fell back to sequential, then 7248 jobs); consistency 7 / 0 / 0; pytest **753 passed / 1 skipped / 0 failed**; validation 15 / 2.
- Rating against the SSOT: **overall 96** (unchanged); publication readiness 89 → **90** (filing text corrected, F64 answered, all release files drafted). Per-file and per-folder ratings: Claude outputs/APGI-v1.2-ratings-r102.md.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, from specification/blockers.json): **13 of 18**, unchanged. Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-14 (author: file Amendment 2 on 2026-12-04, moved from 2026-12-01 at osf.io/yk29g), B-16 (author: task 25 at the release, one command), B-17 (external: reviewers).
- v1.2 documents (docs/v1.2-release-corpus.md): **16 of 20** deposit files have a v1.2 working draft (round 101: Advances, Protocols). Protocols-JSON 1.2.0 is built in Claude outputs/protocols-json-v1.2 (not a draft file the corpus maps). References.bib, README and CHANGELOG have drafts in docs/apgi-v-1-2/release-files/ (round 102), completed at the release.
- Submission readiness (docs/v1.2-submission-readiness.md): **not ready to submit** (B-11, B-14, B-16 open). 6 content-ready; 9 drafts with work remaining (Amendment-2 wording and placeholders); 1 not drafted (Protocols-JSON.zip, built elsewhere); 3 release files drafted; OSF locked. Not deposited: the SSOT ships as a rendered PDF; APGI-Specifications stays internal (author, round 94).
- Corpus patterns: **17** (KC-UNEXEC-SIM new in round 94). Uncited hits in the v1.2 drafts: **0** (round 95: F61 applied to Paper 1; were 7).
- Conformance tests TC-01…TC-26: **24 pass, 1 partial (TC-21: 6 deposit files without a draft), 1 not implemented (TC-25, application layer)**.
- Lean: **253 theorems in 10 proof modules** (round 102b: +5 in Coverage.lean for A2-E53; 248 before) (round 100: +5 in Identifiability.lean for CL-46, +13 in Coverage.lean for CL-48), each with a `#guard_msgs` axiom pin to [propext, Classical.choice, Quot.sound]; no sorry, admit or axiom declaration (`--wfail`).
- **Lean-provable registry items: all done except CL-26, which is blocked by the SSOT** (it needs an equation the SSOT does not state; see round 100). CL-7 and CL-36 are empirical hypotheses and CL-8 is an assumption about the literature (κ has no canonical value); none of the three is a Lean target.
- Equations: 61 of 61 with a Lean-backed statement. Claims: **48 (44 proved, 1 assumed, 3 unresolved)**; CL-46 assumed → proved and CL-48 new, both approved by the author 2026-12-01. Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented). Parameters: 101 (**71 with an approved `membership`, 30 counted in CFG-CORE, 0 unassigned**). Known conflicts: 3 open entries, 7 detections. Records: 2,206, all approved. Errata: 53 (A2-E1 … A2-E53).
- Author findings open: F3, F7, F8, F10, F23. Closed in round 102b/c: **F64** (A2-E53), **F65** (acknowledged difference, KC-BETA-SM-RANGE), **F62** (code citation, release-manifest.json). Closed: λ_allo/τ_allo membership and the APGI-Specifications disposition (round 94); **F61 (round 95, decided by Claude at the author's instruction: withdraw)**.

## Round 102c (2026-12-03 23:31 – 2026-12-04 00:20 ET): F65 and F62 decided; release steps written

The author asked Claude to implement F65 as an acknowledged difference and to decide F62, and for detailed author steps for the v1.2 tag and DOI.
- **F65 closed (author decision 2026-12-03):** known-conflicts.json KC-BETA-SM-RANGE (status resolved). Basis: the registered β_SM interval [0.3, 0.7] (G0a-100, p. 6) lies inside the SSOT waking band [0.3, 0.8] and range [0.1, 1.2], so registered fits stay admissible; β_SM feeds no decision rule; a fit at 0.7 is reported as a boundary estimate. Test test_conflicts.py::test_f65_registered_beta_sm_range_is_inside_the_ssot_range. Carried into Protocols-JSON (beta_SM conflict_note, CHANGELOG) and the CHANGELOG.txt draft.
- **F62 closed (decided by Claude at the author's instruction, 2026-12-03):** v1.2 cites apgiframework/apgi-implementation tag v1.2.0 at the pinned commit 7ec6313 (reference implementation of the v1.2 core), apgiframework/apgi-lean tag v1.2.0 at the release commit (verification and registry), and keeps apgiframework/apgi-framework tag v1.1.0 for the figure and simulation scripts the documents cite (unchanged, so no new tag). Rule: a document cites the tag of the code that produced the statement; apgi-validation is not cited (application layer, TC-25). Recorded in make_release_manifest.py (`release.code_citations`, `code_citation_rule`); test_release_decisions.py. README.txt and CHANGELOG.txt drafts filled.
- **docs/RELEASE-v1.2-STEPS.md:** the eight release steps in order (OSF filing, A2 wording, Zenodo DOI reservation, final documents, OpenTimestamps, tags, Zenodo publish, verification), each marked You or Claude, with the exact commands.
- **Full routine:** `verify_all.ps1` 23:35–00:12 ET, every step exit 0 except the parallel `lake build` (std::bad_alloc, the known memory limit); the sequential fallback built every module with `--wfail` and the retry was green (7248 jobs). Consistency 7 / 0 / 0; extraction 2,140 / 0; pytest **753 passed / 1 skipped / 0 failed**; validation 15 / 2. SSOT draft unchanged (6f95fc8e…). Protocols-JSON rebuilt for the F65 text: 8/8 valid, jsonschema 8/8 on Windows, zip ba5d5cc6… in Zenodo-version1-2.

## Round 102b (2026-12-03, 21:48–22:40 ET): filing text final; A2.4 fully crossed; A2-E53 adopted; Appendix A.4 restored

The author pushed 30a05a3, asked for four stale files to be deleted, chose the recommended filing file (with A2-E53) and the A2.4 recommendation (fully crossed), and asked for solutions to the Paper 1 Appendix A gap and the pending Amendment-2 wording.

- **Deleted (author request):** docs/instructions.txt and docs/verification-instructions.txt (`git rm`; nothing referenced them); the stale gitignored docs/APGI-Single-Source-of-Truth.md; the five superseded SSOT PDFs in Claude outputs/.
- **Final filing file:** docs/apgi-v-1-2-docx/APGI-OSF-Amendment-2.docx, sha256 **914951d6…**, 17 pp. (generator .scratch/r102/make_a2_final.js from make_a2_e53.js; rows .scratch/r102/errata_rows_e53.json). Against the round-99 file (927f3be6…, kept as .scratch/r102/APGI-OSF-Amendment-2.round99.docx): A2-E52 provenance lines fixed; A2-E53 added (F64); **A2.4 load factor decided: fully crossed**; title-page line "finalized 3 December 2026"; and the **"Filing checklist (remove before filing)" section is removed** from the filing file (it was inside the round-99 file and would have been filed). The two r102 option files moved to .scratch/r102/.
- **A2.4 fully crossed, as filed:** load = the registered alternative, threat-conditioned versus unconditioned neutral cues (record M4b-14, p. 109); within each load level and session half of the targets at systole and half at diastole, R-peak-locked in the Protocol 1 personalized windows, randomized; phase a factor of the trial-level probit GLMM, Phase main effect and State × Phase on c reported with 95% intervals; Δc pools over load and phase, so trial count and sampling plan are unchanged. Carried into revisions.json R8, the Advances and Protocols drafts, make_v12.py, a2_wording.py (Paper 1 text) and Protocols-JSON (`load_factor_choice`).
- **A2-E53 registered** (hypotheses.json errata, note after G0a-87; decision 2026-12-03, adopted by the author) and **proved in Lean** (Apgi/Coverage.lean section A2-E53: `osfSomatic`, `precEff_one_eq_osfSomatic`, `precEff_eq_osfSomatic_product`, `precClamp_eq_self`, `a2e53_agree_inside_clamp`, `a2e53_product_inside_clamp`, each axiom-pinned; linked to EQ-PREC-SM-1). test_errata_a2e53.py (4 tests, float64 twins); test_admissibility.py dates A2-E53 on 2026-12-03. **F64 closed.**
- **Protocols-JSON 1.2.0 rebuilt** against the final filing file and SSOT 6f95fc8e… (the draft the routine re-pinned): 95 logged edits, 8 of 8 valid (validator now requires the A2-E53 note), jsonschema 8/8 on Windows; `somatic_modulation_relation` = A2-E53 with its Lean proof; CHANGELOG lists F64 answered, F65 open. Zip sha256 7bf5864b… in Zenodo-version1-2 (old copy .scratch/r102/pj-old/).
- **Paper 1 Appendix A.4 (F61 gap) filled with executed evidence:** a new paragraph states the archived full-pipeline recovery study at the v1.2 core (verification/reports/recovery-pipeline.json, design 1660f524…): 30 subjects per block, every-step events, exact likelihood on a grid, SBC p 0.25–0.98; passes γ_sig r = 0.99, precision scale 0.93, γ_NE 0.98, g_NE 0.91, k_V 0.90–0.92; fails τ_θ, k_C, k_C2, k_V2 and the c₂/δ_reset pair (A2.5 dispositions); framed as an upper bound for behavior (Apgi.fisher_dpi_fin). Every number is read from the report by .scratch/r102/paper1_a4.py (asserts each pass/fail against the gate). §4.7 and the A.4 opening sentence adjusted to match. Backup .scratch/r102/APGI-Paper1-Thresholds.pre-a4.md.
- **Post-filing pipeline scripted and dry-run:** .scratch/r102/after_filing.ps1 (-Doi, -Filed, -DryRun). Dry run with 10.17605/OSF.IO/TEST0 on a copy: every anchor matched (66 edits, 6 placeholders, 28 xlsx cells), Protocols-JSON valid after the DOI, zip written, 0 placeholders and 0 undecided load-factor sentences left. Project untouched.
- **Re-rendered:** Advances (39 pp.), Paper 1 (46 pp.), Protocols (74 pp.) .docx and PDF; Paper 1 PDF replaced in Zenodo-version1-2. CHANGELOG.txt draft updated (A.4, A2.4, A2-E53). SSOT re-rendered from 6f95fc8e… after the routine re-pinned it; Zenodo-version1-2\APGI-Single-Source-of-Truth-v1.2.pdf passes `--export`.
- **Full routine:** `verify_all.ps1` 22:08–22:31 ET, every step exit 0: `lake build --wfail` 7248 jobs (all modules rebuilt after the registry hash moved), consistency 7 / 0 / 0, extraction 2,140 / 0, release corpus 16 of 20 with 0 uncited hits, pytest **751 passed / 1 skipped / 0 failed**, validation 15 / 2.

## Round 102 (2026-12-03, 19:46–20:40 ET): day before the Amendment 2 filing

The author asked Claude to continue toward v1.2, fix and update everything it can (blockers included) against current evidence, and rate every file and folder. Filing of Amendment 2 is 2026-12-04. Start: origin/main = local main = 9d857e5, tree clean; apgi-implementation 1078826, apgi-validation local 604a3d9.

- **Amendment 2 filing text: one defect found and two filing options prepared** (docs/apgi-v-1-2-docx/, gitignored; generators .scratch/r102/).
  - Defect: the round-99 filing .docx (sha256 927f3be6…) says "hypotheses.json errata A2-E1 to A2-E51" in its Basis bullet and its A2.6 Provenance paragraph, while the registry, the table and every other line run to A2-E52. Fixed in `APGI-OSF-Amendment-2-r102-base.docx` (aa623fb7…; text diff against the round-99 file: those two lines only).
  - **F64 answered as a proposed note A2-E53** (`APGI-OSF-Amendment-2-r102-with-A2-E53.docx`, 319901ec…, 17 pp.; rows .scratch/r102/errata_rows_e53.json; registry entry drafted in .scratch/r102/A2-E53-proposal.json, **not** in hypotheses.json). Why it matters now: A2.2 names the route g_NE → Πⁱ_eff for the atomoxetine arm, but the registered somatic form (record G0a-87, p. 5) has no g_NE. The note maps it: the two forms agree when g_NE = 1 inside the clamp; otherwise the registered Πⁱ_baseline stands for the v1.2 product g_NE·Πⁱ_baseline, which is all the data identify (Lean: Apgi.precEff, Apgi.precClamp_mem_Icc, Apgi.gain_product_not_injective). No equation, threshold or decision rule changes. Timing: Protocols 0 and 3.
  - **F65 (β_SM range): no amendment proposed.** The registered "typically 0.3–0.7" (G0a-100, p. 6) constrains an exploratory parameter only (Protocol 3 exploratory analysis ii); SSOT v1.2 gives [0.1, 1.2] with a waking band [0.3, 0.8]. Proposed disposition: record it as an acknowledged difference; a fit that touches 0.7 reports the boundary. Author decision.
- **Five drafts had no title line** (round-101 finding): Competing-Theories, Figures, Glossary, Theoretical-Positioning, Thermodynamic-Grounding now open with the title of their v1.1 source (.docx Title paragraph, matched to the v1.1 deposit PDF page 1). Backups .scratch/r102/backup/. Re-rendered .docx and PDF (pandoc 3.1.3 + LibreOffice 24.2 with libreoffice-math, as round 95); the five PDFs in Zenodo-version1-2 replaced (old copies .scratch/r102/zenodo-pre/).
- **SSOT PDF re-rendered from draft 66e06860…** (59 pp.); Zenodo-version1-2\APGI-Single-Source-of-Truth-v1.2.pdf replaced and **passes `release_corpus.py --export`**.
- **submission_readiness.py:** flags fill-in placeholders (⟨A2-DOI⟩-style, upper-case and hyphenated, so math brackets such as ⟨f′(x)⟩ are not caught); reads drafts of the release files from docs/apgi-v-1-2/release-files/; once B-14 is closed it drops the generic "Amendment-2 wording" item and relies on the placeholder check. Three new tests.
- **Release-file drafts** (docs/apgi-v-1-2/release-files/, gitignored): README.txt (file map, precedence rule, 5 placeholders), CHANGELOG.txt (R1–R18, OP-V12, per-document changes, limitations; 11 placeholders) and APGI-References.bib (543 entries: v1.1's 532, the 5 round-78 entries, and 6 DOIs first cited in the v1.2 drafts, fields from Crossref, APA text verbatim from the drafts: Schönbrodt 2017, Orlando 2024, Cui 2007, Sauer 2005, Rouder 2009, eLife 111743 (2026)). The pesochin2026* self-citations still read v1.1.
- **Literature check (PubMed, 2026-12-03).** Still no study of the HEP under atomoxetine (A2.2's statement holds). Cardiac-phase effects on detection remain mixed: faster detection in diastole (Saltafossi 2023, doi:10.1016/j.biopsycho.2023.108642), smaller SSVEPs for systole-coupled stimuli (Ren 2024, doi:10.1016/j.neuroimage.2024.120808), and preregistered nulls (Li 2024, doi:10.1111/psyp.14506; Orlandi 2026, doi:10.1016/j.cognition.2026.106770). For the open A2.4 choice this favours **fully crossed** over removed: an effect that is real but variable is best balanced across load and state, not left to chance.
- **Ratings:** "Claude outputs/APGI-v1.2-ratings-r102.md" rates all 142 tracked files, the untracked deliverables and every folder (generator .scratch/r102/make_ratings.py).
- **Full routine:** `verify_all.ps1` 19:56–20:15 ET, apgi-implementation 1078826: every step exit 0. Release corpus **16 of 20** drafted, 0 uncited, 0 pin problems. Extraction 2,140 / 0. `lake build --wfail` green on the first, parallel attempt (7248 jobs). Consistency 7 / 0 / 0. pytest **747 passed / 1 skipped / 0 failed**; validation (604a3d9) 15 / 2. Submission readiness: not ready to submit (B-11, B-14, B-16); 6 content-ready, 9 drafts with work remaining (Amendment-2 wording; Advances and Protocols carry 4 and 2 ⟨…⟩ placeholders), 3 release files drafted, 1 not drafted (Protocols-JSON.zip: built outside docs/apgi-v-1-2, so the corpus does not map it), 1 locked.

Round-102 audit (same agent):
- Defects found: (1) the A2-E51/A2-E52 provenance lines in the filing .docx (pre-existing since round 99); (2) docs/APGI-Single-Source-of-Truth.md is a stale gitignored duplicate (c24ae5b7…, pre-round-94 wording), not deleted; (3) the release-critical generators (make_v12.py, a2_wording.py, make_a2.js, convert.py) live only in the gitignored .scratch/; (4) the TG and TP renders print \text{…} inside equations letter-spaced (LibreOffice, pre-existing since round 95); (5) the "Next step" below still asked for the round-100 push.
- Not done: no clean clone; F64/F65 not written into the registry (author first); no edit of the round-99 filing .docx itself.

## Round 101 (2026-12-02, to 01:40 ET; docs only, nothing committed)

Recorded here from the round-101 handoff (this file was not updated in that round).
- APGI-Advances and APGI-Protocols v1.2 drafted from the author's v1.1 .docx (Advances 44990363…, Protocols e5862882…; words checked against the v1.1 deposit PDFs) by `.scratch/r101/make_v12.py` (after `v12_prep.py`): Advances 24 edits, Protocols 88 edits + 6 references, all exact counted replacements carrying Amendment 2 (A2.1–A2.6, wording from the filing .docx and Protocols-JSON 1.2.0). Drafts docs/apgi-v-1-2/APGI-Advances.md, APGI-Protocols.md (+ APGI-Protocols-media/); renders docs/apgi-v-1-2-docx/ and Claude outputs/v1.2-render/ (39 and 74 pp.). Change list: Claude outputs/APGI-Advances-Protocols-v1.2-changes.md. Corpus 16 of 20 drafted, 0 uncited, 0 pin problems.
- Amendment 2 wording for the 7 other drafts: `.scratch/r101/a2_wording.py` (66 replacements + 28 xlsx cells), `--check` passes; `--apply --doi <DOI> --filed 2026-12-04` also fills ⟨A2-DOI⟩/⟨A2-FILED⟩ in Advances and Protocols.
- Found: five drafts had no title line (fixed in round 102); submission_readiness.py did not flag ⟨…⟩ placeholders (fixed in round 102). Open author choice: A2.4 cardiac-phase load factor "removed or fully crossed" (the filing text and both drafts state both).

## Round 100 (2026-12-01, 21:45–23:45 ET): the remaining Lean work

The author reported all repositories pushed and asked for all Lean work to be finished and verified. Audit at the start: origin/main = local main = 3a3d3ba, CI green on it; of the five non-proved claims, two had a possible Lean target (CL-26 and CL-46); CL-7 and CL-36 are empirical and CL-8 is a literature assumption.

- **CL-46 proved (was assumed).** Apgi/Identifiability.lean, section CL-46: `fisherFin`, `pushK` and `fisherFin_nonneg`, `pushK_hasDerivAt`, `fisher_dpi_fin` (data-processing inequality for Fisher information through a Markov kernel that does not depend on the parameter, finite outcome sets, every input probability > 0; proof: Sedrakyan's inequality per output, then Σ_y K(y|x) = 1), `fisher_dpi_quad` (every direction of parameter space, i.e. the Loewner order of the information matrices) and `fisher_dpi_unidentified`. This is the case the recovery study uses: B(t) over a finite horizon and the binary report of EQ-OBS-2, with r_max, g and λ_lapse fixed. The general measure-theoretic statement is not formalized (CL-46 note). recovery_pipeline.py's docstring now cites the theorems; the recovery report was regenerated with unchanged numbers.
- **CL-48 new: the SSOT precision ODE is an open-loop contraction.** Apgi/Coverage.lean, section CL-48 (13 theorems; defs `precUp`, `cPrev`, `precField`, `precStepClamp`). No SSOT equation makes ε_ℓ or z_{ℓ−1} depend on Π (SSOT §12.5; EQ-STD-1), so the drive is an input. With per-level τ_Π,ℓ and C_down,ℓ and the top level either coupled to an exogenous input or uncoupled (the SSOT does not say which): `precField_contract` (one-sided Lipschitz bound whenever λ ≤ 1/τ_Π,ℓ + (C_down,ℓ − C_down,ℓ−1)/2 at every level), `precField_contract_traj` (W(t) ≤ W(0)·e^{−2λt}, Gronwall through `antitoneOn_of_hasDerivWithinAt_nonpos`), `precPi_equilibrium_decay`; `precLevel_uniform` (one τ_Π, one C_down, exogenous top: λ = 1/τ_Π for every C_down ≥ 0), `precLevel_bounded`; `precPi_meets_conjectured_rate` (the precision half of the §12.5 rate at every loop gain G ≥ 0) and `_topFree` (uncoupled top, C_down·τ_Π ≤ 1/2); `clampPi_lipschitz`, `precStepClamp_contract` (forward Euler then the clamp: a per-level max-norm contraction by 1 − dt/τ_Π,ℓ when dt·(1/τ_Π,ℓ + C_down,ℓ) ≤ 1) and `precStep_condition_of_ssot` (dt ≤ τ_Π/10 and C_down·τ_Π ≤ 1/2 give ≤ 3/20). `precField_eq_precOdeRate` ties the field to the existing `precOdeRate`.
- **Computation, not proof:** at the registered per-level values (τ_Π,ℓ = max(1 s, τ_ℓ/10) at k = 133, C_down,ℓ = 0.1/τ_Π,ℓ) the Lean level condition fails at L2, but the symmetric part of the linear precision system is negative definite, largest eigenvalue −0.64 (exogenous top) or −0.54 (uncoupled top) × min_ℓ 1/τ_Π,ℓ, so the precision part still meets the §12.5 rate at gain 0.02 (`test_registered_levels_symmetric_part`, float64).
- **CL-26 stays unresolved, with the blocker stated exactly** (CL-26 note, REQ-LYAPUNOV limitation): the θ half couples θ_ℓ to Π_{ℓ+1} only through the EQ-MS-4 relaxation target, which varies with cos φ̄_{ℓ+1}(t) (not autonomous) and enters through κ_down, not the EQ-LOOP-1 gain; and no SSOT equation closes the loop through ε_{ℓ−1} or z_{ℓ−1}. A proof of the conjecture as stated needs an equation the SSOT does not contain. Not invented here.
- **Registry:** equations.json links (EQ-OBS-2: the Fisher defs and theorems; EQ-PREC-ODE-1, EQ-LOOP-1, EQ-STEP-1: the CL-48 theorems); epistemic-claims.json CL-46 (text, status, evidence, note) and CL-48; CL-26 note; requirements.json REQ-LYAPUNOV (claims, Lean, tests, limitation). New test file test_round100_lean.py (9 tests: theorems exist, are axiom-pinned and linked; claim texts; exact-fraction and float64 twins of every theorem family, including the EQ-OBS-2 kernel on all 2⁶ event sequences).
- **Approvals:** CL-46 and CL-48 approved by the author 2026-12-01 (approve_records.py). CL-48 was approved twice: the first text assumed one τ_Π and one C_down at every level; Claude's audit found SSOT §12.5 sets τ_Π per level, the theorems were generalized and the narrower text re-approved.
- **Process:** each section compiled first as a scratch file (.scratch/r100/Scratch.lean, Scratch2.lean; axioms printed), then in the library. Scratch defects fixed before the library: two `simp` normal forms, an implicit `f'` for the antitone lemma, unused hypotheses that `--wfail` would reject, one line over 100 characters.

Round-100 audit (same agent, same PC):
- Defects found: (1) the first CL-48 text and theorems (uniform τ_Π) overstated their reach; generalized before commit. (2) The "Next step" section below still asked for the round-94 push; replaced. (3) docs/VERIFICATION-REPORT.md still described round 94; rewritten. (4) The handoff said apgi-validation was unchanged at 604a3d9; origin is at da1999c. (5) APGI-Protocols-JSON.zip (round 99) records SSOT draft aa39e9ac…; the draft is now 66e06860…, so rebuild it after the filing with the DOI step, as already planned.
- Not done: no clean-clone run this round; CI has not run on the round-100 commits until they are pushed.

## Round 99 (2026-12-01, 16:08–17:40 ET): A2-E52 proved in Lean; filing moved to 2026-12-04

The author reported all repositories pushed, moved the Amendment 2 filing to 2026-12-04, installed jsonschema on Windows, and asked for verification, for A2-E52's claim to be resolved, and for all Lean tasks to be finished before the v1.2 tag and DOI.

- **Protocols-JSON 1.2.0 verified on Windows** (Python 3.12.9, jsonschema 4.25.1): the unzipped copy and the deposited zip both validate (8 of 8). Rebuilt after this round's changes (filing date, A2-E52 proof note, SSOT draft aa39e9ac…): Zenodo-version1-2\APGI-Protocols-JSON.zip sha256 a92b43ae…; docs/v1.2-protocols-json-release.md has a round-99 section.
- **A2-E52 in Lean** (Apgi/Coverage.lean, section A2-E52): `osfThetaRate` (the registered §1.5 rate) and 12 theorems. (a) Cost: `allostatic_two_step_event`, `reset_cost_two_step`, `reset_cost_two_step_eq`, `osf_cost_matches_v12_iff` (c_θ = e^{−dt/τ}·δ_reset + η_θ·c₂ exactly). (b) Value and rate: `osfThetaRate_eq_allo`, `osfPath_hasDerivAt`. (c) NE: `osfThetaRate_eq_zero_iff`, `alloPath_tendsto`, `osf_ne_stationary_shift`, `osf_ne_stationary_agree_iff`, `osf_ne_transient_gap`, `osf_ne_transient_ne`. Compiled first as a scratch file (.scratch/r99), then in the library; the first `--wfail` build failed only on ten docstring lines over 100 characters, reflowed.
- **Registry:** hypotheses.json errata A2-E52 (kind note, register OSF-G0a, after G0a-81, the locked p. 5 equation; text from the filing .docx); epistemic-claims.json CL-47 (proved, record Proposed, approved by the author 2026-12-01); equations.json EQ-ALLO-C1 and EQ-NE-1 link the theorems and the twins in the new test_errata_a2e52.py; blockers.json B-14 planned 2026-12-04.
- **Amendment 2 .docx regenerated** (.scratch/r97/make_a2.js, three date sentences → 4 December; backup .scratch/r99/APGI-OSF-Amendment-2.pre-r99.docx); sha256 927f3be6….
- **Full routine** (verify_all.ps1, 16:38–17:16 ET): every step exit 0 except the parallel `lake build` (std::bad_alloc in Identifiability; the sequential fallback and the retry are green with `--wfail`, 230/230 theorems audited). Consistency 7 / 0 / 0. pytest **736 passed, 1 skipped, 1 failed**: `test_requirements.py::test_every_record_is_approved` on CL-47, which needs the author's approval (approval_date, approved_by). Validation 15 / 2.
- **Not done here:** the SSOT PDF in Zenodo-version1-2 renders draft c9a18ead…; the draft is now aa39e9ac… (B-14 date, CL-47), so render it again at the release (it must pass `--export`). Local commit only: this PC's shell cannot push (SSH key not available to it).

## Round 95 (2026-11-30, 13:22–14:00 ET): F61 decided; .docx and PDF renderings of the v1.2 drafts

The author asked Claude to decide F61, to leave apgi-validation alone for now, and to make .docx versions of every file in docs/apgi-v-1-2 from the .md content, then PDFs delivered to C:\Claude\Projects\Zenodo-version1-2.

- **F61 decided: withdraw (option b).** Rule: SSOT §17 ("implementations MUST demonstrate practical recovery … and publish the code and results"; the HIGH-tier target r > 0.85 is "not yet established for the registered parameters"), and the B-13 rule that a release made before any data can state only what exists. Running a new five-parameter study would need design choices no source fixes (observation channels, the "neural SNR = 4" definition, estimator), so it is not the default. Applied to the Paper 1 v1.2 draft by .scratch/r95/f61_paper1.py (exact replacements; backup .scratch/r95/APGI-Paper1-Thresholds.pre-F61.md): §4.7 identifiability classes and the §4.7 posterior-correlation projection; Table 3 cardiac-phase row (simulated 12–20% / 8–34% magnitudes; the decision bands ≥ 12% / < 5% / 5–12% stay); Table S1 (θ₀ and β_SM recovery cells; the τ_EMA "swept in §A.5" notes); Appendix A.4 rewritten (Table S2, Supplementary Figure S1 and their numbers withdrawn; SSOT §17 requirement, OSF r > 0.85 target, failed-recovery dispositions and the §17.1 structural degeneracies stated instead); A.5 rewritten (Monte-Carlo and one-at-a-time numbers and Supplementary Figure S2 withdrawn; the "architectural logic" claim marked unsupported in this version); B.3 (the Table S2 recovery levels and the simulated condition number removed; the structural block-diagonal statement kept); the two embedded S1/S2 images removed. KC-UNEXEC-SIM: 0 hits in Paper 1; release corpus 0 uncited hits; 58 tests (release corpus, readiness, conflicts) pass. The Figures draft already withdrew the same panels (round 94). Paper 1 remains "draft, work remaining" for the Amendment-2 wording only.
- **.docx (15 files, docs/apgi-v-1-2-docx/, gitignored like the drafts).** pandoc 3.1.3 with a reader that changes no text (no smart quotes, no implicit figure captions, no raw-TeX dropping, no citation parsing), a Lua filter that turns the drafts' `<sub>`, `<sup>` and underline spans into Word formatting and keeps any other literal `<…>` text, \(…\) math to Word equations (texmath: two spacing macros inside \text{} normalized in the Thermodynamic Grounding), content-sized table column widths, and a reference document (Letter, 1-inch margins, 11 pt body, ruled tables). Tooling: .scratch/r95/conv/ (convert.py, rawhtml.lua, ref94.docx, check2.py). **Defect found and fixed:** Competing-Theories Table 1 had four unescaped `|` inside cells (`·|zᵉ|_ex`), which split cells and dropped their tails; inside table rows a `|` now separates cells only with a space or the line edge on both sides; every pipe table then has a constant column count (153 tables). **Content check** (check2-result.txt): every text block of every .md is found in its .docx; table counts (md = docx, all 15) and image counts (md = docx) agree; the 5 remaining flags are verification artifacts (a base64 image definition; TeX command names vs rendered symbols), inspected. The SSOT .docx carries one added line, its provenance stamp "Rendered from the pinned Markdown · SSOT draft sha256 c9a18ead…" (F30), which the export check requires.
- **PDFs.** Word 16 automation stalled on the first file (no output for 6 minutes, probably a hidden dialog); Claude stopped that automation instance (PID 3260, started by the script) and rendered with LibreOffice 24.2 in the cloud workspace (libreoffice-math installed so Word equations render; fonts Caladea/Carlito, metric-compatible with Cambria/Calibri, embedded). Visual checks: title pages, equations (Theoretical-Positioning hazard, Thermodynamic Grounding), figures, wide OSF and SSOT tables. **Delivered to C:\Claude\Projects\Zenodo-version1-2:** 12 PDFs under their deposit names, APGI-Single-Source-of-Truth-v1.2.pdf (**passes `release_corpus.py --export`**), APGI-OSF-Preregistration.pdf **copied unchanged from the v1.1 deposit** (the locked record; byte-identical; Amendment 2 is filed beside it, never a re-rendered record), and APGI-Supplementary-Materials.xlsx (the v1.2 working draft). APGI-Specifications is not delivered (internal, author decision round 94); its .docx exists.
- **What these PDFs are not yet:** final v1.2 deposit files. Each still carries its draft version line (1.1 or "1.2 (working draft, unreleased)"), the v1.1 version DOI and companion citations, and, in 7 files, the registered v1.1 wording that Amendment 2 replaces after the filing (B-14). Advances, Protocols, Protocols-JSON.zip, References.bib, README.txt and CHANGELOG.txt are not in the folder (no draft yet, or written at the release). After the final edits: rerun the conversion (.scratch/r95/conv/convert.py), render, and run `release_corpus.py --zenodo C:\Claude\Projects\Zenodo-version1-2 --write` and `release_repin.py --release` on the folder.

## Round 94 (2026-11-30)

The author reported every repository pushed and asked for the full v1.1 → v1.2 programme. The ZENODO folder was read for the first time since round 92. Round 93 could not read it.

- **Push confirmed.** origin/main = 608a3b4 = local main at the start; CI green on it.
- **Author decisions applied** (asked this round). λ_allo and τ_allo get membership *Descriptive: Glossary and Notation only (no v1.2 equation)*, so no parameter is left unassigned. APGI-Specifications is an internal working document, not deposited; `submission_readiness.py` records each non-deposit draft's disposition (new test). REQ-TC-01's stale limitation ("four parameters open") is corrected.
- **F61 (CRITICAL, author decision): Paper 1 recovery and sensitivity results have no executed analysis behind them.**
  - Where the results are stated:
    - Paper 1 v1.1 and its v1.2 draft: §4 identifiability classes, Table S1, Appendix A.4 (Table S2), A.5.
    - APGI-Figures v1.1: Supplementary Figures S1 and S2.
  - What they claim: Bayesian MCMC (Stan) fits, 1,000 runs, all with R̂ < 1.01; a 10,000-run Monte-Carlo sweep (bistability 94.2%, HEP–P3b 91.8%, post-block elevation 96.4%, cardiac phase 87.6%); recovery r > 0.80 / ≈ 0.70–0.75 / ≈ 0.55–0.65.
  - What the cited release holds (apgiframework/apgi-framework, tag v1.1.0, cloned this round):
    - `figures/v1_0/paper1/generate_figS1.py` draws true values and adds Gaussian noise scaled to a preset correlation ("keeps the rendered scatter/correlation consistent with the stated identifiability class").
    - `generate_figS2.py` states the four percentages as constants.
    - `src/apgi/parameter_recovery.py` fits by maximum likelihood, not Stan.
    - No fit output or sweep output is archived.
    - The release's own `figures/v1_1/README.md` and `MANIFEST.json` mark P1S1 and P1S2 "analysis-design replacement … quantitative panels pending … No new recovery statistics are invented".
    - The deposited APGI-Figures.pdf nevertheless prints the v1.0 synthesized S1 and S2 panels and their numbers.
  - Executed evidence that does exist, a different model and design, not a substitute: apgi-implementation `gates/k7c-results.json` (reduced model α, Π, θ_base, β; 60 synthetic subjects; MCMC).
    - Behavior only: θ_base r = −0.03 and β r = −0.03, so neither is recovered.
    - Behavior + ignition + amplitude: r = 0.89–0.95, but pairwise posterior |r| reaches 0.93 and max R̂ reaches 1.20.
  - Machine response:
    - New corpus pattern **KC-UNEXEC-SIM** (P0). It finds the 7 statements in the Paper 1 draft (uncited, so TC-21 shows them).
    - In the Figures draft the S1 and S2 numerical panels are withdrawn, with the reason cited. The Paper 1 text is left for the author.
  - Options for the author: (a) run a recovery and a sweep at the v1.2 core (EQ-DRIVE-1, EQ-HAZARD-1, OP-V12) and archive per-run outputs, then restate the numbers; or (b) withdraw the numbers from Paper 1 and the Figures in v1.2.
- **F62 (author, release): code citation.** Every v1.1 document cites "APGI code release v1.1.0 (github.com/apgiframework/apgi-framework, tag v1.1.0)". That repository exists (tags v1.0.0, v1.1.0) and holds the figure scripts. The update plan's statement that "the code repository is apgi-implementation" is corrected. Which repository and tag v1.2 cites is the author's choice. apgi-implementation has no tags.
- **v1.2 drafts made (14 of 20).** Both come from the author's APGI-November-2026 .docx with pandoc, were checked against the v1.1 deposit PDF, and were built by exact counted replacements (.scratch/r94/make_fig.py, make_tp.py). Change lists are in `Claude outputs/`.
  - **APGI-Figures:**
    - Version line.
    - Drive written as EQ-DRIVE-1 (v1.1 Jₜ named as superseded).
    - κ bands applied to κ_syn (R12).
    - S1/S2 panels withdrawn (F61).
    - Paper 2 Fig. 3 labelled a deterministic reduced model (SSOT §10.1 and OP-V12 do not apply).
    - Paper 2 Fig. 4 critical ISIs **recomputed from the cited release** (mask_model.py with f_p2f4.py's gain): 8.75 / 26.0 / 89.75 / 131.0 / 167.0 ms, matching the stated 9 / 26 / 90 / 131 / 167.
    - No figure in the deposit simulates the APGI core, so "regenerate at OP-V12" has nothing to rerun except S1/S2, which have no analysis to rerun.
    - 27 of 29 images kept (docs/apgi-v-1-2/APGI-Figures-media/).
  - **APGI-Theoretical-Positioning:**
    - Version line.
    - S_inst (EQ-DRIVE-1).
    - The dt-invariant hazard (EQ-HAZARD-1) in place of per-step Bernoulli(Bₜ), with the trial-window alternative and OP-V12 (r_max a design value).
    - EQ-ALLO-1 exact decay and floor.
    - Table A1 checked against registry 0.7.0 (β_SM, Π clamp, ρ_res, Landauer, θ₀, k agree; the κ row now names κ_syn).
  - Both keep the registered v1.1 wording for Pred 0.B / 4.A until Amendment 2 is filed. Corpus scan: 0 uncited hits in either.
- **SSOT PDF.** The `ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf` the author pointed to **fails** `release_corpus.py --export`: it was rendered from draft bb7dbab2 (registry 0.6.0) and lacks EQ-RESET-2 and EQ-MS-5. A rendering of the current draft is `Claude outputs\APGI-Single-Source-of-Truth-v1.2-draft-c9a18ead.pdf` (pandoc in the VM, Edge headless on Windows) and passes `--export`. The ZENODO file was not overwritten.
- **Appendix-A r_max labels (round-93 LOW item, done).** SSOT and Specifications: "r_max = 10 s⁻¹, the OP-V12 design value" and "r_max = 20 s⁻¹ (a simulation setting, not a design value)".
- **Docs corrected.** The update plan (§1 draft list and SSOT-PDF claim, §3 Specifications, §4/§6 Figures and Theoretical-Positioning, the apgi-framework citation) and extension-membership-proposal.md.
- **Not reproduced (round-93 VM failure).** test_references_check already skips without the corpus. Windows and Linux CI pass. The VM's disk is full this round, so there was no VM rerun.

## Independent end-to-end audit (round 94)

- **Baseline.** Local main equalled origin/main 608a3b4; working tree clean; CI green; full routine green (numbers above).
- **Defects found this round:**
  1. F61, above. Pre-existing since v1.0, and missed by rounds 80–93 because no check compared a stated simulation result with the cited code.
  2. The stale SSOT rendering in ZENODO. The update plan still said it passed.
  3. The update plan's wrong statement about the code repository (F62).
  4. REQ-TC-01's stale limitation.
  5. In this round's own work: the first TP edit produced an ungrammatical sentence (fixed before install); the first Figures notes would have been uncited hits of the new pattern (citations added; the scan shows 0).
- **Clean clone:** fresh clone of fe0d649 (09:00–09:23 ET, .scratch/r94/clone94.log): `lake exe cache get` 9,116 Mathlib files; `generate_lean.py` leaves no diff; **`lake build --wfail` green (7248 jobs)**; consistency 7 / 0 / 0; traceability and approval list regenerate with no diff; pytest **662 passed, 70 skipped, 0 failed** (the skips need the untracked drafts or the corpus, as in CI).
- **Limits.**
  - The same agent decided, worked and audited, on one PC.
  - The round-94 commits are not on GitHub, so CI has not run on them.
  - F61 rests on reading the cited release. The author may hold fits outside it; if so, archiving them answers F61.
  - The figure images are the v1.1 artwork. Only P2F4's numbers were recomputed; P2F3, P3F2 and the schematics were not.
  - VERIFICATION-REPORT.md and this file are hand-written from the logs.

## Previous rounds

Round 93 (07:35 ET): submission_readiness.py; λ_allo recommendation; ZENODO not accessible. Round 92: F57–F60 as A2-E42 … A2-E51, B-13 closed, B-16 task 23 done and task 25 mechanized, ms_event_rate cp1252 fix. Round 91 (2026-11-29): F56 decided and proved (reduced cusp); γ_M^θ/γ_A^θ memberships; round-88 answers confirmed; multi-scale stimulus-free event rate at OP-V12; OSF Tables 5–11 and 19 cross-checked against 12 and 17 (F57–F60 found); references 77 of 77. Round 90: Amendment 2 cards accepted, F55, F31, all records approved. Round 89: F53, F54. Round 88: F37–F39, F50, F36. Round 87: F46–F52. Rounds 81–86: the OSF record registered. Details in git history (608a3b4, 9aa9701, 7783dcf, fb6f682, c882f86, 4d6e711, dde6cf3, 128fa85, ae7cba0, 873a6c5, 3a7d4eb, f16be93).

## Round 93 (2026-11-30, 07:35 ET; docs and one report generator, no registry or Lean change)

The author asked Claude to verify that the papers are ready for v1.2 submission, to suggest a handling for λ_allo/τ_allo, and to finish this list. Registry, SSOT, drafts and Lean are unchanged, so the registry hash (841c0c00…) and the round-92 verify_all results above still hold.

- **Push status corrected.** The author reported all repositories pushed; `git ls-remote` (2026-11-30 12:38 UTC) shows apgi-lean origin HEAD **4d6e711**. The round-92 commits c882f86, fb6f682, 0934fd0 and 7783dcf, and this round's commit, are **not on GitHub**; CI has not run on them.
- **Defects fixed.** (1) This file was committed in 7783dcf with four unfilled template markers (SSOT hash, registry hash, final checks, test count); they now carry the round-92 values, each checked against the tree (sha256 of the SSOT draft, `specHash` in Apgi/Spec.lean, .verify.log of the 01:35 run). (2) docs/v1.2-update-plan.md §3 and §4 still called F53 and F54 open; both were decided in round 89 (f15a1fb; EQ-MS-5, EQ-RESET-2, KC-U-INPUT) and the drafts carry them. Corrected.
- **New: v1.2 submission readiness per deposit file** (verification/python/submission_readiness.py; verification/reports/submission-readiness.json, docs/v1.2-submission-readiness.md; added to verify_all.ps1 after the release-corpus step; test_submission_readiness.py, 11 tests). For each of the 20 deposit files: draft present, version line now and the rule that governs it, drafting marks (TODO/TBD/FIXME, ??, Word reference errors, template markers; base64 images ignored), uncited corpus hits, Amendment-2 dependency (update plan §2.3), and the open release gates. Result: **not ready to submit** (B-11, B-14, B-16 open). Content-ready (only release steps remain): **6** (Competing-Theories, Glossary, Mathematical-Specifications, Paper 2, Paper 3, Thermodynamic-Grounding). Draft with Amendment-2 wording to add: **5** (Dynamical-Formulation, Notation-Appendix, Paper 1, Paper 4, Supplementary-Materials). Not drafted: **5** (Advances, Figures, Protocols, Protocols-JSON, Theoretical-Positioning). Generated at release: **3** (References.bib, README, CHANGELOG). Locked: **1** (OSF; stays v1.1, Amendment 2 beside it). No draft has a drafting mark.
- **Version lines (expected, not a defect).** Eight drafts still read "Version 1.1 · October 22, 2026" (Dynamical-Formulation, Math Spec, Notation, Papers 1–4, and OSF by design); Competing-Theories, Glossary and Thermodynamic-Grounding read "1.2 (working draft, unreleased)"; Specifications has none. The update plan sets "Version 1.2 · <release date>" at §5 step 5, and the pinned drafts must then be re-pinned (task 25).
- **Not checked this round:** the .docx sources in C:\Claude\Projects\APGI-November-2026 and the v1.1 deposit in ZENODO (folder access for this session was refused). Figures and Theoretical-Positioning drafts need the v1.1 PDFs, so they stay open.
- **Python suite** on the Cowork Linux VM (Python 3.10.12, requirements.txt pins): 649 passed, 2 skipped, 1 environment-only failure (test_references_check reads the Windows path C:\Claude\Projects\Neuro-Brain; it passes on Windows). No `lake build` here (no Lean toolchain on the VM); no Lean file changed.
- **Recommendation for the author: λ_allo / τ_allo membership** (see the Author list).

## Round 92 (2026-11-30)

The author pushed round 91 (origin/main 4d6e711; CI green) and asked Claude to decide F57–F60, B-13 and B-16 to fit the series and to finish this list. Each decision follows a rule the series already uses; where the record states a criterion more fully in one place, the other places are aligned to it.

- **F57–F60 decided as Amendment 2 errata A2-E42 … A2-E51** (specification/hypotheses.json; added to the Amendment 2 working draft §A2.6 table, with the basis and timing paragraphs updated to A2-E51). Each erratum is bound to the exact locked words it corrects (`check_consistency.py` erratum check: 0 problems), and the v1.2 OSF draft carries the corrected cells (Tables 9, 10, 12, 19). No locked record was edited.
  - **F57 (Pred 4.A) → A2-E42.** Table 12 H6's falsifier becomes the A2.4 falsifier the author accepted on 2026-11-29: (a) Scenario E on Δc, (b) a liberal shift, (c) absorption by arousal covariates (reduction Δηₚ² ≥ 0.02, Table 17's quantity). "Δηₚ² < 0.02" goes; one Δηₚ² remains for the code. No new number.
  - **F58 (Pred 5.C) → A2-E43.** Table 9's "η² ≥ 0.10" becomes "η² > 0.10": Table 19 (5.C) and every statement of the sibling code 5.D (Tables 9, 19; §7 p. 118) are strict, so Protocol 5 states one floor. The only decision change in this round: η² = 0.10 exactly is now indeterminate. The falsifier η² < 0.04 is unchanged.
  - **F59 (Pred 7.G) → A2-E44, A2-E45.** Table 12 H14 states each code's criterion under its code: 7.A as registered; 7.G as Tables 11, 15 and 19 state it (LRT p < 0.048; ΔR² = 0.05 the reported smallest effect of interest; falsifier: 90% CI of ΔR² wholly below 0.05 and BF₀₁ ≥ 6). No number changes.
  - **F60 (Pred 6.A, 6.B) → A2-E46 … A2-E51.** Protocol 6 §8 (pp. 122, 124) is the fullest statement: 6.A = ΔBIC > 10 with a parametric-bootstrap LRT p < 0.05 and a dip test p < 0.05 (B6c-3); regional specificity belongs to 6.B ("dwell-time constraint AND bimodality specificity", B6c-6 … B6c-9, B6a-4), as Table 19 already has it. Tables 10 and 19 are aligned to §8. Reading the cells for this decision also showed that Tables 10 and 19 let a nonsignificant occipital dip test (Hartigan p > 0.20) confirm, which §8 (B6c-9) and Table 10's own falsifier call indeterminate; A2-E46 and A2-E51 remove that. No number changes.
  - osf_crosscheck.py: the three stale dispositions removed; the two Pred 7.A/7.G flags of H14 (one row, two codes) reviewed as consistent; the report lists how each finding closed (`resolved_findings`). New test `test_round91_findings_reappear_without_the_round92_errata` shows the errata, not a parser change, closed them. New test file test_errata_r92.py (9 tests: binding and ownership, one assertion block per finding, the v1.2 draft's four tables carry the corrected cells).
- **B-13 closed** (blockers.json; gate commit dde6cf3, the round-91 commit whose ms-event-rate report gives the stimulus-free rates). The v1.2 release is a specification released before any protocol collects data, so a fitted r_max cannot be a release condition. Closure evidence is now the declared operating point with its floor (0.0095) and both stimulus-free rates (single level 0.130 s⁻¹, multi-scale 0.092 s⁻¹). r_max = 10 s⁻¹ stays a **design value**: OP-V12 `fit_status` is unchanged ("declared; r_max fit pending data"), and every prediction reported at OP-V12 must say so. The fit is kept below as an estimation task. R1 (revisions.json) records the closure.
- **B-16 task 23 decided and done.** The v1.2 deposit keeps the v1.1 deposit names (APGI-<Document>.pdf, no version in the name; the version is in each file's version line and the Zenodo record). In source-manifest.json, every pin that is byte-identical to a v1.1 deposit file now names that file (SRC-NOTATION, -MATHSPEC, -DYN, -OSF, -PRED-REG, -PAPER1); the older corpus names are kept as `corpus_file`. No hash changed, and extraction finds files by hash.
- **B-16 task 25 decided and mechanized.** New verification/python/release_repin.py (report verification/reports/release-repin-plan.json, docs/release-repin-plan.md; run by verify_all.ps1): 9 pins, each with its v1.2 deposit file; 44 parameter rows sourced only to the SSOT draft, of which 34 have their symbol written in the v1.2 Notation Appendix or Mathematical Specification draft (re-source candidates, to be read in the published file) and 10 that neither states keep the SSOT, which becomes a published source when its PDF is deposited (B-11). At the release, `release_repin.py --release <folder>` lists every pin whose sha256 changes; it writes nothing. test_release_repin.py (6 tests).
- **Defect fixed:** ms_event_rate.py crashed after writing its report when the console was cp1252 (non-interactive PowerShell), so verify_all.ps1 showed exit 1 for that step; it now sets UTF-8 output. Report rerun (event counts unchanged; only the source hash moved).
- Tests updated for the new errata: test_errata_r88.py (its range ends at A2-E41), test_admissibility.py (decision date per erratum), test_blockers.py (13 closed), test_osf_crosscheck.py (no open findings).

Round-92 audit:

- Baseline.** origin/main 4d6e711 equalled local main at the start; working tree clean; CI green on 4d6e711.
- Final tree, full routine:** numbers at the top of this file, from the second full verify_all.ps1 run.
- Defects found this round:** (1) the cp1252 crash in ms_event_rate.py above (pre-existing; round 91 ran in a UTF-8 console); (2) in this round's work, a test that read Table 8's falsifier from a column the table does not have (Table 8 uses `falsifying`), caught on the first run; (3) the first wording of A2-E48 and A2-E51 said "one-component model" where §8 says "one-component alternative", caught by the test that compares them with B6c-8 and corrected; (4) the first full run failed two tests (the fixed date check in test_admissibility.py, and the ms-event-rate source hash after the UTF-8 fix); both fixed and the routine rerun.
- Limits.** The same agent made the decisions, did the work and ran the audit, on one PC. The F57–F60 decisions are Claude's, made at the author's instruction; they stay open to revision until Amendment 2 is filed. The task-25 candidates are symbol matches, not verified statements. No clean-clone run this round; CI has not run on the round-92 commits.

## Remaining tasks

### Next step (one at a time)

Follow **docs/RELEASE-v1.2-STEPS.md**. Step 1 is yours on 2026-12-04: file `docs\apgi-v-1-2-docx\APGI-OSF-Amendment-2.docx` at osf.io/yk29g and send Claude the DOI and date. Each later step names who does it.

**Lean: complete for this SSOT.** Every registry claim with a Lean target is proved except CL-26, which needs an equation the SSOT does not state.

### Author (Owner: Uxod)
**F61: decided (round 95, withdraw).** Nothing left for you unless you want option (a) later; the Paper 1 and Figures drafts state why the numbers were withdrawn.

**Amendment 2, filing version (round 97, 2026-11-30).** docs/apgi-v-1-2-docx/APGI-OSF-Amendment-2.docx (17 pp.; generator .scratch/r97/make_a2.js). It builds the author's working draft (Claude Doc rev 81) into filing text; the errata cells come from hypotheses.json (47 draft rows matched the registry exactly; A2-E30 … E34 now listed separately). Three decisions by Claude at the author's instruction:
- **A2-E52 (F63):** a mapping note for the §1.5 threshold equation against EQ-ALLO-C1. c_θ·Cₜ is the per-event increment (η_θ·c₂·B(t−1) and δ_reset·B(t), RD-C2-RESET); Δ_info·V_info maps to η_θ·V; the NE forms are equal only at stationarity, when τ_θ·γ_NE^θ·NE = θ*·γ_NE·g_NE.
- **A2.1 sample rule:** the Pred 1.F falsifier needs about N = 385, so it is adjudicated on the pooled samples, and any null short of it is indeterminate.
- **A2.4 sequential Bayes plan for Pred 4.A:** looks at 55/65/75/85/90 analyzable, a ceiling of 105 enrolled. Simulated: confirmation 0.83 at d_z = 0.50 and false confirmation 0.001 under the null; the draft's fixed-N and A2.2 power values reproduce.
Done in round 99: A2-E52 registered (note bound to G0a-81, p. 5) and proved in Lean (12 theorems, claim CL-47); full routine green except the CL-47 approval test. At the filing: add Pred 1.G and the A2.4 plan to the registry records. The Claude Doc working draft is not edited; the .docx supersedes it for filing.

**F62: decided (round 102c).** apgi-implementation v1.2.0 at 7ec6313, apgi-lean v1.2.0 at the release commit, apgi-framework v1.1.0 kept for the figure scripts; the tag commands are in docs/RELEASE-v1.2-STEPS.md step 6.

**SSOT PDF.** Replace `ZENODO\APGI-Single-Source-of-Truth-v1.2.pdf` (stale, fails `--export`) with the round-94 rendering, or render again at the release (B-11). It must pass `release_corpus.py --export`.

**Review A2-E42 … A2-E51**, then **file Amendment 2** on 2026-12-04 at osf.io/yk29g and give Claude the DOI. The registry then closes B-14, KC-OSF-TIER-1F, KC-OSF-TIER-H5 and KC-OSF-T17-SEVERITY, and updates R4, R8, R10, the Table 12/15 records and the A2.6 errata.

**Review the two new drafts:** APGI-Figures (S1/S2 withdrawal wording) and APGI-Theoretical-Positioning (§1 hazard paragraph). Change lists are in `Claude outputs/`.

**O1.** Delete the stale APGI-November-2026 SSOT .docx if wanted (labelled, not removed).

**B-16 task 25 at release.** Run `release_repin.py --release <v1.2 folder>`, re-pin the listed sources, and re-source the 34 candidate rows after reading them in the published files.

**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.

**B-11 at release.** Tag v1.2 and mint the DOI; deposit the SSOT PDF.

### Machine (next rounds)
**After the filing:**
- Register the Amendment 2 DOI.
- Close B-14 and the three known conflicts.
- Rerun osf_crosscheck.py on the amended record.
- Add the Amendment-2 wording to the 7 drafts that need it (Dynamical-Formulation, Figures, Notation, Paper 1, Paper 4, Supplementary, Theoretical-Positioning).
- Draft Advances and Protocols. Protocols-JSON 1.2.0 is built (round 98, docs/v1.2-protocols-json-release.md; Zenodo-version1-2\APGI-Protocols-JSON.zip, 41 predictions with Pred 1.G, Amendment 2 recorded as pending): after the filing run `Claude outputs\protocols-json-v1.2\tools\set_amendment_doi.py` with the DOI and `--zip`. New findings F64 (somatic form vs EQ-PREC-SM-1 at g_NE ≠ 1) and F65 (β_SM range) to register.

**F61 option (a), only if you ask for it later:** a recovery and a sweep at the v1.2 core in the recovery_pipeline.py pattern (design hash, `--check`, report-is-current test), with per-run outputs archived.

**At release:** References.bib, README and CHANGELOG; rerun `submission_readiness.py` after `release_corpus.py --zenodo <v1.2 folder>`. The verdict must read "release gates closed" and every file must be content-ready or generated.

**TC-21 remainder, 62b remainder, 70 remainder, 61b, TC-25** as before.

**Not yet checked against their code:** P2F3 (reduced bifurcation), P3F2 (analytic spectrum), and the schematics' labels against the v1.2 notation (artwork, not text).

### Estimation tasks (need data; not release conditions)
**r_max fit (from B-13).** Fit r_max when the first data set that identifies the stimulus-free event rate exists; until then OP-V12's r_max = 10 s⁻¹ is a design value (configurations.json `fit_status`).

## Rating (1–100) against the SSOT

Three columns: round 93 as recorded → initial (round 93's tree re-rated with what this round found) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: one more disposition table and one more corpus pattern in the established patterns; no new mechanism.
- Mathematical correctness 97 → 97 → 97: no equation or proof changed; the TP draft now states the v1.2 core.
- Specification coverage 99 → 99 → 99: TC-21 partial (6 drafts missing, 7 F61 hits), TC-25 not implemented; no parameter unassigned.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 92 → 92 → 92 (round 99: 93; **round 100: 94**): 248 theorems; CL-46 proved (was assumed); CL-48 (open-loop precision contraction) proved; every Lean-provable claim is done except CL-26, which the SSOT blocks; CL-36 (H10) and CL-7 are empirical.
- Testing 98 → 98 → 98: 731 + 15 tests; a seeded fixture for KC-UNEXEC-SIM; a disposition test.
- Reproducibility 96 → 97 → 97: round 93 was pushed with CI green (re-rated up). Round 94 is local until pushed. Clean clone: see the audit.
- Documentation 98 → 98 → 98: two change lists, update plan corrected, current SSOT rendering.
- Publication readiness 90 → 88 → 89: re-rated down because the round-93 tree carried F61 unflagged (Paper 1 states results without an executed analysis). Up one in the final column: 14 of 20 drafts, F61 machine-gated, the stale SSOT PDF found and a current one made, every membership and the Specifications disposition decided. Still: Amendment 2 not filed, no tag, no reviewers, F61 open.
- Round 102: publication readiness 89 → **90** (filing-text provenance fixed, F64 answered by a proposed note, title lines restored, SSOT PDF current, all three release files drafted); every other dimension unchanged.
- **Overall 96 → 96 → 96.** A perfect specification score would still not be a claim of scientific truth (SSOT §31). F61 is the kind of defect this register exists to catch: a stated result is only as good as the run that produced it.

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
python verification\python\release_repin.py   # round 92: B-16 tasks 23 and 25 (deposit file names; v1.2 re-pin and re-source plan); at the release: --release <v1.2 folder>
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

`generate_lean.py` hashes all thirteen registry files (now including blockers.json), so regenerate and rebuild after changing a production pin. If `test_production.py::test_production_run_report_is_current` fails, production or the pin changed: rerun production_report.py with APGI_IMPL_PATH at the pin and review the diff. If `test_recovery_pipeline.py::test_report_is_current` fails, the study design or code changed: rerun make_recovery_report.py and review the report diff (and GATE_EXPECTED if a gate outcome flips). If `test_osf_crosscheck.py::test_every_flag_is_reviewed` fails, a register cell or erratum changed a number that another OSF table states: read both cells and add a disposition in osf_crosscheck.py (consistent, with the reason, or a finding for the author); never edit the record. If `test_release_repin.py::test_report_is_current` fails, a source pin, a parameter source or a v1.2 Notation or Math Spec draft changed: rerun release_repin.py and read the diff. If `test_ms_event_rate.py::test_report_is_current` fails, the study design, the script or one of its apgi_ref primitives changed: rerun ms_event_rate.py and review the diff. If `check_consistency.py` reports `extraction_unverified`, `bridge_unverified`, `prediction_unverified` or `prediction_register_unverified`, a registry value, bridge record or prediction row changed without re-running extraction. If it reports `register_tier_conflict` or `register_code_unregistered`, Table 12 and Table 15 of the locked record disagree: that is an author item to acknowledge in known-conflicts.json, never something to fix by editing a verbatim cell. To find an evidence quote, run `python verification\python\find_quote.py SRC-ID "regex"`; to check one, run `python verification\python\find_quote.py SRC-ID --check "quote" PAGE`. A `declared_variant` divergence needs `module` and `model_form` fields, and the module must export that MODEL_FORM. New register tables go in hypotheses.json `registers` (table description with `columns`, rows with verbatim cells and page evidence; a page-split row as head and tail `cells`); extraction then verifies them with `verify_table`. New Lean theorems need an equation link in equations.json and a `#guard_msgs` axiom pin; `axiom_check` rejects any axiom outside [propext, Classical.choice, Quot.sound].

After editing a v1.2 draft, re-pin it in source-manifest.json (`test_v12_draft_pins_are_the_live_drafts` fails otherwise) and keep backups outside docs/apgi-v-1-2/ and the corpus: extraction finds pinned files by hash anywhere in the corpus, so a backup there can satisfy a stale pin. After a bibliography change, run `python verification\python\check_dois.py --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib --md docs\apgi-v-1-2 --write` (needs the network; Windows reaches Crossref, the VM does not).

After renumbering or restructuring the SSOT, run `ssot_locators.py`: it lists every registry or source locator that no longer names an existing section or no longer points at the section holding its record. Write SSOT references as `SSOT §n` (the resolver does not see a bare `§n`).

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The round-86 registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
