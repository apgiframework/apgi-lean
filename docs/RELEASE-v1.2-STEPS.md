# APGI v1.2 release: steps (author and Claude)

Written in round 102b (2026-12-03). Order matters: each step needs the one before it. Steps marked **You** need your accounts (OSF, Zenodo, GitHub over SSH); steps marked **Claude** run in a session with this repository.

Code citation (F62, decided 2026-12-03; recorded in verification/reports/release-manifest.json `release.code_citations`):
- apgiframework/apgi-implementation, tag **v1.2.0** at commit **7ec63136638d9b8ed04c8e61aa530a38e2e4c490** (the commit the verification pins; main's 1078826 adds one removed blank line).
- apgiframework/apgi-lean, tag **v1.2.0** at the release commit (after step 6).
- apgiframework/apgi-framework, tag **v1.1.0** (exists; figure scripts, unchanged; no new tag).

## Step 1. File Amendment 2 on OSF (You, 2026-12-04)

1. Open https://osf.io/yk29g → the registration's update flow (as for Amendment 1).
2. Upload `C:\Claude\Projects\apgi-lake\docs\apgi-v-1-2-docx\APGI-OSF-Amendment-2.docx` (sha256 914951d6…). Do not edit it.
3. Before submitting, confirm: no Protocol 0–7 data collected; the A2.4 ceiling of 105 enrolled fits site capacity.
4. Submit. Copy the amendment DOI (10.17605/OSF.IO/…) once OSF shows it, and the date.
5. Send Claude: the DOI, the filing date.

## Step 2. Amendment wording into the drafts (Claude)

`.scratch\r102\after_filing.ps1 -Doi <A2 DOI> -Filed <date>` (dry run passed), then registry closure of B-14, KC-OSF-TIER-1F, KC-OSF-TIER-H5, KC-OSF-T17-SEVERITY, `osf_crosscheck.py`, re-render, `verify_all.ps1`. You: push.

## Step 3. Reserve the Zenodo DOI (You)

1. Sign in at https://zenodo.org and open the v1.1 record: https://doi.org/10.5281/zenodo.23551315.
2. Click **New version**. Zenodo opens a draft that copies v1.1's metadata and files.
3. In the draft, under Digital Object Identifier, answer **No** to "Do you already have a DOI for this upload?" and click **Get a DOI now!**. Copy the reserved DOI (10.5281/zenodo.…).
4. Click **Save draft**. Do **not** publish yet, and do not delete the draft (a deleted draft loses the reserved DOI).
5. Send Claude: the reserved DOI and the release date you will publish on.

## Step 4. Final documents (Claude)

Fill ⟨V12-DOI⟩, ⟨RELEASE-DATE⟩, ⟨RELEASE-YEAR⟩ in README, CHANGELOG and the bib; set every version line to "Version 1.2 · <date>" (OSF record excepted); move the pesochin2026* self-citations to v1.2; re-render all deposit PDFs; render the SSOT as `APGI-Single-Source-of-Truth.pdf` (no version in the name, task 23); write `APGI-v1.2-SHA256SUMS.txt` over the 22 deposit files; run `release_corpus.py --zenodo C:\Claude\Projects\Zenodo-version1-2 --write`, `release_repin.py --release C:\Claude\Projects\Zenodo-version1-2`, re-pin the listed sources and re-source the 34 parameter rows (B-16 task 25); `submission_readiness.py` must say "release gates closed" except B-11; `verify_all.ps1` green; commit. You: push.

## Step 5. Timestamp the checksum file (You, optional; v1.1 did it)

```powershell
cd C:\Claude\Projects\Zenodo-version1-2
pip install opentimestamps-client
ots stamp APGI-v1.2-SHA256SUMS.txt          # writes APGI-v1.2-SHA256SUMS.txt.ots
```

## Step 6. Tag the code (You)

Tag only after step 4's commit is pushed, so the apgi-lean tag carries the final pins. Use annotated tags. Pushing a tag does not create a GitHub Release; if Zenodo's GitHub integration is switched on for a repository, a GitHub Release (not a tag) would mint a separate software DOI, so create Releases only if you want those.

```powershell
# apgi-implementation: tag the pinned commit
cd C:\Claude\Projects\apgi-implementation
git fetch origin
git tag -a v1.2.0 7ec63136638d9b8ed04c8e61aa530a38e2e4c490 -m "APGI v1.2.0: reference implementation of the SSOT v1.2 core (verified by apgi-lean v1.2.0)"
git push origin v1.2.0

# apgi-lean: tag the release commit (main after step 4)
cd C:\Claude\Projects\apgi-lake
git pull --ff-only origin main
git tag -a v1.2.0 -m "APGI v1.2.0: formal verification and registry for the v1.2 release (Zenodo DOI <V12 DOI>)"
git push origin v1.2.0

# check
git ls-remote --tags origin v1.2.0
git -C C:\Claude\Projects\apgi-implementation ls-remote --tags origin v1.2.0
```

## Step 7. Fill out and publish the Zenodo draft (You)

1. Files: delete the copied v1.1 files from the draft. Upload every file in `C:\Claude\Projects\Zenodo-version1-2` (22 deposit files + `APGI-v1.2-SHA256SUMS.txt` + `.ots` if made). Compare the list with README.txt.
2. Metadata:
   - Version: `1.2`. Publication date: the release date from step 3.
   - Title: as v1.1, "Allostatic Precision-Gated Ignition (APGI): Paper series, protocols and companion documents" (unchanged).
   - Resource type: Dataset (as v1.1). License: CC BY 4.0.
   - Description: the SUMMARY section of CHANGELOG.txt.
   - Related works (add): "Is new version of" 10.5281/zenodo.23551315; "Is supplemented by" 10.17605/OSF.IO/YK29G (registration) and the Amendment 2 DOI; "Is supplemented by" https://github.com/apgiframework/apgi-implementation/tree/v1.2.0 and https://github.com/apgiframework/apgi-lean/tree/v1.2.0 (software); "References" https://github.com/apgiframework/apgi-framework/tree/v1.1.0.
3. Check that the DOI field still shows the reserved DOI from step 3.
4. Click **Publish**. After publishing, files can no longer be changed (only metadata).

## Step 8. Verify and close (You, then Claude)

1. Open https://doi.org/<V12 DOI>: it resolves to the v1.2 record; https://doi.org/10.5281/zenodo.21632263 (concept DOI) now lands on v1.2.
2. Download two files and check them: `Get-FileHash <file> -Algorithm SHA256` matches the line in APGI-v1.2-SHA256SUMS.txt.
3. Send Claude "published" with the DOI. Claude records tag and DOI in the release manifest (`release.tag`, `release.doi`), closes B-11 and B-16, updates REMAINING-TASKS and VERIFICATION-REPORT, runs `verify_all.ps1`. You: push.
