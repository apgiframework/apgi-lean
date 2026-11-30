# APGI verification: remaining tasks

State as of 2026-11-29 21:20 ET (round 90, closed). Measured against **APGI Single Source of Truth (SSOT), framework v1.2** (docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md, sha256 **cabc7939…**, pinned as SRC-SSOT-V12D; was d09d1577…: `make_ssot_tables.py` rewrote its registry-derived parts, no hand edit). Mathematical Specification draft unchanged (SRC-MATHSPEC-V12D 302b91f9…). Registry spec 0.7.0, thirteen files, registry hash **6e4569b8…** (Apgi/Spec.lean; was 1a2ba63f…).

- Repositories, all `main` only:
  - apgi-lean: origin/main **f16be93** (round 89, pushed by the author; `git ls-remote` 2026-11-29); GitHub Actions "APGI verification" **success** on f16be93 (also 3f88bf6, f0ac439). Local, **not pushed**: the round-90 commits (3a7d4eb and the two after it).
  - apgi-implementation: origin/main 1078826, unchanged.
  - apgi-validation: origin/main 604a3d9, unchanged.
- Round 90 final checks (this PC, Windows, Python 3.12.9, Lean 4.36.0; `verify_all.ps1 -Impl C:\Claude\Projects\apgi-implementation` at 1078826, 20:58–21:20): SSOT tables rewritten and re-pinned (cabc7939…); section index **245 registry locators, 0 problems**; release corpus exit 0 (**12 of 20** deposit files with a v1.2 draft, **0 uncited hits**, 0 pin problems); extraction **2,140 verified, 0 failed**; `lake build --wfail` **Build completed successfully (7248 jobs)**, parallel build, no fallback; consistency **7 open (acknowledged), 0 unacknowledged, 0 stale**; pytest with production **672 passed, 1 skipped** (start of round 670 passed, 1 skipped); test_production_validation.py at 604a3d9 **15 passed, 2 skipped**; make_report: **214 theorems** axiom-audited. The mid-round run after the first commit (3a7d4eb) was green too (670/1; lake needed the sequential fallback, round 83).
- Rating against the SSOT (1–100, nine dimensions): **overall 95 (round 89) → 95 (re-rated) → 96**. Reasons at the end of this file.

## Completion against the SSOT (numerator / denominator)

- Release blockers closed (SSOT §30.1, generated from specification/blockers.json): **12 of 18** (unchanged). Open: B-07 (external: second reader), B-11 (author: v1.2 tag and Zenodo DOI), B-13 (declared OP-V12; r_max fit pending data), B-14 (author: file Amendment 2 on 2026-12-01 at osf.io/yk29g; its content is now accepted), B-16 (author: tasks 23 and 25 at the release; 22 and 44 done), B-17 (external: reviewers).
- v1.2 documents (docs/v1.2-release-corpus.md): **12 of 20** deposit files have a v1.2 working draft (was 10; Glossary and Thermodynamic-Grounding added). Without a draft: Advances, Figures, Protocols, Protocols-JSON.zip, Theoretical-Positioning, References.bib, README, CHANGELOG.
- Corpus-pattern hits: **0 uncited in the v1.2 drafts** (15 patterns; the scan now reads HTML sub/superscripts).
- SSOT locators: **245 of 245**.
- Conformance tests TC-01…TC-26: **24 pass, 1 partial (TC-21: 8 deposit files without a draft), 1 not implemented (TC-25, application layer)**. TC-01 passes: every record approved.
- Lean: **214 theorems in 10 modules**, all axiom-pinned; no sorry, admit or axiom declaration (unchanged this round).
- Equations: 61 of 61 with a Lean-backed statement. Claims: 46 (41 proved, 2 assumed, 3 unresolved). Requirements: 44 (39 pass, 1 partial, 3 open, 1 not implemented). Parameters: 101 (67 with an approved `membership`, 30 counted in CFG-CORE, **4 unassigned**). Known conflicts: 3 open entries, 7 detections. Records: **2,206, all approved** (61a). Errata: 41 (A2-E1 … A2-E41), decided, filed with Amendment 2.
- Author findings still open: **F56** (new), F3, F7, F8, F10, F23; the four unassigned memberships. Closed this round by author decision: **F55, F31, A2.1–A2.4, A2-E3, 61a**.

