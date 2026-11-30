# APGI formal verification: report (round 92, 2026-11-30)

Scope: the apgi-lean repository (Lean 4 proofs, the machine-readable registry, the Python
reference implementation and its tests) measured against the APGI Single Source of Truth
(SSOT), framework v1.2, sha256 ad5b40ff… (its registry-derived tables regenerated from this
round's registry; no hand edit). Production code is checked through pinned cross-tests:
apgi-implementation at **7ec6313** (run here at 1078826, which adds only a lint fix) and
apgi-validation at 604a3d9. The locked OSF pre-registration (v1.1, Amendment 1) is checked
through its sha256-pinned PDF; the published v1.1 corpus through the committed Zenodo deposit
manifest (10.5281/zenodo.23551315, 20 files).

Round 92 delta (details in docs/REMAINING-TASKS.md): the author pushed round 91 (CI green on
4d6e711) and asked Claude to decide F57–F60, B-13 and B-16 to fit the series. F57–F60 are
answered by ten Amendment 2 errata (A2-E42 … A2-E51), each aligning a locked OSF cell to the
fullest statement the record already makes of the same code; only A2-E43 moves a boundary
(η² = 0.10 for Pred 5.C becomes indeterminate). B-13 is closed: the release states the declared
operating point with its floor and stimulus-free rates, and r_max stays a design value until
data exist. B-16 task 23 is done (pins name their deposit files) and task 25 is one command at
the release (release_repin.py). One console-encoding crash in ms_event_rate.py was fixed.

Round 93 addendum (2026-11-30, docs and one report generator; registry, drafts and Lean
unchanged): a per-file v1.2 submission-readiness report (docs/v1.2-submission-readiness.md)
finds the release **not ready to submit** while B-11, B-14 and B-16 are open; 6 of 20 deposit
files are content-ready, 5 drafts await the Amendment-2 wording, 5 files have no draft, 3 are
generated at the release and the OSF record stays locked. No draft has a drafting mark. Two
documentation defects were fixed (unfilled markers in REMAINING-TASKS; F53/F54 still called open
in the update plan). GitHub still shows apgi-lean at 4d6e711: the round-92 and round-93 commits
are local.

A Lean proof establishes a consequence of a definition. It is never evidence that APGI
describes the brain. An approval records an author's decision, not a truth. Every figure below
has a numerator and a denominator. The previous round's report is in git history (4d6e711).

## 1. Verdict

**The formal and computational layers are publication-quality for a v1.2 verification
preprint; the framework release is not publication-ready.** Every proof builds with
`lake build --wfail` and every theorem's axioms are pinned (218). CI is green on the author's
push of round 91 (4d6e711); the round-92 commits are local and unpushed. 13 of the 18 SSOT
release blockers are closed. Of the 5 open, 3 wait on the author (B-11, B-14, B-16 task 25 at the
release) and 2 on external people (B-07, B-17). 12 of the 20 v1.1 deposit files have a v1.2
draft, every draft with 0 uncited corpus-pattern hits. Conformance: 24 of 26 pass; TC-21 waits
on the 8 missing drafts, and TC-25 is not implemented (application layer). The OSF cross-check
has no open finding; the author should review A2-E42 … A2-E51 before filing on 2026-12-01.

## 2. Evidence

This PC (Windows, Python 3.12.9, Lean 4.36.0, Mathlib v4.36.0, 7.5 GB RAM),
`verification/verify_all.ps1` with apgi-implementation at 1078826, second full run on the final registry (01:35–01:50):
- `make_ssot_tables.py`: SSOT tables rewritten from the registry and re-pinned (46217ed6… → ad5b40ff…).
- `ssot_locators.py --write`: 0 problems (245 locators).
- `release_corpus.py --zenodo … --write`: exit 0; **12 of 20** files drafted; **0 uncited hits**, 0 pin problems.
- Extraction: **2,140 verified, 0 failed** (100 parameters).
- **`lake build --wfail`: Build completed successfully (7248 jobs)**; 218 theorems; parallel build, no fallback.
- `check_consistency.py`: **7 open (acknowledged), 0 unacknowledged, 0 stale**; erratum check 0 problems.
- `osf_crosscheck.py`: 9 flags, **0 unreviewed, 0 findings**; `references_check.py`: 77 of 77; `release_repin.py`: task 23 open none; task 25 planned (9 pins, 44 rows).
- apgi-lean pytest with production: **719 passed, 1 skipped** (round 91: 703 passed, 1 skipped).
- test_production_validation.py at 604a3d9: **15 passed, 2 skipped**.
- make_report (`--lean-ok`): 218 theorems axiom-audited; pilot criteria 6 of 7 (the seventh is the CI run itself).
- GitHub Actions "APGI verification": success on 4d6e711 (run 46356223399), ae7cba0, f16be93, 3f88bf6 (read 2026-11-30).
- The first full run of this round failed two tests (a fixed date check and the ms-event-rate source hash after the UTF-8 fix); both fixed, then the full routine was rerun.
- No clean-clone run this round (round 87's clean clone of e5f0603 is the last).

## 3. Proof and test coverage

- Theorems: **218 in 10 modules**; all axiom-audited.
- Registered equations with a Lean-backed statement: 61 of 61.
- Parameters: 101, every one with verified evidence or a computed rule; membership:
  30 counted in CFG-CORE, 69 assigned (author-approved), **2 unassigned** (λ_allo, τ_allo).
- Requirements: 44 (**39 pass**, 1 partial, 3 open, 1 not implemented).
- Conformance tests: **24 pass, 1 partial (TC-21 release corpus), 1 not implemented (TC-25, application layer)**.
- Release blockers: **13 of 18 closed** (B-13 this round).
- OSF record registered and PDF-verified: all 23 tables and all prose from p. 1 to the end of Appendix E; the References (77 entries) checked against APGI-References.bib.
- v1.1 deposit files with a v1.2 draft: **12 of 20**.
- Claims: 46; 41 proved, 2 assumed, 3 unresolved.
- Records: **2,206, all approved**; errata: **51** (A2-E1 … A2-E51), decided, filed with Amendment 2; OSF cross-check: 0 open findings.
- Known conflicts: 3 open entries, 7 detections, all acknowledged; they close when Amendment 2 is filed. Corpus patterns: 16.
- Production divergences: apgi-implementation 0 open of 22; apgi-validation 0 open of 7.

## 4. What this round established

1. **F57–F60 have answers inside the record.** Pred 4.A: Table 12 H6 states the A2.4 falsifier,
   so Table 17's covariate reduction (Δηₚ² ≥ 0.02) is the code's one Δηₚ² (A2-E42). Pred 5.C:
   Protocol 5 states its interaction floor as η² > 0.10 in four of five places, and the fifth is
   aligned (A2-E43). Pred 7.G: H14 states the 7.G rule of Tables 11, 15 and 19 under its code
   (A2-E44, A2-E45). Pred 6.A/6.B: Tables 10 and 19 follow Protocol 6 §8, which puts ΔBIC > 10
   with a bootstrap LRT under 6.A and regional specificity under 6.B (A2-E46 … A2-E51). Reading
   these cells also showed that both tables let a nonsignificant occipital dip test confirm,
   which §8 calls indeterminate; the errata remove that. Removing the ten errata brings the four
   round-91 flags back (a test checks this).
2. **B-13 is a release condition only for what a release can state.** The declared operating
   point, its floor (0.0095) and both stimulus-free rates (0.130 and 0.092 s⁻¹) are registered
   and proved or computed; a fitted r_max needs data that no protocol has collected. It is now an
   estimation task, and r_max stays labelled a design value.
3. **Release hygiene is mechanical.** Six pins name their deposit files (hashes unchanged);
   at the release, one command lists every pin to re-hash, and 34 of the 44 SSOT-only parameter
   rows are candidates for re-sourcing to the published Notation Appendix or Math Spec. The
   other 10 keep the SSOT, which becomes a published source when its PDF is deposited.

## 5. What is conditional, assumed or open

The full list is generated in docs/assumption-inventory.md. The main items:

- Amendment 2 is accepted but not filed; A2-E42 … A2-E51 are Claude's decisions at the author's
  instruction and stay open to revision until the filing.
- λ_allo and τ_allo have no membership.
- The event-rate study fixes Π, Γ and w at initial values and θ_eff at θ₀; it is a study of the
  reference equations at one declared point, not a prediction about data. r_max is a design value; B-13 is closed for the release, and the
  fit is an estimation task.
- The task-25 re-source candidates are symbol matches; each must be read in the published file.
- The cross-check compares numbers only; criteria in words are listed for reading, not compared.
- No analysis code is compared against the record (application layer, TC-25).
- TC-21 is partial: 8 of 20 deposit files lack a v1.2 draft (none carries an uncited hit).
- Unchanged: trajectory theorems assume `PipeAdmissible`; Lyapunov only at loop gain 0 (CL-26);
  H10 a hypothesis (CL-36); the Tier-3 → Tier-2 bridge unresolved; κ without a value; no theorem
  connects the cusp normal form to the stochastic pipeline.

## 6. Independent end-to-end audit

- **Baseline.** origin/main 4d6e711 equalled local main at the start; working tree clean; CI green.
- **Defects found:** ms_event_rate.py crashed on a cp1252 console after writing its report
  (pre-existing; fixed). In this round's own work: a test read a Table 8 column that does not
  exist; two errata first said "one-component model" where §8 says "one-component alternative";
  two tests needed updating for the new errata. All fixed before the final run.
- **Clean clone:** not run this round.

Limits: the same agent made the decisions, did the work and ran the audit, on one PC; CI has not
run on the round-92 commits; the second reader and the four reviewers are human steps this audit
does not replace.

## 7. Scores (1–100): round 91 as recorded → initial (re-rated) → final

- Architecture 96 → 96 → 96
- Mathematical correctness 97 → 97 → 97
- Specification coverage 99 → 99 → 99
- Implementation 95 → 95 → 95
- Proof completeness 92 → 92 → 92
- Testing 98 → 98 → 98
- Reproducibility 96 → 97 → 96
- Documentation 98 → 98 → 98
- Publication readiness 89 → 89 → 90
- **Overall 96 → 96 → 96**

Reasons for each score are in docs/REMAINING-TASKS.md ("Rating").

## 8. Genuine blockers

- Author: push apgi-lean; review A2-E42 … A2-E51; file Amendment 2 on 2026-12-01 and give the
  DOI (B-14); assign λ_allo and τ_allo; release steps (B-11; B-16 task 25 with release_repin.py).
- External: second reader (B-07); four reviewers (B-17).
- Machine, feasible next: v1.2 drafts in the update-plan order (Figures next, at OP-V12 with the
  mode stated and r_max labelled a design value); after the filing, register the DOI and rerun the
  cross-check on the amended record.
- Data: the r_max fit (estimation task from B-13).
- Outside this repository: TC-25.
- Open research: CL-26 and CL-36 are hypotheses.
