# GDD Forge v5.7.0 evaluation and release record

Date: 2026-12-11. Scope: design/documentation Skill quality and infrastructure; no game implementation or device-performance claim.

## Result

The frozen final run passes all 54 case-specific checks across 18 tasks. Every assigned dimension score is at least3/4 and every dimension mean exceeds the predeclared3.2/4 gate. This is a useful stopping point for this iteration, not evidence of universal game-design superiority.

| Dimension | Baseline | Initial candidate | Interrupted preflight | Frozen final |
|---|---:|---:|---:|---:|
| Genre |3.833|3.667|3.833|3.833|
| Narrative |3.000|2.667|4.000|3.667|
| Research |4.000|4.000|4.000|4.000|
| Technology |4.000|4.000|3.500|4.000|
| Scope |3.800|3.900|3.800|3.800|
| Deliverability |3.400|3.700|3.800|3.900|
| Release gate |BLOCK|BLOCK|BLOCK|PASS|

Baseline and candidate reports are retained, including the candidate's regressions. A shorter core alone did not improve all outputs. The final run is mixed across dimensions; no statistical significance or across-the-board improvement is asserted.

## Observed failures and changes

- Baseline localization scored below3 for English adaptation. Retained raw output/review shows the associated task-level evidence.
- Initial candidate platform geometry allowed a simpler action to bypass the intended mechanic; its antagonist branches also failed evidence continuity. The core now requires arithmetic, mechanic-isolation counterexamples and replay from actual branch-produced evidence.
- Preflight guard handoff left a hearing-only clue without consumption/expiry: the guard could stay Alert without further input. The core now requires finite no-input exits for temporary clues, requests and queued effects. The final independent review still records minor search-priority ambiguity rather than awarding perfection.
- Audit review reproduced custom-tier priority bypass, hidden supplied references, disabled-empty schema disagreement, malformed-field crashes, null platform decisions and incorrect console-budget counts. Focused negative regressions cover the fixes.
- An altered prepared prompt could previously generate/score against the original suite. Generation and scoring now bind actual prompt files to the frozen suite. Snapshot verification includes Python scripts as well as core/references. Byte-addressed source/evidence files are protected from Git newline conversion.

The retained final limitations include cards whose sample defended routes converge, a capacity estimate not fully allocated to the six-week window, and incomplete bilingual presentation of a diagnosis choice's eventual cost. Their scores are3, not hidden or rewritten outputs.

## Procedure and provenance

The suite and rubric were fixed before tuning/review. Each variant uses the same18 task requests and assigned dimensions. Generators read prompt-only files, the selected Skill and relevant references; reviewers read raw outputs, suite and rubric without the generator's reasoning or the author's preferred diagnosis. Exact output-byte hashes and quotations are checked mechanically; reasons and scores remain reviewer judgments.

- `runs/baseline`: retained text snapshot of upstream main `2bcf2635df63af3da2d320161318c18767fc1b08`.
- `runs/candidate`: retained shortened-core experiment, with its original core in `snapshots/candidate-core.md`.
- `runs/release`: diagnostic preflight. Two technology artifacts were inherited from the earlier workspace session, so their original isolation is not independently established here. Six new generator sessions produced the other16 artifacts in groups of2–3, with interruption/resumption. Source files changed on disk after the last generators had read them; those generators explicitly reported using only their earlier read. This is not presented as a clean immutable experiment.
- `runs/final`: sources/scripts frozen prospectively. Three fresh generator sessions each handled six unrelated projects; three other fresh reviewer sessions each handled six raw artifacts. All18 outputs were regenerated. Session names and file ownership are retained in `provenance.json`.

The earlier baseline/candidate session controls are inherited records, not newly reconstructed execution traces. Their manifests were assembled after generation from frozen copies. Preflight/final manifests existed before their new outputs. Source reconstruction can differ in trailing newlines from upstream; exact evaluation bytes, not an asserted byte-identical upstream checkout, are pinned.

All current sessions inherited the parent model configuration. No distinct model or random seed was selected/recorded. Review is from the same model family, not an independent human panel. Grouping six tasks per session limits independence. There are no repeated seeded runs, held-out tasks, cross-model comparisons, native-language certification or human playtest results.

## Validation

Local Windows/Python3.12:95 tests run,85 passed and10 Schema tests explicitly skipped because `jsonschema` is unavailable in the local interpreter. The dependency install was blocked by local network access. Compilation, Skill frontmatter validation, all six sample audits, original historical report replay and final snapshot verification succeeded. Existing sample warnings remain disclosed by their auditors.

The CI workflow installs the pinned Schema dependency and requires its import, then runs tests/audits and final gate/snapshot checks on Windows/Linux with Python3.12/3.13. A local skipped run is not called a Schema pass. The external CI result is checked separately before treating distribution validation as complete.

CI replays stored model evidence; it does not call a model or establish fresh generated quality on each push. Human experience, balance, real engine execution and target-device performance still need their own tests.

## Reproduce

```sh
python -m pip install -r requirements-dev.txt
python scripts/repo_audit.py
python -m unittest discover -s scripts/tests -v
python scripts/skill_eval.py verify --run evals/runs/baseline --judgments evals/runs/baseline/judgments.json --expected evals/runs/baseline/report.json
python scripts/skill_eval.py verify --run evals/runs/candidate --judgments evals/runs/candidate/judgments.json --expected evals/runs/candidate/report.json
python scripts/skill_eval.py verify --run evals/runs/release --judgments evals/runs/release/judgments.json --expected evals/runs/release/report.json
python scripts/skill_eval.py score --run evals/runs/final --judgments evals/runs/final/judgments.json --report .eval-work/final-replay.json
python scripts/skill_eval.py verify --run evals/runs/final --judgments evals/runs/final/judgments.json --expected evals/runs/final/report.json --skill-root .
```

`verify` reproduces a legitimate historical BLOCK and exits0; the final `score` step separately requires a release PASS. Missing data, stale hashes or fabricated quotations are INVALID, not a pass.
