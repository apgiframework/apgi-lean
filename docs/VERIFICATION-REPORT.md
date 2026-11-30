# APGI formal verification: report (round 90, 2026-11-29)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 cabc7939… (its registry-derived tables regenerated from this
round's registry; no hand edit). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked
through its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit
manifest (10.5281/zenodo.23551315, 20 files).

Round 90 delta (details in docs/REMAINING-TASKS.md): the author pushed round 89 (CI green) and
decided the open author items. The Amendment 2 content is accepted (A2.1–A2.4) and A2-E3 is
confirmed; filing stays planned for 2026-12-01. The reservoir input stays zₜ (F55). Task 22 is
satisfied (F31). All 2,206 registry records are approved, and 67 parameters carry their approved
Extension membership (TC-01 passes). From the author's .docx sources, the Glossary and the
Thermodynamic Grounding now have v1.2 drafts (12 of 20 deposit files). Writing them surfaced a
defective v1.1 cusp equation (F56) and eight retired v1.1 forms the round-89 change lists had
missed. It also exposed a blind spot in the corpus scan, now fixed.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. An approval records an author's decision, not a truth. Every figure below
has a numerator and a denominator. The previous round's report is in git history (f16be93).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned (214). CI is green on the author's
push of round 89 (f16be93); the round-90 commits are local and unpushed. 12 of the 18 SSOT
release blockers are closed. Of the 6 open, 4 wait on the author (B-11, B-13, B-14, B-16), and
B-14 needs only the filing and its DOI. The other 2 wait on external people (B-07, B-17). 12 of
the 20 v1.1 deposit files have a v1.2 draft, every draft with 0 uncited corpus-pattern hits.
Conformance: 24 of 26 pass; TC-21 waits on the 8 missing drafts, and TC-25 is not implemented
(application layer).

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, on the final registry (20:58–21:20):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (d09d1577… → cabc7939…).
- `ssot_locators.py --write`: **245 registry locators, 0 problems**.
- `release_corpus.py --zenodo … --write`: exit 0; **12 of 20** files drafted; **0 uncited hits**, 0 pin problems.
- Extraction: **2,140 verified, 0 failed** (100 parameters).
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 214 theorems; parallel build, no fallback.
- `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**.
- apgi-lean pytest with production: **672 passed, 1 skipped** (start of round: 670 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 214 theorems axiom-audited; pilot criteria 6 of 7 (the seventh is the CI run itself).
- GitHub Actions "APGI verification": success on f16be93, 3f88bf6, f0ac439 (read 2026-11-29).
- No clean-clone run this round (round 87's clean clone of e5f0603 is the last).

## 3. Proof and test coverage

- Theorems: **214 in 10 modules**; all axiom-audited (unchanged).
- Registered equations with a Lean-backed statement: 61 of 61.
- Parameters: 101, every one with verified evidence or a computed rule; Extension membership:
  30 counted in CFG-CORE, 67 assigned (author-approved), **4 unassigned** (γ_M^θ, γ_A^θ, λ_allo, τ_allo).
- Requirements: 44 (**39 pass**, 1 partial, 3 open, 1 not implemented).
- Conformance tests: **24 pass, 1 partial (TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **12 of 18 closed**; every closed blocker names its gate commit.
- OSF record registered and PDF-verified: all 23 tables and all prose from p. 1 to the end of Appendix E. Not registered: the References.
- v1.1 deposit files with a v1.2 draft: **12 of 20**.
- SSOT locators: **245 of 245**.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records: **2,206, all approved** (61a); errata: 41 (A2-E1 … A2-E41), decided, filed with Amendment 2.
- Known conflicts: 3 open entries (KC-OSF-TIER-1F, KC-OSF-TIER-H5, KC-OSF-T17-SEVERITY), 7 detections, all acknowledged; they close when Amendment 2 is filed. Corpus patterns: 15.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **The corpus scan was blind to HTML-tagged indices, and no longer is.** A pandoc-converted
   draft writes W<sub>in</sub>·u(t); the patterns expect W_in. The v1.1 Glossary source scanned
   clean before the fix and shows its two KC-U-INPUT hits after it (`test_html_indices_are_scanned`).
   No earlier draft used such tags, so no earlier result changes.
2. **The v1.1 Thermodynamic Grounding's reduced cusp contradicts its own analysis (F56).** Its
   display equation defines U(x) as the gate margin; the bistability condition and fold positions
   it then derives hold for U(x) = ¼x⁴ − ½S_t·x² + θ_t·x, which the draft now writes (author to confirm).
3. **The v1.1 Glossary still carried the cross-level product form on θ_ℓ** that SSOT §12.7 retires;
   the draft splits it into EQ-MS-4 (κ_down on the relaxation target) and EQ-THEFF-1 (κ_up in θ_eff only).
4. **TC-01 is enforced, not only reported.** `test_every_record_is_approved` fails if any record
   lacks approval_date or approved_by.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Amendment 2 is accepted but not filed; until it is, the A2.6 errata and the A2.1–A2.4 changes are
  not part of the locked record, and three known conflicts stay open by design.
- F56 waits on the author; the two new drafts await the author's review.
- Four parameters have no Extension membership.
- The F53 memory bound (4.3–14.4 s) is a mean-field estimate; the stimulus-free event rate in
  multi-scale mode at OP-V12 is not yet simulated.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 8 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- The draft-dependent checks run only where the untracked drafts exist.
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; OP-V12 a
  declared design point (B-13); no theorem connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main f16be93 equalled local main at the start; working tree clean; CI green.
- **Defects found:** F56 (v1.1 source) and my round-89 misreading of it; eight retired v1.1 forms
  missed by the round-89 change lists; the scanner's blind spot. In this round's own work: a failed
  write truncated make_approval_list.py, restored from git before any run.
- **Clean clone:** not run this round.

Limits: the same agent did the work and the audit, on one PC; CI has not run on the round-90
commits; the approvals are the author's decisions on registry records, made in one step on the
generated review list; the new drafts are untracked, so their checks run locally only; the
second reader and the four reviewers are human steps this audit does not replace.

## 7. Scores (1–100): round 89 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 97 → 97 → 97
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 92 → 92 → 92
- Testing 98 → 98 → 98
- Reproducibility 96 → 96 → 96
- Documentation 97 → 97 → 98
- Publication readiness 88 → 88 → 89
- **Overall 95 → 95 → 96**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; file Amendment 2 on 2026-12-01 and give the DOI (B-14); F56; assign the
  four open memberships; review the Glossary and Thermodynamic-Grounding drafts; release steps
  (B-11, B-16: tasks 23 and 25); fit r_max when data exist (B-13).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: the multi-scale event-rate simulation; v1.2 drafts in the update-plan
  order (Figures next); Tables 5–11 and 19 against Tables 12 and 17; the References against
  APGI-References.bib.
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
