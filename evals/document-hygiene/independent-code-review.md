# Independent document_hygiene code review

Reviewed `scripts/document_hygiene.py`, its current tests, and reference 59 only. No forward fixtures, evaluation outputs, or other reviews were read. No repository sources were changed.

Validation: `E:\Ai_all_project\ai_environment\python-tjqsl\python.exe -m unittest scripts.tests.test_document_hygiene -q` passed 21 tests, with the symlink test skipped by host permissions.

## Reproduction setup

Run the following in the repository, using the specified Python executable. Each case uses a temporary directory and leaves the repository unchanged:

```python
from pathlib import Path
import tempfile
from scripts import document_hygiene as dh

P = ('The wandering traveler follows the quiet river toward the old woodland. '
     'Soft light and distant birds make the journey feel peaceful and inviting.')

def check(text):
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary).resolve()
        (root / 'source.md').write_bytes(text.encode())
        config = {
            'version': 1,
            'documents': [{'path': 'source.md', 'role': 'canonical', 'owner': 'story'}],
            'obsolete_terms': [], 'min_chars': 80,
            'near_threshold': .92, 'max_comparisons': 20000,
        }
        (root / 'manifest.json').write_bytes(dh.encoded(config))
        report = dh.scan(root, 'manifest.json')
        ids = [f['id'] for f in report['findings'] if f['eligible']]
        print([(f['kind'], f['eligible']) for f in report['findings']])
        if ids:
            plan = dh.plan(root, 'manifest.json', report, ids)
            dh.apply(root, 'manifest.json', plan, 'candidate')
            candidate = (root / 'candidate/source.md').read_bytes()
            print('paragraph copies after apply:', candidate.count(P.encode()))
```

## Confirmed findings

### P2: Shortcut reference links become eligible prose removals

Location: `scripts/document_hygiene.py:135`.

Reproduce:

```python
check(f'# Journey\n\n{P} See [travel].\n\n{P} See [travel].\n\n[travel]: guide.md\n')
```

Observed: one `('exact_duplicate', True)` finding; planning and application succeed; candidate has one paragraph copy. The reference definition is protected, but the two paragraphs containing valid Markdown shortcut reference links are unprotected because the regex requires a following `(` or `[`. Shortcut image references have the same omission.

Expected: link-bearing paragraphs remain manual-only, as reference 59 explicitly protects links and limits automatic removal to ordinary prose. Include shortcut references in conservative protection, or resolve reference definitions before declaring these paragraphs eligible.

### P2: HTML preformatted/code blocks lose their content

Location: `scripts/document_hygiene.py:173-194`.

Reproduce:

```python
check(f'# Journey\n\n<pre>\n\n{P}\n\n{P}\n\n</pre>\n')
```

Observed: one `('exact_duplicate', True)` finding; planning and application succeed; candidate removes the second occurrence inside `<pre>`. Only the tag paragraphs are protected. The parser tracks fenced code but does not track HTML blocks, whose content remains part of the block across blank lines.

Expected: preserve all preformatted/code block contents; do not offer their inner paragraphs as automatic ordinary-prose deletions. Track HTML block context or conservatively exclude it.

### P2: A valid leading thematic break hides the entire document without a coverage warning

Location: `scripts/document_hygiene.py:151-172`.

Reproduce:

```python
check(f'---\n\n{P}\n\n{P}\n')
```

Observed: `findings == []`; `limits.truncated == False`. The first `---` is treated as frontmatter without checking for a closing delimiter, so all remaining text is ignored. This is valid Markdown beginning with a thematic break and contains an obvious exact duplicate.

Expected: do not silently exclude the remainder of an ordinary Markdown file; require a well-formed frontmatter region or report an explicit excluded/unparsed region and incomplete scan coverage.

## Additional reproduced robustness observations

- `read_json()` / CLI error handling: a manifest containing `'{"version":' + '1'*5000 + '}'` raises an uncaught Python `ValueError` for the integer-digit limit instead of returning CLI status 2. Existing malformed-input tests do not cover JSON loader errors outside `JSONDecodeError`.
- The near-comparison budget does not bound work per comparison. The actual `SequenceMatcher(..., autojunk=False)` call took 0.379s / 1.545s / 6.693s / 27.980s for two unequal repetitive paragraphs of 2k / 4k / 8k / 16k characters respectively. Inputs were `'a'*N` and `'a'*(N-1)+'b'`. This is quadratic behavior despite a one-comparison budget; avoid describing the pair budget as a general performance bound. A character/work budget or length-aware algorithm would address adversarial long paragraphs.

No stale-plan, tampered-plan, or ordinary path/write-escape bypass was found during this review. These are bounded negative findings, not a security proof.

## Follow-up retest of version 1.1.0

Independently reran the three original inputs above against the current script. No forward fixtures or other review artifacts were inspected.

| Original reproduction | Current observed result | Status |
|---|---|---|
| Shortcut reference link paragraphs | One `exact_duplicate`, now `eligible=False` with `required_repetition_or_protected_manual_review`; no automatic candidate edit offered. | Fixed |
| Duplicate content inside HTML `<pre>` | No prose duplicate candidates produced for the block contents. | Fixed |
| Leading `---` without a matching delimiter | Duplicate body is scanned and produces one eligible exact finding, plus a noneligible `syntax_coverage_warning` with reason `unclosed_frontmatter_separator_body_scanned_as_markdown`. Plan/apply succeeds for the ordinary prose and leaves the thematic break intact. | Fixed |

Near-performance checks now show bounded full matching and explicit incomplete-coverage reporting:

- Original long-input shape, two unequal 16k repetitive paragraphs: scan completed in 0.0061s; zero full comparisons; both blocks listed in `near_skipped_large_blocks`; `near_complete=False`. This removes the previous ~28-second single-comparison behavior while reporting the exclusion.
- Work-budget exercise: 60 distinct paragraphs, each constructed as `'a'*790 + str(i).zfill(10)` for `i` from 0 through 59, with default `max_comparisons=20000`. Scan completed in 2.0517s. It visited 1,770 possible pairs, performed 31 full comparisons with `full_match_work=19840000` (below `max_full_match_work=20000000`), reported 1,739 `work_budget_skipped_pairs`, and set `near_complete=False`.

The current dedicated test suite passes 29 tests with one host-permission symlink skip. During this rerun, the integer-loader fix also landed: its new test confirms the 5,000-digit JSON integer is handled as a CLI error rather than an uncaught traceback.

No remaining material issue was found within this targeted retest of the three original bugs and near-comparison boundedness. This follow-up supersedes those original open findings; it does not claim broader semantic validation.
