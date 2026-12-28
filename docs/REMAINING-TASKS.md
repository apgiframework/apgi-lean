# APGI verification: remaining tasks

State as of 2026-12-10. apgi-lean `main` is at 5261f7c; the GitHub Actions workflow "APGI verification" passed on that commit. On a Mac (no Lean toolchain) the Python suite gives 672 passed, 3 skipped, 0 failed. The last local full Windows routine (`verify_all.ps1`, including `lake build --wfail`, 7248 jobs) was run on 2026-12-04.

## Where the release stands

- **OSF:** Amendment 2 was filed on 2026-12-09 as an update to the registration osf.io/yk29g. The registration DOI is unchanged (10.17605/OSF.IO/YK29G). The v1.2 Protocols PDF and the Amendment 2 text are hosted on the project osf.io/t5hcq.
- **Zenodo v1.2:** DOI 10.5281/zenodo.25024109 was published on 2026-12-25 (22 files and the SHA-256 list, committed as `verification/data/zenodo-v1.2-SHA256SUMS.txt`).
- **Registry and proofs:** 463 theorems in 21 proof modules, each with an axiom pin to [propext, Classical.choice, Quot.sound]; no sorry, admit or axiom declaration. Equations: 66 of 66 with a Lean-backed statement. Claims: 62 (55 proved, 1 assumed, 6 unresolved). Parameters: 101 (71 with an approved `membership`, 30 counted in CFG-CORE). Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented). Records: 2,228, all approved. Errata: 53 (A2-E1 to A2-E53).
- **Extraction against the published v1.2 deposit (2026-12-28):** 2,140 verified, 0 failed. Release corpus: 15 of 20 deposit files have a v1.2 draft, 0 uncited hits, 0 pin problems.
- **Independent review (B-07, B-17):** waived; `docs/independent-review-brief.md` lists what a reviewer should check first (CL-49–CL-55, the reservoir condition, the broadcast scope, the thermodynamic bridges).
- **Round 102 (Proposed records, approved 2026-12-16):** 12 new records: EQ-FB-1, EQ-MS-6, EQ-BCAST-2, EQ-BCAST-3, CL-56–CL-62 and the optional configuration CFG-RES-CERT. They carry 170 new theorems in eight modules (`ReferenceEstimator`, `Certificates`, `SmallGain`, `StochasticStability`, `CoupledStrata`, `ReservoirMemory`, `BroadcastGraph`, `InformationValue`). Approval records the decision; the records keep record_status Proposed.
- **Lean:** complete for this SSOT. Every registry claim with a Lean target is proved except CL-26, which needs an equation the SSOT does not state. Its decomposition (CL-49–CL-55) proves component boundedness, transition and reset invariance and conditional bounded-input stability, and leaves full nonlinear feedback, unbounded-noise and coupled L0–L4 stability open. Round 102 proves a partial result for each, under hypotheses stated in the record:
  - CL-56: a small-gain certificate, contraction of the proposed feedback law EQ-FB-1, and expected contraction of the hybrid ignition step.
  - CL-57: three noise regimes. Bounded noise holds pathwise; under a drift condition, finite second moments give moment bounds and boundedness in probability; heavy-tailed noise gives an explicit counterexample.
  - CL-58: the bottom-up L0–L4 cascade (L0 carries no threshold), with a small-gain certificate, and the proposed per-level threshold law EQ-MS-6.
  - CL-59 to CL-62: reservoir certificates and memory capacity, routing over the broadcast graph, the information value of the broadcast, and a concrete reference estimator. The estimator result covers the whole registered η_pred range.

  None of them closes CL-26 or the obligations CL-53–CL-55. The canonical dense reservoir meets none of the reservoir certificates 1–3 (`verification/reports/reservoir-certificates.json`), so its echo-state property remains an assumption. The eight records CL-49–CL-55 and EQ-BCAST-1 were approved by the author on 2026-12-16. CL-7 and CL-36 are empirical hypotheses and CL-8 is an assumption about the literature; none of the three is a Lean target.
