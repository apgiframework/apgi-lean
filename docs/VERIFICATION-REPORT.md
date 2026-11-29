# APGI formal verification: report (round 87, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 91128209… (7f96da0b… with its registry-derived tables regenerated
from this round's registry). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked through
its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit manifest
(10.5281/zenodo.23551315, 20 files).

Round 87 delta (details in docs/REMAINING-TASKS.md): the seven disagreements that round 86 found
in the locked record (F46–F52) are answered as Amendment 2 errata, clarifications and a note
(A2-E9 … A2-E35), adopted at the author's instruction and bound to the locked words they correct.
With them applied, Pred 1.B, 2.C, 5.A, 5.B, 6.C, 7.B and 7.C each have one decision rule across
Tables 5–19 and §7, and every κ band names κ_syn. The OSF reduced precision equation is kept as a
named variant of EQ-PREC-ODE-1; five new Lean theorems prove the decomposition, the equivalence
condition (ρ_Π·Πⁱ_opt = 0), monotonicity and the bounded equilibrium. No parameter or equation
value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(05952a6).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned (203). CI was green on round 85
(05952a6); round 86 was pushed by the author, and the round-87 commits are local and unpushed.
12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the author (B-11, B-13,
B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit files have a v1.2
draft, every draft with 0 uncited corpus-pattern hits. Conformance: 23 of 26 pass; TC-01 waits on
approvals, TC-21 on the 10 missing drafts, and TC-25 is not implemented (application layer). Every
disagreement the record mirror found (F40–F52) now has a bound, tested answer, so Amendment 2 can
be reviewed whole; three of the answers (F47, F48, F50) change which results count as
falsification and wait for the author's confirmation before filing.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (12:28–12:53 ET):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (7f96da0b… → 91128209…).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: exit 0; **0 uncited hits in the drafts**; the OSF draft re-hashed.
- Extraction: **2,138 verified, 0 failed**.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 203 theorems; parallel build, no fallback.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**; no `erratum_unbound`, no `orphan_theorem`.
- apgi-lean pytest with production: **656 passed, 1 skipped** (start of round: 638 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 203 theorems axiom-audited; 471 of 472 test functions passed (one skipped); pilot criteria 6 of 7 (the seventh is the CI run itself).
- Clean clone of e5f0603 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **599 passed, 58 skipped** (657 in all, as locally: 656 + 1; 6 more skips than round 86, exactly the new draft checks).

CI: apgi-lean origin/main **2a065bb** (round 86) was pushed by the author; its check runs were not
read this round. apgi-implementation 1078826 green (run 46172623145). The round-87 commits are not
pushed.

## 3. Proof and test coverage

- Theorems: **203 in 10 modules** (198 + 5: the OSF precision variant); all axiom-audited.
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (**38 pass**, 2 partial, 3 open, 1 not implemented).
- Conformance tests: **23 pass, 2 partial (TC-01 approvals, TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: **all 23 tables** (Tables 3, 12, 13, 15, 16, 17, 19 and Appendix E from earlier rounds; Tables 1, 2, 4–11, 14, 18, 20–23 this round) and **all prose from p. 1 to the end of Appendix E** (81 prose registers: 7 from round 84, 68 from round 85, 6 this round), in six sections without a gap. Not registered: the References.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 2,202 (61a); errata: 35 (A2-E1 … A2-E35), Proposed.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **One decision rule per code.** With the errata applied, Pred 5.B's falsifier is one string in
   Tables 9, 12, 17 and 19 (the §7 union); Pred 7.C's is one string in Tables 11 and 19; Table 19's
   Pred 7.B falsifier is Table 11's; Pred 1.B falsifies only under Scenario E in Table 5 and §7, as
   Table 19 requires; Pred 2.C confirms on the median within-seed τ everywhere; AC1 decides Pred 6.C.
   The numeric cross-check of Tables 5–11 against Table 19, rerun on the corrected text, loses the
   rule-changing numbers (1.B 0.15, 7.B 0.30, 7.C 0.06); what remains is pinned detail.
2. **The record agrees with SSOT v1.2 on κ** (A2-E30 … A2-E34): its band is κ_syn's, as R12 says.
3. **The OSF precision equation is a proved variant, not a conflict** (A2-E35): EQ-PREC-ODE-1 at
   one level with α_Π = η_Π and 1/τ_Π = η_Π + ρ_Π, plus ρ_Π·Πⁱ_opt; equal exactly when
   ρ_Π·Πⁱ_opt = 0; strictly decreasing in Πⁱ; one equilibrium, between |εⁱ| and Πⁱ_opt.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- The errata A2-E1 … A2-E35 are proposed, not filed. A2-E3 and the F47, F48 and F50 readings wait
  for the author's confirmation; η_Π, ρ_Π and Πⁱ_opt stay record-only symbols until the
  Supplementary-symbols decision.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- Author items: F36, F37, F38, F39; the Supplementary symbol mapping; O1; F31.
- Records are compared with the PDF after squashing whitespace, brackets and dashes, so a dash or
  bracket difference is not seen. Glyph assignments rest on context; only those for characters
  squash keeps can change a result, and the cell match confirms each of those used this round.
- The builders (.scratch/r86, .scratch/r87) are local and untracked; the committed extraction report and the
  tests carry the result.
- The draft-dependent checks run only where the untracked drafts exist; extraction and the v1.1
  scan only where the corpus and the deposit folder exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; OP-V12 a
  declared design point (B-13); no theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main 2a065bb equalled local main at the start; working tree clean.
- **Defects the tools caught:** none in the existing code, proofs or tests. In this round's own
  work: three doc-comment lines over 100 characters failed `--wfail` (wrapped, rebuilt green); a
  pinned post-errata number map missed three entries on its first run (re-pinned to the measured
  set, each entry explained); the new theorems were first unlinked in equations.json
  (`orphan_theorem`), linked before the full routine.
- **Clean clone:** as in §2.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-87
commits; the answers are readings of the record's own rules (Scenario E, the interval-hypothesis
rule, one estimand per code, SSOT R12) that the author confirms or revises; the OSF draft that
carries them is untracked, so its checks run locally only; the second reader and the four
reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 86 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 95
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 90
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 96 → 96 → 97
- Publication readiness 82 → 82 → 86
- **Overall 94 → 94 → 95**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; confirm or revise A2-E9 … A2-E35 (the F47, F48 and F50 readings first);
  confirm A2-E3; F36; F38 and F39; F37; the Supplementary symbol mapping; O1; confirm task 22 (F31);
  carry-forward or revision for the 10 deposit files without a draft; file Amendment 2 (B-14);
  approve records (61a); release steps (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: Tables 5–11 and 19 against Tables 12 and 17; the References against APGI-References.bib.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
