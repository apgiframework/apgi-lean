# Reproducing the APGI verification

This file covers SSOT §24.2 deliverables 2, 9 and 10 for this repository: how to rebuild
every proof, rerun every test and check every pin from a clean clone. It does not cover the
empirical deliverables (recovery data, analysis manifests, consent records), which live with
the protocols, not here.

## 1. Environment

- Lean toolchain: `leanprover/lean4:v4.36.0` (file `lean-toolchain`); Mathlib `v4.36.0`
  (pinned in `lake-manifest.json`). Install with elan; `lake exe cache get` downloads the
  Mathlib build cache. A cold build without the cache takes hours.
- Disk: about 15 GB for `.lake`. Memory: about 4 GB free for the largest module
  (`Apgi/Pipeline.lean`); on a machine with less free memory the build slows down sharply.
- Python: 3.12 for the registry job (`verification/python/requirements.txt` pins pytest,
  hypothesis, numpy, mpmath); 3.11 with `apgi-validation/requirements.lock` for the
  apgi-validation cross-check. The production cross-check also needs
  `structlog`, `pydantic` and `scipy` (see the CI workflow).
- Production repositories, checked out at the commits recorded in
  `specification/known-conflicts.json` (`production.commit`, `production_secondary.commit`).
- Memory: on a 7.5 GB Windows PC the parallel `lake build` can fail with "failed to read file …
  .olean" (no elaboration error) when several Mathlib-heavy modules compile at once. Build one
  module at a time (`lake build --wfail Apgi.Dynamics`, …, then `lake build --wfail`);
  `verification/verify_all.ps1` does this automatically.

## 2. From a clean clone

```bash
git clone https://github.com/apgiframework/apgi-lean && cd apgi-lean
lake exe cache get
lake build --wfail                                   # every theorem, every axiom pin

python -m pip install -r verification/python/requirements.txt
python verification/python/generate_lean.py --check  # Spec.lean matches the registry hash
python verification/python/check_consistency.py      # 0 open, 0 unacknowledged, 0 stale
python verification/python/make_traceability.py --check

git clone https://github.com/apgiframework/apgi-implementation ../apgi-implementation
git -C ../apgi-implementation checkout "$(python -c "import json;print(json.load(open('specification/known-conflicts.json'))['production']['commit'])")"
cd verification/python
APGI_IMPL_PATH=../../../apgi-implementation python -m pytest -q -rxs
```

The apgi-validation cross-check runs in a separate interpreter (both production packages ship
a top-level `utils`):

```bash
APGI_VALIDATION_PATH=/path/to/apgi-validation python -m pytest -q -rxs test_production_validation.py
```

On Windows, `verification/verify_all.ps1` runs the whole routine, including the SSOT
regeneration (`make_ssot_tables.py`, which re-pins the SRC-SSOT-V12D draft), the release-corpus scan
(`release_corpus.py --zenodo DIR --write`, which needs the v1.1 deposit folder and exits 1 while an
uncited corpus-pattern hit remains in the v1.2 drafts) and source extraction, and writes
`.verify.log`. To check a PDF export of the SSOT before depositing it:
`python verification/python/release_corpus.py --export FILE.pdf` (it must state the current
registry version, carry every section title and equation ID of the committed section index and state
"SSOT draft sha256 <hash>" equal to the `draft_sha256` of SRC-SSOT-V12D). The v1.2 draft of a deposit file is
`docs/apgi-v-1-2/<stem>.md`, or, for a deposit file that is not a PDF (the Supplementary Materials .xlsx),
a file of the same name there.

## 3. Source pins (needs the corpus)

The published v1.2 PDFs (DOI 10.5281/zenodo.25024109) and the drafts are not in this public repository. `source-manifest.json`
pins each by sha256; `extract_sources.py --corpus DIR --write` locates the files by hash and
re-verifies every evidence quote of `parameters.json` and `bridges.json` and every row of
the registered tables (`hypotheses.json`: OSF Table 15, pp. 53–58, Tables 12 and 13,
pp. 43–50, Table 16, pp. 58–59, Table 17, pp. 59–64, Table 19, pp. 72–84, the Appendix E concordance, pp. 147–148, Table 3, pp. 18–22, the seven exclusion and admissibility passages, pp. 67, 71, 91–92, 97, 110, 122 and 125, the 68 prose registers: §7 pp. 84–135, §3–§4 pp. 17–71 and Appendices A–C pp. 135–143, and the round-86 registers: Tables 1, 2, 4–11, 14, 18 and 20–23, the front matter and §1–§2 pp. 1–17 and the §5, §6 and Appendix D headings, so the locked pre-registration is registered from p. 1 to the end of Appendix E), writing `verification/reports/extraction.json`. The
locked PDF's table font emits private-use code points for some punctuation; the glyph map that
undoes this is stored with each table record and applied to that one source only, because other PDFs in the corpus
use the same code points for other glyphs. The round-85 prose registers were built by `.scratch/r85/build_methods.py` and `build_general.py` (local, untracked) from the v1.2 draft as it stood before the A2.6 errata, then verified against the PDF; the errata in `hypotheses.json` are applied only when the tests compare the draft, never to a record. `check_consistency.py` then fails on any registry
record that changed after its last verified extraction. Without the corpus, CI trusts the
committed extraction report and checks that it matches the current registry by hash.

## 4. Determinism

- Golden vectors (`verification/python/golden_vectors.json`) are computed at 50 significant
  digits with mpmath by `make_golden.py`; the seeded trajectories store their inputs and
  uniform draws, so they do not depend on any RNG implementation (TC-18, TC-19).
- Hypothesis property tests use the profiles in `conftest.py` and `test_twins.py`;
  the `too_slow` health check is suppressed because it measures wall-clock time only.
- `verification/reports/release-manifest.json` records the sha256 of every registry, Lean and
  golden-vector file, the three repository commits, licenses and the toolchain.

## 5. What a green run means

A green run means: every Lean theorem elaborates with only `propext`, `Classical.choice` and
`Quot.sound`; every registry record is complete, typed and traced; every evidence quote was
found in its pinned source; and the reference and pinned production code satisfy the same
statements numerically. It does not mean that APGI describes the brain (SSOT §4.3).

## 4. Bibliography DOIs (needs the network)

`python verification/python/check_dois.py --bib <APGI-References.bib> --md docs/apgi-v-1-2 --write`
resolves every DOI of the bibliography and of the v1.2 drafts at Crossref (DataCite for Zenodo DOIs)
and writes `verification/reports/doi-check.json`; `test_dois.py` checks the committed report. The
bibliography is not in this repository; the report records its sha256.
