# Document hygiene and current development baselines

## Contents

1. Classify documents and findings
2. Detect with evidence
3. Produce and apply a bounded plan
4. Verify and regenerate
5. Tool usage and limits

## 1. Classify documents and findings

Before changing a document set, identify its actual current sources, approved decisions and intended reader. Assign each file a role:

For a short inline revision or a task with no supplied files, perform the applicable checks directly and deliver the requested text. Do not create a manifest, filesystem project or audit framework just to edit one paragraph. Use the CLI for existing file sets where repeatable detection is useful.

| Role | Contract |
|---|---|
| canonical | Own one domain of facts, such as mechanics, content or implementation. Resolve overlapping ownership explicitly. |
| entry | Keep the minimum context necessary to start work, plus accurate links and stage boundaries. Repeating a crucial constraint can be necessary. |
| summary | Present an intentionally shorter view. Verify it against the owning source; do not mistake its omissions for permission to change rules. |
| generated | Rebuild from named sources. A compiled design book intentionally contains the same text; audit its freshness instead of deleting those copies. |

Classify each finding as accidental exact repetition, near/paraphrased repetition, competing authority, stale history, necessary restatement, intentional generated copy or uncertain. Distinguish redundancy from conflict: similar paragraphs with different values, IDs, prerequisites, actors or stage boundaries need rule reconciliation, not string deduplication.

For a first-development handoff, remove obsolete game names, superseded designs, old release comparisons, discarded implementation routes, conversational revision debates and unsupported completion badges. State the selected current design directly. Preserve design rationale when it still explains a production choice, current technical version constraints, future save-migration policy and fictional history. Words such as “old house” or “previous cycle” in a story are not software-version residue.

Do not silently delete approved content, definitions, numeric assumptions, exceptions, fallback paths, asset rights or acceptance obligations. Preserve full project scope while separating current implementation stages from later work. Keep edit history and before/after evidence outside the bundle consumed by a first-time developer.

## 2. Detect with evidence

Read the actual files, then scan an explicit manifest. Do not scan a whole home directory or include unrelated projects. Record each finding's file, section, exact line/byte location, evidence, document role, authority owner, reason and proposed action. Absence of findings is not proof of semantic completeness.

Check at least:

- Exact repeated paragraphs within one section, between sections and between canonical books.
- Near copies with only names, wording, numeric values or exceptions changed; inspect the full surrounding rule.
- Repeated rules with competing owners or drifting values; keep one authoritative definition and accurate point-of-use references.
- Obsolete names/version notes, rejected options still written as requirements, abandoned toolchain instructions and stale “done/tested” claims.
- Duplicate tables, examples and state descriptions that would force independent maintenance. Prefer generated views from a single source when actually useful.
- Entry/summary/compiled copies: preserve their purpose, verify their facts and generation relationship, and remove only unnecessary detail.

The tool detects lexical candidates and literal obsolete terms. Semantic equivalence, contradictions, deliberate repetition and editorial value still require review. Inspect reported comparison limits; a bounded search may omit candidates. Preserve protected code, tables, numbered/list contracts, IDs, links, numeric rules and normative language unless an explicit semantic edit preserves their meaning and consumers.

## 3. Produce and apply a bounded plan

Use a ledger outside the developer bundle with one row per action: evidence, owning rule, KEEP / REMOVE / MERGE / REWRITE / REGENERATE, destination and required checks. A merged rule must preserve units, conditions, exceptions, producer/consumer relationships and failure recovery. Preserve the original text until the revised artifact is validated.

For exact safe prose duplicates, use the tool's reviewed plan and candidate output. Its automatic scope is deliberately narrow: identical raw-byte ordinary prose in the same file and same section, with a surviving witness. A different section, cross-book copy, near match, code block, numeric/ID-bearing rule or old-name mention is not an automatic deletion.

For semantic/history cleanup, edit the authoritative file with normal file-editing tools after reviewing evidence. Do not use global replacement to erase terms embedded in current IDs, dialogue or legitimate technical versions. If canon really conflicts and no authoritative decision resolves it, record that conflict rather than inventing approval. Resolve reversible wording and organization choices within the user's existing cleanup authorization; do not create a new approval checkpoint merely because a cleanup plan exists.