- **Release blockers (SSOT §30.1, from `specification/blockers.json`):** 13 of 18 closed. B-07 (second reader) and B-17 (external reviewers) were waived by the author on 2026-12-09 and not performed; the waiver is recorded in the SSOT. B-11 (tag and Zenodo DOI), B-14 (Amendment 2 filing; filed, closes at the release) and B-16 (re-pin; applied 2026-12-28, awaiting the author) remain open until the author closes them.
- **Submission readiness:** held by B-11, B-14 and B-16 (`docs/v1.2-submission-readiness.md`).

## Remaining tasks

### At the Zenodo release (author)

1. Done 2026-12-25: the Zenodo record for DOI 10.5281/zenodo.25024109 is published.
2. Tag `apgiframework/apgi-implementation` at the pinned commit 7ec63136638d9b8ed04c8e61aa530a38e2e4c490, and tag `apgiframework/apgi-lean` at the re-pin commit after it is pushed. Do not create GitHub Releases: with the Zenodo GitHub integration on, a Release would mint a separate software DOI. `apgiframework/apgi-framework` keeps tag v1.1.0.
3. Record `release.tag` in the release manifest (`make_release_manifest.py`); `release.doi` is recorded.

### B-16: re-pin and re-source (applied 2026-12-28)

All 9 document pins are files of the published v1.2 deposit, and all 2,140 extraction checks pass against them. Of the 44 rows that rested only on the unpublished SSOT draft, 16 now cite the Notation Appendix or the Mathematical Specification and 28 keep the published SSOT v1.2, each with a reason in `docs/release-repin-plan.md`. No registry value was changed.

Left for the author:

1. Decide three differences between the published v1.2 documents. The registry follows the SSOT in each.
   - c₁ and c₃: the Notation Appendix (p. 12) states ≥ 0; the SSOT states no bound.
   - γ_M^θ and γ_A^θ: the Notation Appendix (p. 13) states positive scalars; the SSOT states no bound.
   - τ_min and τ_max: the Notation Appendix (p. 17) and the Mathematical Specification (p. 30) give 50 ms and about 6 months; the SSOT says participant-estimated.
2. Close B-11, B-14 and B-16 in `specification/blockers.json`, then run the routine below.

### Optional

