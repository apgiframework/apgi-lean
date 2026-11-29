# APGI formal verification: report (round 88, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 036b4dae… (91128209… with its registry-derived tables regenerated
from this round's registry). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked through
its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit manifest
(10.5281/zenodo.23551315, 20 files).

Round 88 delta (details in docs/REMAINING-TASKS.md): the round-87 readings of F47, F48 and F50
were re-checked against the record's rules and kept, with one refinement (A2-E36, Table 10's
Pred 6.C direction cell). F38, F39 and the OSF side of F37 are answered as Amendment 2 entries
A2-E37 … A2-E41; F38 is now detected by `check_consistency.py` and acknowledged
(KC-OSF-T17-SEVERITY). F36 is decided for SSOT §12.6's integrate-then-weight form, carried into
the Dynamical Formulation draft and backed by two new Lean theorems. The Competing-Theories and
Supplementary Materials drafts now use the canonical symbols. No parameter or equation value
changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(f0ac439).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned (205). CI was last read green on
round 85; rounds 86 and 87 were pushed by the author, and the round-88 commits are local and
unpushed. 12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the author
(B-11, B-13, B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit files
have a v1.2 draft, every draft with 0 uncited corpus-pattern hits; the other 10 have a proposed
disposition. Conformance: 23 of 26 pass; TC-01 waits on approvals, TC-21 on the 10 missing drafts,
and TC-25 is not implemented (application layer). Amendment 2 now has an adopted answer for every
finding through F52 and waits only on four design values the record does not state (A2.1–A2.4)
and on filing.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (16:15–16:36):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (91128209… → 036b4dae…).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: exit 0; **0 uncited hits in the drafts**; four drafts re-hashed.
- Extraction: **2,138 verified, 0 failed**.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 205 theorems; parallel build, no fallback (the first full run of this round needed the round-83 sequential fallback).
- `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**; no `erratum_unbound`, no `orphan_theorem`.
- apgi-lean pytest with production: **668 passed, 1 skipped** (start of round: 656 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 205 theorems axiom-audited; pilot criteria 6 of 7 (the seventh is the CI run itself).
- No clean-clone run this round (round 87's clean clone of e5f0603 is the last).

## 3. Proof and test coverage

- Theorems: **205 in 10 modules** (203 + 2: per-level integration versus one leak, F36); all axiom-audited.
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (**38 pass**, 2 partial, 3 open, 1 not implemented).
- Conformance tests: **23 pass, 2 partial (TC-01 approvals, TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: all 23 tables and all prose from p. 1 to the end of Appendix E. Not registered: the References.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 2,202 (61a); errata: 41 (A2-E1 … A2-E41), Proposed.
- Known conflicts: 3 open entries (KC-OSF-TIER-1F, KC-OSF-TIER-H5, KC-OSF-T17-SEVERITY), 7 detections, all acknowledged.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **Table 17's grades follow Table 15's per-code tiers.** With A2-E37 … A2-E39 applied, every row's
   severity is the tier of the code whose falsifier it states (tested row by row); the two literal
   disagreements are detected and acknowledged until filing.
2. **Table 19's omissions are governed, not contradictions** (A2-E40): the note names exactly the
   omissions that remain after A2-E21, recomputed on the corrected Table 19.
3. **One multi-scale model in the companion papers** (F36): the Dynamical Formulation now states
   SSOT §12.6's integrate-then-weight form. Lean proves that one leak on the aggregate equals it
   exactly when all levels share one rate and that no single leak reproduces two different rates,
   so the former Eq. 22 was a different model, not a rewriting.
4. **The drive has one name** where the corpus can still change: S_inst(t) in the
   Competing-Theories draft; the locked OSF's u(t) mapped by A2-E41.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- The errata A2-E1 … A2-E41 are proposed, not filed; the author confirms or revises them. A2-E37's
  grade depends on A2.3, whose test is not yet specified.
- F53 (Ψ in the integrated drive; which states the reset scales) and F54 (u(t) still has two
  meanings in the SSOT and Math Spec) are open author items.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- λ_allo and τ_allo are Notation Appendix symbols that parameters.json does not hold yet.
- The builders (.scratch/r86 … r88) are local and untracked; the committed reports and the
  tests carry the result. The draft-dependent checks run only where the untracked drafts exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; OP-V12 a
  declared design point (B-13); no theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main f0ac439 equalled local main at the start; working tree clean.
- **Defects the tools caught:** none in the existing code, proofs or tests. In this round's own
  work: an unused simp argument (`--wfail`), two draft-fidelity tests that indexed the new note
  rows, a mismatched number pattern in the F39 recomputation, and an unregistered code ("Pred 1.G")
  in known-conflicts text, which failed the first full run; each fixed, then the full routine rerun.
- **Clean clone:** not run this round.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-88
commits; the answers are readings of the record's own rules and of SSOT §12.6 that the author
confirms or revises; the drafts that carry them are untracked, so their checks run locally only;
the second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 87 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 95 → 95 → 96
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 90 → 90 → 91
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 97 → 97 → 97
- Publication readiness 86 → 86 → 87
- **Overall 95 → 95 → 95**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; confirm or revise A2-E36 … A2-E41 and the other round-88 answers; set
  the A2.1–A2.4 design values; F53; F54; confirm task 22 (F31); file Amendment 2 (B-14); approve
  records and the membership proposal (61a); release steps (B-11, B-16); fit r_max when data
  exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: register λ_allo and τ_allo; v1.2 drafts in the update-plan order; Tables
  5–11 and 19 against Tables 12 and 17; the References against APGI-References.bib.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
