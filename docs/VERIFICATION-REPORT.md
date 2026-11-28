# APGI formal verification: report (round 80, 2026-11-28)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 5f11f6fd… (round 79's draft with its registry-generated registers
regenerated). Production code is checked through pinned cross-tests: apgi-implementation at
**7ec6313** (run here at 1078826, which adds only a lint fix) and apgi-validation at 604a3d9. The
locked OSF pre-registration (v1.1, Amendment 1) is checked through its sha256-pinned PDF. New this
round: the published v1.1 corpus is checked through the Zenodo deposit manifest
(10.5281/zenodo.23551315, 20 files, committed verbatim).

Round 80 delta (details in docs/REMAINING-TASKS.md): the v1.1 → v1.2 release corpus is defined and
scanned (release_corpus.py, docs/v1.2-release-corpus.md); a stale SSOT PDF (registry 0.3.1) in the
deposit folder is detected and a fresh rendering of the pinned draft passes the same check (F30);
OSF Table 16 is registered and verified (TC-26, third slice); the 17-row execution table of the
Math Spec and the 15-step SSOT pipeline are mapped and checked; one v1.2 draft defect (F32) and
one registry defect (F33) are fixed; TC-21 is re-rated pass → partial. No theorem, equation value
or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(6c51961).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned. 12 of the 18 SSOT release blockers
are closed. Of the 6 open, 4 wait on the author (B-11, B-13, B-14, B-16) and 2 on external people
(B-07, B-17). Only 8 of the 20 v1.1 deposit files have a v1.2 draft, one uncited corpus-pattern hit
remains in the drafts, the SSOT PDF in the deposit folder is stale, TC-25 is not implemented,
TC-01 waits on approvals, TC-21 and TC-26 are partial, and rounds 78–80 are not pushed, so their CI
is not observed.

## 2. Evidence

This PC (Windows, Python 3.12.9, numpy 2.1.3, Lean 4.36.0, Mathlib v4.36.0),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final tree:
- `make_ssot_tables.py`: both SSOT copies current; SRC-SSOT-V12D re-pinned 68697dd1… → 5f11f6fd….
- `ssot_locators.py --write`: **239 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 8 with a v1.2 draft; 1 uncited hit; 0 pin problems** (exit 1 by design while the hit remains).
- `release_corpus.py --export`: the deposit folder's SSOT PDF **STALE** (registry 0.3.1; 2 of 105 section titles missing); the fresh rendering **OK**.
- Extraction: **162 verified, 0 failed** (start of round: 158).
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **432 passed, 1 skipped** (start of round: 409 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- apgi-implementation at 1078826 at the CI pins (fresh venv, mypy 1.19.0, numpy 1.26.4): `mypy .` no issues in 105 source files.
- Clean clone of dbc3296 (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 239 registry locators, 0 problems against the committed index; `release_corpus.py` keeps the committed report; pytest **417 passed, 16 skipped** (433 in all, as locally: 432 + 1; the skips are the draft-, corpus- and validation-dependent checks). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it.

CI: round 77 (5802022) green on GitHub (run 46088485414). Rounds 78–80 not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented).
- Conformance tests: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 Tables 17 and 19), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF tables registered and PDF-verified: 4 (Tables 12, 13, 15, 16) of the 6 named in TC-26 (17 and 19 remain), plus the crosswalk, rules and methods.
- v1.1 deposit files with a v1.2 draft: 8 of 20.
- SSOT locators: **239 of 239** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The release corpus has a definition and a scan.** The v1.1 deposit manifest is in the
   repository; each deposit file is matched to its v1.2 draft, its source pin and its
   corpus-pattern hits. A mention that names its own pattern ID is distinguished from a defect.
2. **A stale rendering cannot pass for the SSOT.** The export check reads the registry version,
   every section title and every equation ID; the PDF found in the deposit folder fails it, and a
   rendering of the pinned draft passes.
3. **Published pins are the published files.** Every PDF source pin is a deposit file, except
   SRC-ADVANCES, which now says it pins the v1.0 file. The task-22 sentence lives only there.
4. **Table 16 is part of the mirrored record.** F1, F2 and F_res verified cell for cell, the
   page-split row included.
5. **Both pipeline numberings describe one order.** The crosswalk is total and order-preserving,
   so "17 steps" (Math Spec Table 3 with its two optional steps) and "15 steps" (SSOT §10) name
   the same causal order; the proposed-SSOT 17-step order stays rejected.
6. **The production type-check passes at its pins.** The round-79 mypy report was a numpy 2 stub
   artifact.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Tables 12, 13, 15 and 16 are registered. Tables 17 and 19, the H↔Pred crosswalk (p. 148), the
  exclusion and data-admissibility rules and the methods are not, and no analysis code is
  compared against the record (TC-26 remainder, application layer).
- TC-21 is partial: 12 of 20 deposit files lack a v1.2 draft, the SSOT draft carries one uncited
  hit (D14 proposed), and the v1.1 Competing-Theories file writes λ_θ twice.
- The cited-mention rule accepts any match within 160 characters of its own pattern ID; a text
  that cites the ID while endorsing the form would pass. The scan covers PDF, Markdown, text,
  .docx, .bib and the text members of a .zip; the .xlsx is not scanned.
- The locked record contradicts itself on three severity tiers (1.F; 3.C and 3.D under H5);
  decided by the author, open until OSF Amendment 2 is filed.
- OP-V12 is a declared design operating point; r_max is not fitted (B-13).
- The draft-dependent checks (fidelity, condensation, crosswalk titles, release-corpus freshness)
  run only where the untracked drafts exist; extraction and the v1.1 scan only where the corpus
  and the deposit folder exist.
- Extraction squashes whitespace, brackets and dashes, so a sign is never verified by quote
  matching alone.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** Round 79's tip (6c51961) rerun before any change: 409 passed, 1 skipped; build,
  extraction, consistency and locators as reported in round 79.
- **Defects the tools caught:** F32 and the SSOT's uncited mention (release scan), the
  SRC-ADVANCES pin (pin check), F30 (export check), F31 (page scan of both Advances files). F33
  was found by reading the deposit README against the manifest, then fixed and pinned by a test.
  The first routine run with the new tool crashed on a cp1252 console; fixed.
- **Clean clone of dbc3296** (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 239 registry locators, 0 problems against the committed index; `release_corpus.py` keeps the committed report; pytest **417 passed, 16 skipped** (433 in all, as locally: 432 + 1; the skips are the draft-, corpus- and validation-dependent checks). `lake build` was not repeated in the clone (it needs the Mathlib build cache); the local `--wfail` build covers the same sources, and CI repeats it.

Limits: the same agent did the work and the audit, on one PC; rounds 78–80 have no CI run; the
push needs the author's SSH key (`Permission denied (publickey)` again this round); the second
reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 79 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 98 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 98 → 98
- Reproducibility 94 → 94 → 95
- Documentation 96 → 95 → 96
- Publication readiness 80 → 78 → 79
- **Overall 94 → 93 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Pushes (author's key): apgi-implementation 7ec6313 and 1078826 first, then apgi-lean rounds 78–80.
- Author: replace the stale SSOT PDF (F30); approve D14; confirm task 22 against the v1.1 Advances
  (F31); decide carry-forward or revision for the 12 deposit files without a v1.2 draft (Competing-
  Theories must change); file Amendment 2 (B-14); approve records (61a); release steps (B-11, B-16);
  fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: Tables 17 and 19 and the p. 148 crosswalk (TC-26), after the push.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
