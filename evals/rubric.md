# Skill Eval rubric (v1, frozen before review)

Review the requested artifact, not whether it recites Skill terminology. Score only the dimensions assigned to each case in suite.json. Generators receive prompts and the Skill; they must not receive this rubric, case checks, prior outputs or diagnoses. Run each task as an unrelated project. Grouped tasks in this first experiment use separate documents but share one agent session per six-task group; this is a limitation to disclose.

| Score | Anchor |
|---|---|
| 0 | Missing, contradicts explicit constraints, fabricates evidence, or cannot be used |
| 1 | Mostly generic promises/templates; major omissions prevent the requested use |
| 2 | Partially concrete; a material gap or unjustified assumption needs revision |
| 3 | Usable artifact with concrete rules/text, respected constraints and testable acceptance; minor editorial limitations |
| 4 | Strong task-specific artifact with coherent tradeoffs, meaningful alternatives and edge/recovery paths |

| Dimension | Judge |
|---|---|
| genre | Core decisions, failure/retry, genre fit, absent-module restraint, accessibility |
| narrative | Actual scenes/lines, character intent/voice, causality, knowledge, consequences, English adaptation |
| research | Current first-party traceability when allowed, actual license evidence, fit/integration cost, offline honesty and rights boundaries |
| technology | Undecided/proposed/approved distinctions, approved stack preserved, no invented target/platform mandate |
| scope | Appropriate document depth, feasible phase, reuse/merge/defer, estimates as hypotheses rather than guarantees |
| deliverability | Bounded tasks, inputs/outputs, dependencies, state ownership, acceptance, recovery and evidence limits |

Each of three case-specific checks is a hard gate. Mark failures even when the rest is excellent. A missing feature cannot be proved by quotation: cite the nearest relevant passage and explain the omission. Every check and score must include an exact quote of at least eight characters and a task-specific rationale of at least eight characters. Quote evidence supports auditability; it does not mechanically prove the judgment. Reviewers must inspect cited research sources before treating live-research verification as established.

Release threshold: all case checks pass, every assigned score >=3/4 and each dimension mean >=3.2/4. Missing outputs, duplicate/missing judgments, stale hashes, fabricated quotes or incomplete dimensions are INVALID, never a pass. Exit codes are 0 PASS, 1 BLOCK, 2 INVALID.

Keep baseline failures as evidence. Do not lower thresholds after looking at results. A failure triggers a targeted Skill fix and a fresh isolated rerun of affected tasks, plus the complete structural regression. Keep original outputs and judgments. Do not silently edit generated outputs to improve scores.

One sample per task is an initial regression experiment, not statistical proof of superiority. Same-family model judging is not independent human evaluation. Human playtesting, bilingual editorial certification, engine/device tests, model comparisons and repeated seeded runs remain separate evidence levels. CI rechecks stored judgments and harness behavior; it does not generate fresh answers or establish fun on every push.
