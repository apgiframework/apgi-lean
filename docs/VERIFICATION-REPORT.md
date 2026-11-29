# APGI formal verification: report (round 81, 2026-11-28)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 bb7dbab2… (round 80's draft plus the author's e-mail decision D16).
Production code is checked through pinned cross-tests: apgi-implementation at **7ec6313** (run here
at 1078826, which adds only a lint fix) and apgi-validation at 604a3d9. The locked OSF
pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF; the published v1.1
corpus through the committed Zenodo deposit manifest (10.5281/zenodo.23551315, 20 files).

Round 81 delta (details in docs/REMAINING-TASKS.md): D16 applied and the deposit-folder SSOT PDF
replaced by a rendering of the current draft; the Dynamical Formulation §19 pipeline table aligned
with SSOT §10 (author decision) and checked by a crosswalk; v1.2 drafts made for Competing-Theories
and Supplementary Materials, fixing the three corpus-pattern hits of the v1.1 files; OSF Table 17
registered and verified (TC-26, fourth slice); three new author findings (F36–F38). No theorem,
equation value or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(77e86e8).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned. 12 of the 18 SSOT release blockers
are closed. Of the 6 open, 4 wait on the author (B-11, B-13, B-14, B-16) and 2 on external people
(B-07, B-17). 10 of the 20 v1.1 deposit files have a v1.2 draft, and every draft scans with 0
uncited corpus-pattern hits. TC-25 is not implemented, TC-01 waits on approvals, and TC-21
(10 files without a draft) and TC-26 (Table 19, crosswalk, rules, methods) are partial. The four
round-81 commits are local and unpushed, so CI has not confirmed this round.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current; SRC-SSOT-V12D re-pinned d701dfe0… → bb7dbab2… (D16).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 10 with a v1.2 draft; 0 uncited hits in the drafts; 0 pin problems**.
- `release_corpus.py --export`: the deposit-folder SSOT PDF as found **STALE** ("rendered from draft a2293b409e6b…, current pin d701dfe0f8e5…"); the bb7dbab2 rendering **OK**, in `Claude outputs` and as copied into the deposit folder.
- Extraction: **174 verified, 0 failed** (start of round: 162); OSF Table 17 verified on all six pages.
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **445 passed, 1 skipped** (start of round: 434 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- Clean clone of 515ed58 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync (exit 0); `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **428 passed, 18 skipped** (446 in all, as locally: 445 + 1; the skips are the draft-, corpus- and validation-dependent checks). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it on push.

CI: apgi-lean origin/main 77e86e8 (round 80, pushed by the author; 14b8dcb green in run 46192811167);
apgi-implementation 1078826 green (run 46172623145). The round-81 commits (d74992d, 4dac695, 515ed58
and the docs commit) are not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented).
- Conformance tests: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 Table 19 and the rest), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF tables registered and PDF-verified: **5** (Tables 12, 13, 15, 16, 17) of the 6 named in TC-26 (19 remains), plus the crosswalk, rules and methods.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 338 (61a).
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The deposit folder holds the current SSOT.** The PDF there now renders the pinned draft
   bb7dbab2… and passes the export check; the author line is settled (D15, D16).
2. **The Dynamical Formulation runs the canonical order.** Its 19-step multi-scale table follows
   SSOT §10; every core row names its SSOT step, and a test reads the draft and checks the
   citations against the crosswalk. The pre-alignment table fails that test.
3. **The v1.1 corpus defects are fixed in drafts.** Competing-Theories states the canonical
   threshold update instead of λ_θ; the Supplementary workbook states the τ_Π loop-gain form,
   with every other package part byte-identical to the deposit file.
4. **Table 17 is part of the mirrored record.** 11 rows, four of them split across page breaks,
   verified cell for cell against the pinned PDF; every code it cross-references is registered.
5. **The locked record's severity grades disagree once more.** Table 17 grades two claims
   Severity A whose Table 15 codes are Severity B (F38).

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Tables 12, 13, 15, 16 and 17 are registered. Table 19, the H↔Pred crosswalk (p. 148), the
  exclusion and data-admissibility rules and the methods are not, and no analysis code is
  compared against the record (TC-26 remainder, application layer).
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none of them carries an uncited hit).
- The Competing-Theories draft is a pandoc conversion of the v1.1 .docx; its words were compared
  with the deposit PDF, its layout was not.
- Two multi-scale integration forms coexist (F36); Competing-Theories uses uₜ for the drive (F37);
  Table 17 and Table 15 grade Pred 6.A–6.C and 1.F differently (F38). All author items.
- The cited-mention rule accepts any match within 160 characters of its own pattern ID.
- The locked record contradicts itself on severity tiers (1.F; 3.C and 3.D under H5; now also
  6.A–6.C via Table 17); decided for 1.F and H5, open until OSF Amendment 2 is filed.
- OP-V12 is a declared design operating point; r_max is not fitted (B-13).
- Glyph assignments for private-use code points in the pinned OSF PDF rest on context.
- The draft-dependent checks run only where the untracked drafts exist; extraction and the
  v1.1 scan only where the corpus and the deposit folder exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** Round 80's tip (77e86e8) rerun before any change reproduced round 80 exactly
  (434 passed, 1 skipped; 15/2; build; 162/0; 3/0/0; 239/0).
- **Defects the tools caught:** the export check caught the stale deposit-folder PDF; the
  release scan confirmed the three v1.1 hits and their absence from the new drafts; extraction
  verified Table 17 on the real pinned PDF; reading Table 17 against Table 15 found F38; reading
  the Dynamical Formulation against Math Spec §13 found F36 and two wrong step references.
- **Planted faults:** the pre-alignment Dynamical Formulation table fails the row-citation test;
  the new draft rule is tested on precedence, .xlsx acceptance and PDF refusal.
- **Clean clone of 515ed58** (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync (exit 0); `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **428 passed, 18 skipped** (446 in all, as locally: 445 + 1; the skips are the draft-, corpus- and validation-dependent checks). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it on push.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the four
round-81 commits; the second reader and the four reviewers are human steps this audit does not
replace.

## 7. Scores (1–100): round 80 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 98 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 98 → 98
- Reproducibility 95 → 95 → 95
- Documentation 96 → 96 → 96
- Publication readiness 80 → 79 → 81
- **Overall 94 → 93 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; F36 (multi-scale integration form); F38 (Table 17 severity, in
  Amendment 2); F37; the Supplementary symbol mapping; O1 (stale SSOT copies outside the repo);
  confirm task 22 (F31); carry-forward or revision for the 10 deposit files without a draft; file
  Amendment 2 (B-14); approve records (61a); release steps (B-11, B-16); fit r_max when data exist
  (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: Table 19 and the p. 148 crosswalk (TC-26).
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
