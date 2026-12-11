# Document-hygiene forward tasks

Three prospective, separate generator sessions received the Skill/reference59, original request and raw input files. They did not receive expected outputs, tests, other fixtures or reviews. `cases/*/before` retains each request, manifest and original documents; `after` retains the actual edited sources. Execution logs and ledgers stay outside each developer bundle. One separate fresh reviewer read all three before/after sets and requests without generator ledgers, tests or expected answers.

| Case | Requested behavior | Actual result |
|---|---|---|
| clean | Remove accidental prose and obsolete history; preserve current rules and two independent JSON examples | Actual source edits and regenerated full book; independent PASS |
| conflict | Reconcile drift using explicit GDD numeric authority; preserve fictional history and future migration | SPEC6→8; current entry/book synchronized; independent PASS |
| necessary | Preserve independently usable contracts, tables, code and current compilation | All developer files byte-identical; independent PASS |

Generator sessions: `/root/hygiene_use_clean`, `/root/hygiene_use_conflict`, `/root/hygiene_use_necessary`. Independent output reviewer: `/root/hygiene_output_review`. Independent code reviewer: `/root/hygiene_code_review`; implementation: `/root/hygiene_tool`. All used inherited model settings, without selectable model/seed records. These are same-family model judgments and three representative tasks, not a broad benchmark or independent human certification.

Initial forward execution used tool1.0.0. Separate adversarial review then reproduced shortcut-link/HTML deletion and incomplete parser-coverage reporting; tool1.1.0 fixes and focused regressions were completed before the release freeze. The unchanged raw before/after artifacts were rescanned with final1.1.0; those six reports are explicitly named `final-tool-*`. This is mechanical replay of actual artifacts, not a claim of a second model cleanup run. The 18 unrelated design tasks separately rerun against the complete frozen v5.8.0 source.

`artifact-hashes.json` binds retained original evidence bytes. `python evals/document-hygiene/replay.py` checks them and reproduces all six final-tool reports. The replay does not rerun model generation or prove semantic equivalence. Initial command-path/parent-directory mistakes and their corrections remain in execution ledgers. No game runtime, device, human playtest or native review was performed.
