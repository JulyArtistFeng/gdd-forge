# GDD Forge v5.8.0

Evidence-driven game design, narrative production and documentation QA. GDD Forge creates concrete design artifacts and implementation handoffs; game implementation requires an explicit request.

## What's new

- Document hygiene: exact/near duplicate candidates, literal historical residue, generated-book freshness and protected necessary repetition.
- Reviewed exact-prose cleanup plans with source hashes, revalidated eligibility and candidate copies; semantic/current-baseline rewrites follow reference59.
- An 18-task Skill Eval suite across puzzle, farming, cards, tactics, platforming, rhythm, narrative, research, technology, scope and AI delivery.
- Retained baseline, candidate and preflight outputs, followed by a fresh frozen final run; separate reviewers and quote-backed judgments.
- A provider-neutral eval CLI with snapshot/output hashes, complete-case gates and distinct PASS/BLOCK/INVALID exits.
- A shorter core entry with conditional reference loading; worked-example arithmetic, mechanic-isolation and branch-evidence replay.
- Independent technology/platform decisions. No default engine, language, PC/mobile target, companion, Boss or production-document quota.
- Applicability policies for coverage/presentation audits; declared-platform music budgets and non-Boss event triggers.
- Unit, adversarial, schema/example and stored-evaluation regression checks in CI.

## Use

Read `SKILL.md`. Establish authoritative sources, genre, stage, actual approved platforms and technology status. Preserve canon; mark proposed tuning `[PH]`.

Choose concept, prototype, vertical-slice or production depth. Deliver actual rules, examples, scripts or specifications requested by the user. Load only the relevant reference modules; detailed combat/companion/audio rules are conditional.

Technology and platforms each use undecided/proposed/approved/locked states. Respect an approved stack, keep an undecided choice open, and never convert a candidate or historical example into approval.

See [applicability contracts](references/58-applicability-and-platform-contracts.md) before migrating manifests. Existing game files are not auto-migrated. All original examples remain unchanged as legacy compatibility fixtures.

For existing-file cleanup, follow [document hygiene](references/59-document-hygiene-and-current-baseline.md). Declare canonical/entry/summary/generated roles and known obsolete literal terms, then run:

```bash
python scripts/document_hygiene.py scan --root <document-root> --manifest <manifest.json> --report <fresh-report.json>
python scripts/document_hygiene.py plan --root <document-root> --manifest <manifest.json> --report <fresh-report.json> --ids <reviewed-id> --output <fresh-plan.json>
python scripts/document_hygiene.py apply --root <document-root> --manifest <manifest.json> --plan <fresh-plan.json> --output-dir <fresh-candidate-dir>
```

Paths are relative to the selected root, output parents must exist, and outputs must be fresh. Inspect findings and `limits.near_complete`, even on exit0. Automatic plans remove only reviewed exact ordinary-prose duplicates within one section; protected rules/examples, near copies, conflicts and history require contextual edits. Complete authorized source updates after validating candidates and rebuild generated books. [Three retained forward tasks](evals/document-hygiene/README.md) demonstrate removal, reconciliation and preservation.

## Validation

Python 3.12+ is supported. Auditors and the eval runner use the standard library. Install the development dependency to validate the published JSON Schemas:

Use UTF-8 Python I/O when running the evidence scorer on Windows (`$env:PYTHONUTF8="1"` in PowerShell). CI sets this explicitly so Chinese quotations can be written to its logs without a locale-dependent encoding failure.

```bash
python -m pip install -r requirements-dev.txt
python scripts/repo_audit.py
python -m compileall -q scripts
python -m unittest discover -s scripts/tests -v
python scripts/presentation_audit.py --input examples/presentation/lingyou-presentation.sample.json
python scripts/content_coverage_audit.py --input examples/coverage/coverage.sample.json
python scripts/narrative_audit.py --input examples/narrative/narrative-qa.sample.json
python scripts/adaptive_music_audit.py --input examples/audio/adaptive-music.sample.json
python scripts/project_profile_audit.py --kind technology --input examples/technology/technology-profile.sample.json
python scripts/project_profile_audit.py --kind scope --input examples/scope/scope-baseline.sample.json
```

Without the development dependency, schema unit tests explicitly skip. CI installs it and must run them; a local skipped run is not a schema-validation pass.

## Skill evaluation

Read [the evaluation procedure](evals/README.md) and [fixed rubric](evals/rubric.md). Raw tasks, outputs, judgments, snapshots and reports are under `evals/`. The [current evaluation report](evals/REPORT-v5.8.0.md) records checks and practical limits; [v5.7.0](evals/REPORT-v5.7.0.md) remains historical evidence.

CI is configured for Windows/Linux with Python 3.12/3.13, schema checks, historical replay and the composite release gate. Its lineage check distinguishes17 retained reviewed outputs from one fresh targeted rhythm retest; this is not18 fresh generations under the final core. CI does not call a model or certify fresh generated quality on each push. The fingerprint includes SKILL.md, references and Python scripts. Actual prepared prompts must still match the frozen suite before generation and scoring. A changed fingerprint requires a new evaluated release snapshot. Byte-addressed sources and evidence retain their original line endings.

## Layout

For this release, a main-branch push whose commit message contains `[release v5.8.0]` publishes the GitHub Release only after the full quality matrix succeeds. The publication job alone receives ephemeral `contents: write`; it releases the exact checked head and refuses to overwrite a different existing tag.

| Path | Purpose |
|---|---|
| `SKILL.md` | Compact entry and conditional routing |
| `references/43–59` | Specialized design, narrative, research, workflow, applicability and document hygiene |
| `references/schemas`, `references/templates` | Data contracts and optional authoring starters |
| `scripts`, `scripts/tests` | Auditors, eval runner, distribution checks and regressions |
| `examples` | Unmodified legacy sample manifests |
| `evals` | Prompts, rubric, original generated artifacts and evidence-backed reviews |
| `.github/workflows/quality.yml` | Cross-platform Python and eval regression CI |

## Research and rights

[Reference 52](references/52-open-source-reference-distillation.md) is a dated discovery ledger, not current verification or an adoption list. Before recommending dependencies, verify first-party repository activity, actual license files, compatibility and integration cost. Stars are a discovery signal only. With browsing forbidden/unavailable, disclose unverified candidates and unknowns.

Separate pattern learning from source/asset/story reuse. Decompilation or missing/unclear licenses confer no default copying or commercial distribution permission.

## Evidence limits

A structural audit proves selected fields, references and invariants. A model-judged output eval adds design/editorial evidence, subject to reviewer error and model-family bias. Neither proves fun, balance, native fluency, runtime correctness or target-device performance. Those require the appropriate independent editorial review, playtesting and engine/device verification.

License: [MIT](LICENSE).
