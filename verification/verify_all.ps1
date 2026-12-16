# Full local verification routine (docs/REMAINING-TASKS.md "Routine after any registry edit"). Writes .verify.log.
# -Impl: an apgi-implementation checkout at the pinned commit (a worktree when local main is ahead of the pin).
param([string]$Impl = "C:\Claude\Projects\apgi-implementation")
$ErrorActionPreference = "Continue"
Set-Location C:\Claude\Projects\apgi-lake
$log = "C:\Claude\Projects\apgi-lake\.verify.log"
function Run($name, $block) { "=== $name ===" | Out-File -Encoding utf8 -Append $log; (& $block 2>&1 | Out-String -Width 300) | Out-File -Encoding utf8 -Append $log; "--- exit $LASTEXITCODE" | Out-File -Encoding utf8 -Append $log }
"START $(Get-Date -Format o) impl=$Impl ($(git -C $Impl rev-parse --short HEAD))" | Out-File -Encoding utf8 $log
Run "ssot-tables" { python verification\python\make_ssot_tables.py }   # D10: registry-derived SSOT parts; re-pins SRC-SSOT-V12D
Run "ssot-index" { python verification\python\ssot_locators.py --write }   # F26: section index for CI; fails on any unresolved SSOT locator
Run "release-corpus" { python verification\python\release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write }   # round 80: v1.1 deposit vs v1.2 drafts, TC-21 scan (exit 1 while uncited hits remain)
Run "extract" { python verification\python\extract_sources.py --corpus C:\Claude\Projects\Neuro-Brain\Neuro-Input --corpus C:\Claude\Projects\apgi-lake\docs\apgi-v-1-2 --write }
Run "generate_lean" { python verification\python\generate_lean.py }
Run "lake" { lake build --wfail }
$leanOk = ($LASTEXITCODE -eq 0)
if (-not $leanOk) {
  # Round 83: on this 7.5 GB PC the parallel build can fail with "failed to read file ... .olean" (no elaboration
  # error; several Mathlib-heavy modules map Mathlib at once). Rebuild one module at a time, then the library.
  foreach ($m in "Apgi.Basic","Apgi.Spec","Apgi.Pilot","Apgi.Dynamics","Apgi.Core","Apgi.Extensions","Apgi.Coverage","Apgi.Pipeline","Apgi.Strata","Apgi.Epistemic","Apgi.Stability","Apgi.Identifiability") {
    Run "lake-sequential $m" { lake build --wfail $m }
  }
  Run "lake-retry" { lake build --wfail }
  $leanOk = ($LASTEXITCODE -eq 0)
}
Run "consistency" { python verification\python\check_consistency.py }
Run "manifest" { python verification\python\make_release_manifest.py }
Run "traceability" { python verification\python\make_traceability.py }
Run "approval-list" { python verification\python\make_approval_list.py }   # 61a review list; test_record_approval_list_is_current needs it (round 79)
Run "recovery" { python verification\python\make_recovery_report.py }   # TC-08d-g study, about 3 min (task 62b)
Run "ms-event-rate" { python verification\python\ms_event_rate.py }   # SSOT 9.5 / TC-14: multi-scale stimulus-free event rate at OP-V12, about 30 s (round 91)
Run "reservoir-certificates" { python verification\python\reservoir_certificates.py }   # EQ-RES-1/2: certificates 1–5 for the registered reservoir and memory capacity, about 60 s
Run "osf-crosscheck" { python verification\python\osf_crosscheck.py }   # round 91: OSF Tables 5-11, 19 vs 12, 17, numbers per code
Run "references" { python verification\python\references_check.py --corpus C:\Claude\Projects\Neuro-Brain\Neuro-Input --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib }   # round 91: OSF record references vs the bib
Run "release-repin" { python verification\python\release_repin.py }   # round 92: B-16 tasks 23 and 25 (deposit file names, v1.2 re-pin and re-source plan)
Run "submission-readiness" { python verification\python\submission_readiness.py }   # round 93: per-file v1.2 readiness (after release-corpus)
$env:APGI_IMPL_PATH = $Impl
Run "production-report" { python verification\python\production_report.py }   # TC-10/TC-14 report for the pinned core (task 61b)
Remove-Item Env:APGI_IMPL_PATH
Set-Location verification\python
$env:APGI_IMPL_PATH = $Impl
Run "pytest" { python -m pytest -q -rxs -p no:cacheprovider --junitxml=..\reports\junit.xml }
Remove-Item Env:APGI_IMPL_PATH
$env:APGI_VALIDATION_PATH = "C:\Claude\Projects\apgi-validation"
Run "pytest-validation" { python -m pytest -q -rxs -p no:cacheprovider test_production_validation.py }
Remove-Item Env:APGI_VALIDATION_PATH
Set-Location C:\Claude\Projects\apgi-lake
if ($leanOk) { Run "report" { python verification\python\make_report.py --junit verification\reports\junit.xml --lean-ok } }   # proof-status.json, verification-report.md
else { Run "report" { python verification\python\make_report.py --junit verification\reports\junit.xml --lean-log failed } }
"END $(Get-Date -Format o)" | Out-File -Encoding utf8 -Append $log
