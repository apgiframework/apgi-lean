# APGI formal verification: report (round 85, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 221a5f91… (bb7dbab2… with its registry-derived tables regenerated
from this round's registry). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked through
its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit manifest
(10.5281/zenodo.23551315, 20 files).

Round 85 delta (details in docs/REMAINING-TASKS.md): the author's answers to F40–F45, drafted by
Claude and adopted at the author's instruction, are registered as eight errata bound to the
locked words they correct (Amendment 2 §A2.6) and applied to the v1.2 OSF draft; the prose of the
locked record is registered: 68 prose registers, 1,351 records, covering §7 (the eight protocol
bodies) without a gap and §3, §4 and Appendices A–C between their tables (TC-26, eighth slice).
No theorem, equation value or parameter value changed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. A declared operating point is a design choice, not a fit. Every figure
below has a numerator and a denominator. The previous round's report is in git history
(4e04359).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned; CI is green on origin/main (4e04359).
12 of the 18 SSOT release blockers are closed. Of the 6 open, 4 wait on the author (B-11, B-13,
B-14, B-16) and 2 on external people (B-07, B-17). 10 of the 20 v1.1 deposit files have a v1.2
draft, and every draft scans with 0 uncited corpus-pattern hits. TC-25 is not implemented, TC-01
waits on approvals, and TC-21 (10 files without a draft) and TC-26 (Tables 4–11, 14, 18, 20–23)
are partial. The admissibility divergences F40–F45 now have drafted answers in Amendment 2; one
of them (A2-E3, how Protocol 4 treats a failed session) needs the author's confirmation, and none
is filed. The round-85 commits are local and unpushed.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (07:54–08:21 ET):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (bb7dbab2… → 221a5f91…).
- `ssot_locators.py --write`: **240 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: **20 deposit files, 10 with a v1.2 draft; 0 uncited hits in the drafts; 0 pin problems**.
- Extraction: **1,687 verified, 0 failed** (start of round: 268): 98 parameters, 8 bridge and observable records, 1,581 prediction-register records (the 68 new prose registers and their 1,351 records included).
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 198 theorems; parallel build, no fallback.
- `check_consistency.py`: **3 open (acknowledged), 0 unacknowledged, 0 stale**; the new `erratum_unbound` check finds nothing.
- apgi-lean pytest with production: **589 passed, 1 skipped** (start of round: 519 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 198 theorems axiom-audited; 433 of 434 test functions passed (one skipped); pilot criteria 6 of 7 (the seventh is the CI run itself).
- Methods arithmetic: every count, total, α allocation and power statement the tests read recomputes (test_methods.py), including the Protocol 1 replication pool (Σ(nᵢ − 3) ≥ 190 → N ≥ 134 after 62, ≥ 148 after 48).
- Planted faults on the real pinned text layer: **12 of 12 caught** (a changed count, total, BF bound or α; a dropped, swapped or invented sentence; a glyph removed from the map; a bullet marker removed; a heading edited; a split row moved a page; an end anchor moved inside the register); six kinds also on a synthetic layer in CI.
- Clean clone of c545dcd (no v1.2 drafts, no corpus, no deposit folder: the CI path), production at 1078826: `generate_lean.py --check` in sync; consistency 3 open (acknowledged) / 0 / 0; `make_traceability.py --check` in sync; `ssot_locators.py` 240 registry locators, 0 problems; `release_corpus.py` keeps the committed report; no content change after the checks (conflicts.json line endings only); pytest **558 passed, 32 skipped** (590 in all, as locally: 589 + 1; four more skips than round 84, exactly the four v1.2-draft comparisons of test_methods.py).

CI: apgi-lean origin/main **4e04359 (round 84): all five check runs succeeded** (Lean build and axiom
audit, Python 3.11 and 3.12, apgi-validation cross-check, verification report; 29 Nov 12:02–12:03
UTC), read from the GitHub check-runs API. apgi-implementation 1078826 green (run 46172623145). The
round-85 commits are not pushed.

## 3. Proof and test coverage

- Theorems: **198 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 59 of 59.
- Requirements: 44 (37 pass, 3 partial, 3 open, 1 not implemented).
- Conformance tests: **22 pass, 3 partial (TC-01 approvals, TC-21 release corpus, TC-26 Tables 4–11, 14, 18, 20–23), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: Tables 3, 12, 13, 15, 16, 17, 19 and Appendix E as cell registers; the seven round-84 rule passages; and **68 prose registers**: §7 pp. 84–135 complete, §3–§4 pp. 17–71 and Appendices A–C pp. 135–143 between their tables. Not registered: Tables 4–11, 14, 18, 20–23, §1–§2, Appendix D, the references.
- v1.1 deposit files with a v1.2 draft: **10 of 20**.
- SSOT locators: **240 of 240** resolve and pass their anchor checks.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records awaiting approval: 1,773 (61a); errata: 8, Proposed.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **F40–F45 have answers that fit the series.** Each corrects the locked wording to the rule the
   record states most specifically or most often, and none changes a threshold, sample size, α or
   decision rule: Protocol 6 counts every rejected trial (A2-E1, A2-E2); Protocol 4 gates each
   session and a failed session excludes the participant (A2-E3, a clarification for the author
   to confirm); the gate is cited at §4.2.1 (A2-E4); §4.3.2(a) names the §4.2.1 pipeline (A2-E5);
   64 enrolled absorbs ≈ 14% attrition (A2-E6, A2-E7); a note after Table 3 covers every
   EEG-dependent protocol (A2-E8). The records are untouched; the errata are data bound to the
   locked words, so a correction cannot drift from what it corrects.
2. **The record's prose is mirrored.** 1,351 records reproduce their passages between anchors;
   consecutive registers meet without a gap, so §7 is registered in full and §3, §4 and
   Appendices A–C up to their tables. Seven new private-use glyphs were fixed by context.
3. **The methods' numbers agree with themselves and with Table 3.** No numeric error found; the
   one wording defect found (the Protocol 4 design repeats "15% attrition") joined F44's answer.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- TC-26 remainder: Tables 4–11 (stage alignment, the per-protocol prediction tables), 14, 18 and
  20–23 are not registered; no analysis code is compared against the record (application layer).
- The errata are proposals adopted at the author's instruction and are not filed; A2-E3 changes
  how Protocol 4 handles a failed session and waits for the author's confirmation.
- TC-21 is partial: 10 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- Author items: F36, F37, F38, F39; the Supplementary symbol mapping; O1; F31.
- The prose registers were built from the v1.2 draft and compared with the PDF after squashing
  whitespace, brackets and dashes, so a dash or bracket difference is not seen. Glyph assignments
  rest on context; only those for characters squash keeps can change a result.
- The builders (.scratch/r85) are local and untracked; the committed extraction report and the
  tests carry the result.
- The draft-dependent checks run only where the untracked drafts exist; extraction and the v1.1
  scan only where the corpus and the deposit folder exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; OP-V12 a
  declared design point (B-13); no theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main 4e04359 equalled local main at the start; working tree clean; CI green.
- **Defects the tools caught:** none in this repository's code, proofs or tests. Before merge, the
  builders' own verification rejected first-pass registers for six causes (a start anchor inside a
  split Table 19 row, a table-row anchor that recurs earlier on its page, an escaped colon, a
  Markdown link, a bullet end anchor, two unmapped glyphs), each fixed at the builder, not in a record.
- **Planted faults:** as in §2.
- **Clean clone:** as in §2.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-85
commits; the errata are readings of the record that the author confirms or rejects; the second
reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 84 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 94 → 94 → 94
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 89 → 89 → 89
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 96 → 96 → 96
- Publication readiness 81 → 81 → 82
- **Overall 94 → 94 → 94**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; confirm A2-E3 (or choose the session-only reading); F36; F38 and F39;
  F37; the Supplementary symbol mapping; O1; confirm task 22 (F31); carry-forward or revision for
  the 10 deposit files without a draft; file Amendment 2 (B-14); approve records (61a); release
  steps (B-11, B-16); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: OSF Tables 4–11, 14, 18, 20–23 (TC-26).
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