- Timestamp the checksum list (`ots stamp APGI-v1.2-SHA256SUMS.txt`).
- Open author findings: F3, F7, F8, F10, F23.
- r_max: fit when the first data set that identifies the stimulus-free event rate exists. Until then OP-V12's r_max = 10 s⁻¹ is a design value (configurations.json `fit_status`). This is an estimation task, not a release condition.
- TC-21 (partial: deposit files without a v1.2 draft) and TC-25 (application layer, not implemented).

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (if the parallel Lean build fails with "failed to read file … .olean", it rebuilds one module at a time) (SSOT tables, SSOT section index, release corpus, extraction, generate_lean, lake build, consistency, release manifest, traceability, approval list, recovery, multi-scale event-rate, OSF cross-check, references and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

```powershell
cd <apgi-lean checkout>
# or: verification\verify_all.ps1 -Impl <apgi-implementation checkout at the pinned commit>
python verification\python\make_ssot_tables.py   # D10: SSOT registry-derived parts; re-pins the SRC-SSOT-V12D draft
python verification\python\ssot_locators.py --write   # F26: section index for CI; lists any unresolved SSOT locator
python verification\python\release_corpus.py --zenodo <v1.1 deposit folder> --write   # v1.1 deposit vs v1.2 drafts (TC-21); exit 1 while an uncited hit remains
python verification\python\extract_sources.py --corpus <v1.2 deposit folder> --write
python verification\python\generate_lean.py
lake build --wfail
python verification\python\check_consistency.py
python verification\python\make_release_manifest.py
python verification\python\make_traceability.py
python verification\python\make_approval_list.py   # 61a review list (docs/record-approval-list.md)
python verification\python\make_recovery_report.py   # TC-08d–g study, about 2.5 min
python verification\python\ms_event_rate.py   # SSOT §9.5 / TC-14 multi-scale stimulus-free event rate at OP-V12, about 30 s
python verification\python\osf_crosscheck.py   # OSF Tables 5–11, 19 vs 12, 17 (fails the test on an unreviewed flag)
python verification\python\references_check.py --corpus <corpus folder> --bib <APGI-References.bib>   # OSF references vs the bib
python verification\python\release_repin.py   # B-16 tasks 23 and 25 (record of the v1.2 re-pin); --release <v1.2 folder> checks a download
$env:APGI_IMPL_PATH = "<apgi-implementation checkout>"; python verification\python\production_report.py; Remove-Item Env:APGI_IMPL_PATH   # TC-10/TC-14 report (task 61b)
cd verification\python
$env:APGI_IMPL_PATH = "<apgi-implementation checkout>"   # main must contain the pinned commit
python -m pytest -q -rxs
Remove-Item Env:APGI_IMPL_PATH   # the validation module refuses to run with both packages on sys.path
$env:APGI_VALIDATION_PATH = "<apgi-validation checkout>"
python -m pytest -q -rxs test_production_validation.py
Remove-Item Env:APGI_VALIDATION_PATH
cd ..\..
git add -A
git commit
git push origin main
```

`generate_lean.py` hashes all thirteen registry files (now including blockers.json), so regenerate and rebuild after changing a production pin. If `test_production.py::test_production_run_report_is_current` fails, production or the pin changed: rerun production_report.py with APGI_IMPL_PATH at the pin and review the diff. If `test_recovery_pipeline.py::test_report_is_current` fails, the study design or code changed: rerun make_recovery_report.py and review the report diff (and GATE_EXPECTED if a gate outcome flips). If `test_osf_crosscheck.py::test_every_flag_is_reviewed` fails, a register cell or erratum changed a number that another OSF table states: read both cells and add a disposition in osf_crosscheck.py (consistent, with the reason, or a finding for the author); never edit the record. If `test_release_repin.py::test_report_is_current` fails, a source pin, a parameter source or a v1.2 Notation or Math Spec draft changed: rerun release_repin.py and read the diff. If `test_ms_event_rate.py::test_report_is_current` fails, the study design, the script or one of its apgi_ref primitives changed: rerun ms_event_rate.py and review the diff. If `check_consistency.py` reports `extraction_unverified`, `bridge_unverified`, `prediction_unverified` or `prediction_register_unverified`, a registry value, bridge record or prediction row changed without re-running extraction. If it reports `register_tier_conflict` or `register_code_unregistered`, Table 12 and Table 15 of the locked record disagree: that is an author item to acknowledge in known-conflicts.json, never something to fix by editing a verbatim cell. To find an evidence quote, run `python verification\python\find_quote.py SRC-ID "regex"`; to check one, run `python verification\python\find_quote.py SRC-ID --check "quote" PAGE`. A `declared_variant` divergence needs `module` and `model_form` fields, and the module must export that MODEL_FORM. New register tables go in hypotheses.json `registers` (table description with `columns`, rows with verbatim cells and page evidence; a page-split row as head and tail `cells`); extraction then verifies them with `verify_table`. New Lean theorems need an equation link in equations.json and a `#guard_msgs` axiom pin; `axiom_check` rejects any axiom outside [propext, Classical.choice, Quot.sound].

After editing a v1.2 draft, re-pin it in source-manifest.json (`test_v12_draft_pins_are_the_live_drafts` fails otherwise) and keep backups outside docs/apgi-v-1-2/ and the corpus: extraction finds pinned files by hash anywhere in the corpus, so a backup there can satisfy a stale pin. After a bibliography change, run `python verification\python\check_dois.py --bib <APGI-References.bib> --md docs\apgi-v-1-2 --write` (needs the network; Windows reaches Crossref, the VM does not).

After renumbering or restructuring the SSOT, run `ssot_locators.py`: it lists every registry or source locator that no longer names an existing section or no longer points at the section holding its record. Write SSOT references as `SSOT §n` (the resolver does not see a bare `§n`).

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo <v1.1 deposit folder> --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the earlier CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