## Done this round (2026-11-29, round 90)

The author pushed round 89 (origin/main f16be93; CI "APGI verification" green on f16be93, 3f88bf6 and f0ac439) and decided the open author items: accept the Amendment 2 cards, confirm A2-E3, F55 = standardized errors zₜ, task 22 satisfied (F31), approve all 61a registers and the membership proposal, and supplied the Glossary and Thermodynamic-Grounding sources (.docx) in C:\Claude\Projects\ZENODO.

- **Amendment 2 cards accepted (B-14).** All eleven round-89 suggestion cards in the draft (https://claude.ai/artifact/KoqCqBjwHTPNSG5Swghgqn) accepted on the author's word, doc rev 44 → 65; then the labels "Proposed … (author to confirm)" became "Adopted … (accepted by the author on 2026-11-29)" for A2.1 (Pred 1.F = the moderator slope β_std), A2.2 (atomoxetine values; the study physician and the IND/CTA still fix the final ones), A2.3 (Pred 1.G) and A2.4 (criterion-shift rule), and the open items A2.1–A2.4 and A2.6 are ticked (rev 76). Registry: blockers.json B-14 gate text. Filing (2026-12-01, osf.io/yk29g) and the DOI remain.
- **A2-E3 confirmed** (per-participant 30% gate over the session-only reading). hypotheses.json A2-E3 `decided_by`; the draft's A2.6 item.
- **F55 decided: the reservoir input is zₜ** (Math Spec §10), not the observations. No draft text changes (round 89 already wrote zₜ everywhere); symbols.json z_vec records the decision.
- **F31: task 22 satisfied.** The author confirms that the v1.1 deposit APGI-Advances.pdf, which lacks the κ overhead sentence, meets task 22. blockers.json B-16: decision and status ("tasks 23 and 25 at the next Zenodo release; tasks 22 and 44 done"). B-16 stays open.
- **61a: every record approved.** `approve_records.py --by Uxod --date 2026-11-29 --all` set approval_date and approved_by on **2,206 of 2,206** records (parameters, equations, claims, requirements, bridges, predictions and register rows, blockers, operating points). The membership proposal is written into parameters.json as a new `membership` field for its **67** placed parameters (assigned from docs/extension-membership-proposal.md by .scratch/r90/assign_membership.py; status_basis updated), and the 30 CFG-CORE parameters' status_basis now says they are counted in the manifest. make_approval_list.py lists the memberships and flags the four still unassigned. REQ-TC-01 → **pass**, with the new test `test_every_record_is_approved`. Approval records the author's decision on each record, not its truth (SSOT §31).
- **Glossary v1.2 working draft** (docs/apgi-v-1-2/APGI-Glossary.md, from the author's APGI-Glossary.docx via pandoc; .scratch/r90/build_glossary.py, every edit asserts one match). Version line; LNN entry u(t) → zₜ (KC-U-INPUT, F54/F55); new entries Bₜ, OP-V12, Π_rel, θ_floor, u(t), zₜ, a_ℓ, multi-scale reset. Beyond the round-89 change list, the .docx showed four more v1.1 forms that v1.2 retires, fixed with SSOT citations: (1) **Cross-level threshold modulation** wrote θ_ℓ(t) = θ₀,ℓ·[1 + κ_down·…]·[1 − κ_up·…], the product on the state that SSOT §12.7 forbids; rewritten as EQ-MS-4 (κ_down on the relaxation target, Π_{ℓ+1}/Π_max, mean phase, bounded [0.5, 1.5]·θ₀,ℓ) plus EQ-THEFF-1 (κ_up in θ_eff only). The change list's separate κ_up entry is folded into it rather than duplicated. (2) The **drive** was written J_t with Πᵉ_rel (no eff) and |zⁱ|; now S_inst per EQ-DRIVE-1 (J_t is not a v1.2 symbol). (3) The **θ_eff read-out** lacked the κ_up factor and −u(t); now EQ-THEFF-1 with its single-scale reduction and the read-out rule. (4) **ρ_retain** "Range [0.1, 0.5]" → canonical [0.1, 0.5], admissible [0, 1] (SSOT §6), plus the multi-scale reset; "ignition probability reaches 0.5" → propensity Bₜ (EQ-IGN-2); the ATP/bit bands name κ_syn (A2-E30…A2-E34). Empty heading paragraphs of the .docx dropped (layout only).
- **Thermodynamic-Grounding v1.2 working draft** (docs/apgi-v-1-2/APGI-Thermodynamic-Grounding.md; .scratch/r90/build_tg.py). Version line; adopted cusp in the canonical form V(x) = x⁴/4 + a·x²/2 + θ̃·x, θ̃ = (θ_eff,t − S_t)/u₀, a < 0, folds ±2(−a/3)^{3/2}, linear gate only as a → 0⁻, CL-7 caveat, Lean names (EQ-CUSP-1/2; removes u_t); Appendix A symbols (a, θ̃, u₀; U and V); κ_syn for the registered bands (Appendix A, §1.7). Also fixed, beyond the change list: **B_t** was defined as the 0/1 ignition indicator (now B(t), with B_t the propensity, EQ-IGN-2); three statements P(B_t = 1) = σ[γ_sig(S_t − θ_t)] (§2.3, §6 item 4, Appendix A) now give the propensity and the hazard r_max·B_t (EQ-HAZARD-1); §2.1 said r(t) receives δ_reset (now δ_ref, EQ-REF-1) and omitted the floor (now EQ-ALLO-1); S_t and its drive per EQ-DRIVE-1; θ_eff's full read-out cited. The "Amendment 2" companion line and the v1.2 citations wait for B-14 and B-11.
- **Release-corpus scanner: HTML indices (TC-21).** The corpus patterns are written for the PDF text layer and LaTeX-style indices, so a pandoc-converted draft writing W<sub>in</sub>·u(t) passed the scan unseen (the v1.1 Glossary source scanned clean). `release_corpus.unmarkup` turns <sub>x</sub> into _x and <sup>x</sup> into ^x before matching; the v1.1 Glossary source now shows its two KC-U-INPUT hits and both v1.2 drafts 0. Test `test_html_indices_are_scanned`.

## Findings this round

- **F56 (author to confirm).** The v1.1 Thermodynamic Grounding §2.2 reduced cusp, in the .docx and in the deposited PDF alike, reads "U(x) = ¼x⁴ − ½S_t·x² + U_t/U_o·x, U(x) = θ_t − S_t": the second clause defines the potential as the gate margin, and U_t/U_o is not defined. The paragraph's own results (bistable iff 4S_t³ > 27θ_t², folds at θ_t = ±2(S_t/3)^{3/2}, ignition needs θ_t < 0) hold for the linear coefficient θ_t, so the v1.2 draft writes U(x) = ¼x⁴ − ½S_t·x² + θ_t·x. Round 89's change list had quoted this paragraph as "(θ − S)x/u₀"; that was a misreading of the PDF, and with θ − S as the coefficient ignition would not require θ < 0. If the author meant a different reduced form, the paragraph's analysis changes with it.
- **Observation.** The corpus scan had a blind spot for HTML-tagged indices (fixed above). No existing draft used such tags, so no earlier result changes.

## Independent end-to-end audit

- **Baseline.** origin/main f16be93 equalled local main at the start; working tree clean; CI green on f16be93.
- **Final tree, full routine:** numbers at the top of this file.
- **Defects found this round:** (1) a v1.1 cusp equation that contradicts its own analysis (F56), and a misreading of it in my round-89 change list; (2) four further retired v1.1 forms in the Glossary and four in the Thermodynamic Grounding that the round-89 change lists had missed (listed above); (3) a blind spot of the corpus scan for HTML-tagged indices, which hid exactly such forms. One self-inflicted fault: a failed write truncated make_approval_list.py; it was restored from git before any run, and the final run used the restored and edited file.
- **Limits.** The same agent did the work and the audit, on one PC. The approvals record the author's decisions; they do not make any claim true, and the consistency checks still run on approved records. The two new drafts are untracked (docs/apgi-v-1-2/ is gitignored), so their scan runs locally; their build scripts and the .docx conversions are in `.scratch/r90/` (also untracked). F56's restated equation follows the paragraph's own analysis and waits for the author's confirmation. No clean-clone run this round; CI has not run on the round-90 commits.

## Previous rounds

Round 89 (2026-11-29): F53 decided (EQ-MS-5, Ψ inside the integrated drive; EQ-RESET-2, the multi-scale reset on G₁ and x; 9 Lean theorems); F54 decided (u(t) urgency only; reservoir input zₜ; corpus pattern KC-U-INPUT); λ_allo, τ_allo registered; Amendment 2 proposals laid as suggestion cards; Glossary and Thermodynamic-Grounding change lists. Round 88: F37, F38, F39 and the F50 direction cell answered as A2-E36…A2-E41; F36 decided; 69-parameter membership proposal. Round 87: F46–F52 answered as A2-E9…A2-E35. Round 86: the rest of the OSF record registered. Round 85: F40–F45 answered (A2-E1…A2-E8). Rounds 81–84: OSF Tables 3, 17, 19, Appendix E; D16. Details in git history (f16be93, f15a1fb, 3f88bf6, f0ac439, e5f0603, 2a065bb, f1c0d48, 05952a6, c545dcd).

## Remaining tasks

### Next step (one at a time)

**Push apgi-lean** (the round-90 commits) and check its CI:

```powershell
git -C C:\Claude\Projects\apgi-lake push origin main
```

Then, on 2026-12-01, file Amendment 2 at osf.io/yk29g and give Claude the DOI.

### Author (Owner: Uxod)
**File Amendment 2** on 2026-12-01 at osf.io/yk29g; then give Claude the amendment DOI: the registry closes B-14, KC-OSF-TIER-1F and KC-OSF-TIER-H5, and updates R4, R8, R10, the Table 12/15 records and the A2.6 errata; the Thermodynamic Grounding draft then names Amendment 2 in its companion line.
**F56.** Confirm the restated reduced cusp of the Thermodynamic Grounding §2.2, U(x) = ¼x⁴ − ½S_t·x² + θ_t·x, or give the intended form.
**Membership (61a remainder).** Assign γ_M^θ and γ_A^θ (EQ-ALLO-R1: a declared reduced form of the core update, or an Extension) and λ_allo, τ_allo (the θ_slow baseline extension of the Glossary's "Allostatic meta-learning"; no SSOT §11 module names it).
**Review the two new drafts** (docs/apgi-v-1-2/APGI-Glossary.md, APGI-Thermodynamic-Grounding.md), above all the fixes beyond the round-89 change lists.
**Confirm round-88 answers.** A2-E36 … A2-E41, the F36 choice, the Supplementary mapping, the 10-file dispositions (update plan §6).
**O1.** Delete the stale APGI-November-2026 SSOT .docx if wanted (labelled, not removed).
**B-16 at release.** Tasks 23 (file names) and 25 (re-hash and re-source).
**B-07 / B-17.** Recruit the second reader and four reviewers; send the review packet.
**B-11 at release.** Tag v1.2 and mint the DOI; re-render the SSOT PDF from the current draft (cabc7939…): the PDF in ZENODO renders an older draft.
**B-13.** Fit r_max when data exist.

### Machine (next rounds)
**Multi-scale event rate (F53 follow-up).** Simulate the stimulus-free event rate in multi-scale mode at OP-V12 with the Level-1 reset and report it, as SSOT §9.5 requires.
**v1.2 drafts**, in the update plan §6 order: Figures (needs the core rerun), then Advances, Protocols and Protocols-JSON after B-14 is filed; Theoretical-Positioning; README and CHANGELOG at release.
**Cross-check Tables 5–11 and 19 against Tables 12 and 17** (numbers per code, pinned and read).
**References.** Register the record's reference list and compare it with APGI-References.bib.
**TC-21 remainder, 62b remainder, 70 remainder, 61b, TC-25** as before.

## Rating (1–100) against the SSOT

Three columns: round 89 as recorded → initial (round 89's tree re-rated: pushed, CI green; no new defect found in it before this round's reading) → final (this round, verified as stated above):
- Architecture 96 → 96 → 96: no new mechanism; a membership field on parameters.
- Mathematical correctness 97 → 97 → 97: F56 corrected in a draft (unconfirmed); no new proof.
- Specification coverage 99 → 99 → 99: TC-01 now passes; TC-21 partial, TC-25 not implemented.
- Implementation 95 → 95 → 95: no production change.
- Proof completeness 92 → 92 → 92: 214 theorems; open claims unchanged.
- Testing 98 → 98 → 98: the scan's blind spot is closed by a test, and TC-01 has an enforcing test; the blind spot itself shows the scan was weaker than its 0 suggested.
- Reproducibility 96 → 96 → 96: round 90 is local until pushed; no clean-clone run.
- Documentation 97 → 97 → 98: 12 of 20 deposit files drafted; the two new drafts correct eight retired forms the change lists had missed.
- Publication readiness 88 → 88 → 89: Amendment 2 content accepted, every record approved; nothing filed or tagged; blockers 12 of 18.
- **Overall 95 → 95 → 96.** A perfect specification score would still not be a claim of scientific truth (SSOT §31); the §32 gate records decisions, not truth.

---

## Routine after any registry edit

`verification\verify_all.ps1` runs all of it (if the parallel Lean build fails with "failed to read file … .olean", it rebuilds one module at a time, round 83) (SSOT tables, SSOT section index, release corpus, extraction, generate_lean, lake build, consistency, release manifest, traceability, approval list, recovery and production reports, both pytest runs, make_report) and writes .verify.log. Manually:

```powershell
cd C:\Claude\Projects\apgi-lake
# or: verification\verify_all.ps1 -Impl <apgi-implementation checkout at the pinned commit>
python verification\python\make_ssot_tables.py   # D10: SSOT registry-derived parts; re-pins SRC-SSOT-V12D
python verification\python\ssot_locators.py --write   # F26: section index for CI; lists any unresolved SSOT locator
python verification\python\release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write   # round 80: v1.1 deposit vs v1.2 drafts (TC-21); exit 1 while an uncited hit remains
python verification\python\extract_sources.py --corpus C:\Claude\Projects\Neuro-Brain\Neuro-Input --corpus C:\Claude\Projects\apgi-lake\docs\apgi-v-1-2 --write
python verification\python\generate_lean.py
lake build --wfail
python verification\python\check_consistency.py
python verification\python\make_release_manifest.py
python verification\python\make_traceability.py
python verification\python\make_approval_list.py   # 61a review list (docs/record-approval-list.md)
python verification\python\make_recovery_report.py   # TC-08d–g study, about 2.5 min
$env:APGI_IMPL_PATH = "C:\Claude\Projects\apgi-implementation"; python verification\python\production_report.py; Remove-Item Env:APGI_IMPL_PATH   # TC-10/TC-14 report (task 61b)
cd verification\python
$env:APGI_IMPL_PATH = "C:\Claude\Projects\apgi-implementation"   # main must contain the pinned commit
python -m pytest -q -rxs
Remove-Item Env:APGI_IMPL_PATH   # the validation module refuses to run with both packages on sys.path
$env:APGI_VALIDATION_PATH = "C:\Claude\Projects\apgi-validation"
python -m pytest -q -rxs test_production_validation.py
Remove-Item Env:APGI_VALIDATION_PATH
cd ..\..
git add -A
git commit
git push origin main
```

`generate_lean.py` hashes all thirteen registry files (now including blockers.json), so regenerate and rebuild after changing a production pin. If `test_production.py::test_production_run_report_is_current` fails, production or the pin changed: rerun production_report.py with APGI_IMPL_PATH at the pin and review the diff. If `test_recovery_pipeline.py::test_report_is_current` fails, the study design or code changed: rerun make_recovery_report.py and review the report diff (and GATE_EXPECTED if a gate outcome flips). If `check_consistency.py` reports `extraction_unverified`, `bridge_unverified`, `prediction_unverified` or `prediction_register_unverified`, a registry value, bridge record or prediction row changed without re-running extraction. If it reports `register_tier_conflict` or `register_code_unregistered`, Table 12 and Table 15 of the locked record disagree: that is an author item to acknowledge in known-conflicts.json, never something to fix by editing a verbatim cell. To find an evidence quote, run `python verification\python\find_quote.py SRC-ID "regex"`; to check one, run `python verification\python\find_quote.py SRC-ID --check "quote" PAGE`. A `declared_variant` divergence needs `module` and `model_form` fields, and the module must export that MODEL_FORM. New register tables go in hypotheses.json `registers` (table description with `columns`, rows with verbatim cells and page evidence; a page-split row as head and tail `cells`); extraction then verifies them with `verify_table`. New Lean theorems need an equation link in equations.json and a `#guard_msgs` axiom pin; `axiom_check` rejects any axiom outside [propext, Classical.choice, Quot.sound].

After editing a v1.2 draft, re-pin it in source-manifest.json (`test_v12_draft_pins_are_the_live_drafts` fails otherwise) and keep backups outside docs/apgi-v-1-2/ and the corpus: extraction finds pinned files by hash anywhere in the corpus, so a backup there can satisfy a stale pin. After a bibliography change, run `python verification\python\check_dois.py --bib C:\Claude\Projects\Neuro-Brain\APGI-References.bib --md docs\apgi-v-1-2 --write` (needs the network; Windows reaches Crossref, the VM does not).

After renumbering or restructuring the SSOT, run `ssot_locators.py`: it lists every registry or source locator that no longer names an existing section or no longer points at the section holding its record. Write SSOT references as `SSOT §n` (the resolver does not see a bare `§n`).

Before depositing a PDF of the SSOT, run `python verification\python\release_corpus.py --export FILE.pdf`; it fails on a rendering of an older draft (F30). When a v1.2 draft is added or edited, rerun `release_corpus.py --zenodo C:\Claude\Projects\ZENODO --write` (`test_release_corpus.py::test_report_is_current` fails otherwise). A new register table in hypotheses.json needs a rendering branch in make_traceability.py if its columns differ from Tables 12 and 13 (Table 16 has one). The prose of the record (round 85) uses columns heading, marker, label, text and is built by .scratch/r85/build_methods.py and build_general.py from the draft as it stood before the A2.6 errata; a correction of the locked text is an entry in hypotheses.json `errata` (bound by `check_consistency.py` erratum_unbound), never an edit of a record. The round-86 registers (Tables 1, 2, 4–11, 14, 18, 20–23 and the prose of the front matter, §1–§2 and the §5, §6 and Appendix D headings) are built by .scratch/r86/build_tables.py (`APGI_ONLY=1,2` for Tables 1 and 2) and build_front.py and merged by merge.py, merge12.py and merge_front.py; .scratch/r86/faults.py plants faults on the real text layer. A table whose caption closes a page, or whose end anchor opens a page, needs no special field: table_segments gives that page an empty segment. A prose passage (round 84) is a register with `shape` "prose", `header` "" and a start and an end anchor; its records must reproduce the passage between them, so take the end anchor from the next heading, which may open the following page (then `last_page` is that page).

To render the SSOT PDF (F35, round 81): pandoc is installed in the Cowork VM, not on Windows. In the VM, run `pandoc docs/apgi-v-1-2/APGI-Single-Source-of-Truth.md -f markdown -t html5 -s --metadata title="APGI Single Source of Truth — v1.2 working draft" --metadata subtitle="Rendered from the pinned Markdown · SSOT draft sha256 <hash>" -H <style block from the round-80 CSS> -o <html>`; then on Windows print it with `msedge --headless=new --no-pdf-header-footer --print-to-pdf=<pdf> file:///<html>` and check it with `release_corpus.py --export <pdf>`. Run `ssot_locators.py --write` first after an SSOT edit: `--export` checks against the committed section index, which records the draft hash.