Review the candidate diff and verify its source preimage. When cleanup is authorized and checks pass, update the authoritative file in place, then regenerate dependents. The CLI writes candidate copies rather than silently overwriting sources; that is a technical safeguard, not an instruction to stop before finishing authorized edits.

## 4. Verify and regenerate

Before declaring cleanup complete:

1. Reconcile definitions, stable IDs, numerical tables/formulas, units, stage gates, state transitions, flags/evidence, inventory ownership, failure paths and acceptance tests. Check preserved counts against real table rows, not just a summary total.
2. Check links and references after moving/removing material. Keep mandatory constraints discoverable at their actual point of use; an isolated summary must still be usable.
3. Rebuild declared compiled/generated views from current sources. Never leave a stale full book alongside newly edited canonical books.
4. Re-run the lexical scan, applicable project audits and targeted semantic review. Record unresolved/manual-only candidates without pretending they were mechanically proven safe.
5. Have a fresh reader use the current-only entry to describe the first implementation task. Missing inputs, two competing authorities or unexplained IDs are handoff defects, not cured by shorter text.

Report what was removed/merged/rewritten, what repetition was intentionally retained, what checks ran and what remains uncertain. Do not optimize a word-count target or treat fewer pages as evidence of better design. Do not claim the hygiene tool validated game balance, runtime behavior or natural-language equivalence.

## 5. Tool usage and limits

Save the manifest and reports outside the developer-facing bundle if they contain historical names or source revision evidence. Example manifest:

```json
{
  "version": 1,
  "documents": [
    {"path": "GDD.md", "role": "canonical", "owner": "mechanics"},
    {"path": "CONTENT_BIBLE.md", "role": "canonical", "owner": "content"},
    {"path": "DEVELOPMENT_SPEC.md", "role": "canonical", "owner": "implementation"},
    {"path": "AI_ENTRY.md", "role": "entry", "owner": "handoff"},
    {"path": "FULL_DESIGN.md", "role": "generated", "owner": "compiled", "sources": ["GDD.md", "CONTENT_BIBLE.md", "DEVELOPMENT_SPEC.md"]}
  ],
  "obsolete_terms": ["a specifically identified obsolete title"],
  "min_chars": 80,
  "near_threshold": 0.92,
  "max_comparisons": 20000
}
```

```sh
python scripts/document_hygiene.py scan --root <document-root> --manifest <manifest.json> --report <report.json>
python scripts/document_hygiene.py plan --root <document-root> --manifest <manifest.json> --report <report.json> --ids <reviewed-finding-ids> --output <plan.json>
python scripts/document_hygiene.py apply --root <document-root> --manifest <manifest.json> --plan <plan.json> --output-dir <fresh-candidate-directory>
```

Use exact CLI help for ID argument syntax. Scan is read-only. A report finding is a review request, not a deletion order. Source/manifest hashes and revalidated block eligibility reject stale or forged plans; candidate creation refuses existing output destinations and source overlap. Preserve UTF-8/BOM/line endings outside approved removal ranges. Semantic rewrites and generated-book rebuilding remain agent tasks guided by this reference, not a claim of arbitrary automatic rewriting.

Manifest and output paths are relative to the selected root; all outputs must stay within it. Create report/plan parent directories first and select fresh output names. The tool refuses existing destinations. A successful scan can still contain findings or coverage gaps: inspect the report, not only the process exit status.

Exact matching and literal-history scanning cover all declared documents at their applicable roles. Near matching compares one witness per exact-byte group, caps normalized paragraphs at 800 characters, respects the manifest pair limit and caps full-match character-product work at 20,000,000. Reports enumerate skipped long-block ranges and rejected/skipped pair counts; `limits.near_complete=false` requires targeted manual inspection or a narrower subsequent scan. Raising the pair limit does not remove the paragraph/work safeguards. Unclosed fences, raw code HTML and unmatched leading frontmatter separators produce manual coverage warnings. The parser is conservative Markdown handling, not a complete Markdown validator. Bracket references and code-like text are protected from automatic deletion.
