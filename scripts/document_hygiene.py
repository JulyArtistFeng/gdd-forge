#!/usr/bin/env python3
"""Conservative, portable prose audit; reviewed plans create candidate copies only.

Python 3.12+, standard library. Near matches are lexical heuristics, never semantic
proof. Byte ranges are half-open; line ranges are one-based and inclusive.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
import sys

VERSION = "1.1.0"
# Fixed, reported resource limits keep adversarial repetitive prose bounded.
NEAR_MAX_CHARS = 800
NEAR_MAX_MATCH_WORK = 20_000_000


class HygieneError(ValueError):
    """Invalid input or an unsafe requested operation."""


def digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def encoded(value) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise HygieneError(f"duplicate JSON field: {key}")
        result[key] = value
    return result


def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=_object,
                          parse_constant=lambda x: (_ for _ in ()).throw(HygieneError(f"invalid JSON constant: {x}")))
    except HygieneError:
        raise
    except (OSError, UnicodeError, ValueError) as exc:
        raise HygieneError(f"cannot read JSON {path}: {exc}") from exc


def root_path(value) -> Path:
    path = Path(value).resolve(strict=True)
    if not path.is_dir():
        raise HygieneError("root must be an existing directory")
    return path


def relative(value: str) -> str:
    if type(value) is not str or not value or "\x00" in value:
        raise HygieneError("path must be a nonempty relative string")
    win = PureWindowsPath(value)
    value = value.replace("\\", "/")
    if win.drive or win.root or value.startswith("/") or any(p in ("", ".", "..") for p in value.split("/")):
        raise HygieneError(f"unsafe relative path: {value!r}")
    # Colon also rejects Windows alternate data streams on every host.
    if any(":" in p or p.endswith((".", " ")) for p in value.split("/")):
        raise HygieneError(f"nonportable path: {value!r}")
    return value


def contained(root: Path, value, *, cli=False) -> Path:
    if cli and Path(value).is_absolute():
        path = Path(value)
    else:
        path = root / relative(str(value))
    resolved = path.resolve()
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise HygieneError(f"path escapes root: {value}") from exc
    return resolved


def load_manifest(root: Path, manifest):
    path = contained(root, manifest, cli=True)
    raw = path.read_bytes()
    data = read_json(path)
    fields = {"version", "documents", "obsolete_terms", "min_chars", "near_threshold", "max_comparisons"}
    if type(data) is not dict or set(data) != fields:
        raise HygieneError("manifest requires exactly: " + ", ".join(sorted(fields)))
    if type(data["version"]) is not int or data["version"] != 1:
        raise HygieneError("manifest version must be integer 1")
    if type(data["min_chars"]) is not int or data["min_chars"] < 1:
        raise HygieneError("min_chars must be a positive integer")
    if type(data["max_comparisons"]) is not int or data["max_comparisons"] < 0:
        raise HygieneError("max_comparisons must be a nonnegative integer")
    if type(data["near_threshold"]) not in (int, float) or not 0 < data["near_threshold"] <= 1:
        raise HygieneError("near_threshold must be a number in (0, 1]")
    if type(data["obsolete_terms"]) is not list or any(type(x) is not str or not x for x in data["obsolete_terms"]):
        raise HygieneError("obsolete_terms must be nonempty literal strings")
    if type(data["documents"]) is not list or not data["documents"]:
        raise HygieneError("documents must be a nonempty list")
    seen = set()
    paths = set()
    for row in data["documents"]:
        if type(row) is not dict or row.get("role") not in ("canonical", "entry", "summary", "generated"):
            raise HygieneError("invalid document role or object")
        required = {"path", "role", "owner"} | ({"sources"} if row["role"] == "generated" else set())
        if set(row) != required or type(row["owner"]) is not str or not row["owner"].strip():
            raise HygieneError("document fields or owner invalid")
        row["path"] = relative(row["path"])
        target = contained(root, row["path"])
        if row["path"].casefold() in seen or target in paths or target == path or not target.is_file():
            raise HygieneError(f"duplicate, missing, or manifest document: {row['path']}")
        seen.add(row["path"].casefold())
        paths.add(target)
        if row["role"] == "generated":
            if type(row["sources"]) is not list or not row["sources"] or any(type(x) is not str for x in row["sources"]):
                raise HygieneError("generated sources must be a nonempty path list")
            row["sources"] = [relative(x) for x in row["sources"]]
            if len(set(row["sources"])) != len(row["sources"]):
                raise HygieneError("duplicate generated source")
    by_path = {row["path"]: row for row in data["documents"]}
    for row in data["documents"]:
        for source in row.get("sources", []):
            contained(root, source)
            if source not in by_path or by_path[source]["role"] == "generated":
                raise HygieneError("generated source must name a declared nongenerated document")
    return path, data, digest(raw)


def protection(text):
    reasons = []
    checks = {
        "markdown_structure": r"(?m)^(?: {4}|\t)|^\s*(?:[>*+\-]\s|\d+[.)]\s|\||#{1,6}\s|(?:=+|-+)\s*$)|\|",
        "inline_code_or_link": r"`|[\[\]]|(?:https?://)",
        "number_or_identifier": r"\d|\b[A-Z][A-Z_\-]{1,}\b|\b\w+[-_./:\\]\w+\b|\b[a-z]+(?:[A-Z][a-zA-Z]*)+\b|[{}<>]",
        "normative_contract": r"\b(?:must|shall|should|shallnot|mustnot|cannot|required|never|forbidden|prohibited)\b|必须|不得|应当|禁止|严禁|不可|不能",
    }
    for name, pattern in checks.items():
        if re.search(pattern, text, re.IGNORECASE if name == "normative_contract" else 0):
            reasons.append(name)
    return reasons


def paragraphs(raw: bytes, path: str, warnings=None):
    # UTF-8 only; rejecting unsupported encodings is safer than lossy editing.
    raw.decode("utf-8-sig")
    lines = raw.splitlines(keepends=True)
    result, pending = [], []
    offset, section, title, fence, html = 0, 0, "(preamble)", None, None
    starts_frontmatter = bool(lines and lines[0].decode("utf-8-sig").strip() == "---")
    frontmatter = starts_frontmatter and any(line.decode("utf-8-sig").strip() == "---" for line in lines[1:])

    def warn(reason, start_line, start_byte):
        if warnings is not None:
            warnings.append({"path": path, "reason": reason, "line_start": start_line,
                             "line_end": len(lines), "byte_start": start_byte,
                             "byte_end": len(raw), "eligible": False})

    if starts_frontmatter and not frontmatter:
        warn("unclosed_frontmatter_separator_body_scanned_as_markdown", 1, 0)

    def flush():
        if not pending:
            return
        start, first, _ = pending[0]
        end, last, tail = pending[-1]
        chunk = b"".join(item[2] for item in pending)
        text = chunk.decode("utf-8-sig").strip()
        result.append({"path": path, "section": title, "section_index": section,
                       "line_start": first, "line_end": last, "byte_start": start,
                       "byte_end": end + len(tail), "sha256": digest(chunk),
                       "text": text, "protected": protection(chunk.decode("utf-8-sig"))})
        pending.clear()

    for lineno, line in enumerate(lines, 1):
        text = line.decode("utf-8-sig").rstrip("\r\n")
        if frontmatter:
            if lineno > 1 and text.strip() == "---":
                frontmatter = False
            offset += len(line)
            continue
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", text)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            offset += len(line)
            continue
        if html:
            if re.search(r"</" + html[0] + r"\s*>", text, re.IGNORECASE):
                html = None
            offset += len(line)
            continue
        html_start = re.search(r"<(pre|code|script|style)(?=[\s>]|$)", text, re.IGNORECASE)
        if marker:
            flush()
            fence = (marker[1][0], len(marker[1]), lineno, offset)
        elif html_start:
            flush()
            tag = html_start[1].lower()
            if not re.search(r"</" + tag + r"\s*>", text[html_start.end():], re.IGNORECASE):
                html = (tag, lineno, offset)
        elif re.match(r"^\s{0,3}#{1,6}(?:\s|$)", text):
            flush()
            section += 1
            title = text.strip()
        elif pending and re.match(r"^ {0,3}(?:=+|-+)\s*$", text):
            # A setext heading starts a new section; its title is not prose.
            title = b"".join(item[2] for item in pending).decode("utf-8-sig").strip()
            pending.clear()
            section += 1
        elif not text.strip():
            flush()
        else:
            pending.append((offset, lineno, line))
        offset += len(line)
    flush()
    if fence:
        warn("unclosed_fenced_code_excluded_through_end_of_file", fence[2], fence[3])
    if html:
        warn("unclosed_raw_html_" + html[0] + "_excluded_through_end_of_file", html[1], html[2])
    return result


def evidence(paragraph):
    return {key: value for key, value in paragraph.items() if key != "protected"} | {"protected": paragraph["protected"]}


def body(raw):
    text = raw.decode("utf-8-sig").replace("\r\n", "\n")
    if text.startswith("---\n"):
        match = re.match(r"\A---\n.*?\n---(?:\n|$)", text, re.DOTALL)
        if match:
            text = text[match.end():]
    return text.strip()


def scan(root, manifest):
    root = root_path(root)
    manifest_path, config, manifest_hash = load_manifest(root, manifest)
    raws = {row["path"]: contained(root, row["path"]).read_bytes() for row in config["documents"]}
    findings, candidates = [], []

    def add(kind, **values):
        finding = {"kind": kind, **values}
        finding["id"] = kind + "-" + digest(encoded(finding))[:20]
        findings.append(finding)

    for row in sorted(config["documents"], key=lambda r: r["path"]):
        path, role = row["path"], row["role"]
        raw = raws[path]
        text = raw.decode("utf-8-sig")
        coverage_warnings = []
        parsed = paragraphs(raw, path, coverage_warnings)
        for warning in coverage_warnings:
            add("syntax_coverage_warning", **warning)
        for term in sorted(set(config["obsolete_terms"])):
            start = 0
            while (index := text.find(term, start)) >= 0:
                prefix = text[:index]
                byte_start = (3 if raw.startswith(b"\xef\xbb\xbf") else 0) + len(prefix.encode("utf-8"))
                add("obsolete_literal", path=path, term=term, eligible=False,
                    line_start=prefix.count("\n") + 1, byte_start=byte_start,
                    byte_end=byte_start + len(term.encode("utf-8")), evidence=term)
                start = index + len(term)
        if role == "generated":
            compiled = body(raw)
            for source in sorted(row["sources"]):
                source_body = body(raws[source])
                if source_body and source_body not in compiled:
                    add("generated_source_missing", path=path, source=source, eligible=False,
                        evidence="Declared source body is absent from compilation (line endings normalized).",
                        source_sha256=digest(raws[source]))
        elif role == "canonical":
            candidates.extend(p for p in parsed if len(p["text"]) >= config["min_chars"])
    groups = defaultdict(list)
    for paragraph in candidates:
        groups[paragraph["sha256"]].append(paragraph)
    for _, group in sorted(groups.items()):
        if len(group) < 2:
            continue
        group.sort(key=lambda p: (p["path"], p["byte_start"]))
        same_section = len({(p["path"], p["section_index"]) for p in group}) == 1
        safe = same_section and not any(p["protected"] for p in group)
        add("exact_duplicate", eligible=safe,
            reason="same_section_plain_prose" if safe else "required_repetition_or_protected_manual_review",
            occurrences=[evidence(p) for p in group])
    # One witness per identical byte group bounds near work even for huge exact groups.
    normalized = {p["sha256"]: " ".join(p["text"].split()) for p in candidates}
    large_blocks = [{key: p[key] for key in ("path", "section", "line_start", "line_end", "byte_start", "byte_end", "sha256")} |
                    {"normalized_chars": len(normalized[p["sha256"]])} for p in candidates
                    if len(normalized[p["sha256"]]) > NEAR_MAX_CHARS]
    near_candidates = [group[0] for _, group in sorted(groups.items())
                       if len(normalized[group[0]["sha256"]]) <= NEAR_MAX_CHARS]
    compared = 0
    full_comparisons, match_work, work_skipped, length_rejected, quick_rejected = 0, 0, 0, 0, 0
    possible = len(near_candidates) * (len(near_candidates) - 1) // 2
    truncated = False
    for i, first in enumerate(near_candidates):
        for second in near_candidates[i + 1:]:
            if compared >= config["max_comparisons"]:
                truncated = True
                break
            compared += 1
            a, b = normalized[first["sha256"]], normalized[second["sha256"]]
            if 2 * min(len(a), len(b)) / (len(a) + len(b)) < config["near_threshold"]:
                length_rejected += 1
                continue
            matcher = SequenceMatcher(None, a, b, autojunk=False)
            if matcher.quick_ratio() < config["near_threshold"]:
                quick_rejected += 1
                continue
            # len(a)*len(b) is a conservative, deterministic full-match work proxy.
            work = len(a) * len(b)
            if match_work + work > NEAR_MAX_MATCH_WORK:
                work_skipped += 1
                continue
            match_work += work
            full_comparisons += 1
            ratio = matcher.ratio()
            if ratio >= config["near_threshold"]:
                numbers_changed = re.findall(r"\d+(?:\.\d+)?", a) != re.findall(r"\d+(?:\.\d+)?", b)
                add("possible_conflict" if numbers_changed else "near_duplicate", eligible=False,
                    heuristic="lexical SequenceMatcher; manual review, not semantic proof", similarity=round(ratio, 6),
                    occurrences=[evidence(first), evidence(second)])
        if truncated:
            break
    findings.sort(key=lambda f: f["id"])
    return {"version": 1, "script_version": VERSION, "manifest_sha256": manifest_hash,
            "source_sha256": {p: digest(raws[p]) for p in sorted(raws)}, "findings": findings,
            "limits": {"max_comparisons": config["max_comparisons"], "comparisons": compared,
                       "possible_pairs": possible, "truncated": truncated,
                       "near_scope": "one witness per exact byte group",
                       "near_max_chars": NEAR_MAX_CHARS, "near_skipped_large_blocks": large_blocks,
                       "full_comparisons": full_comparisons, "length_rejected_pairs": length_rejected,
                       "quick_ratio_rejected_pairs": quick_rejected,
                       "max_full_match_work": NEAR_MAX_MATCH_WORK, "full_match_work": match_work,
                       "work_budget_skipped_pairs": work_skipped,
                       "near_complete": not (truncated or large_blocks or work_skipped)},
            "excluded_duplicate_roles": ["entry", "summary", "generated"],
            "range_convention": "bytes half-open; lines one-based inclusive"}


def make_plan(report, ids):
    if type(ids) is not list or not ids or any(type(x) is not str for x in ids) or len(set(ids)) != len(ids):
        raise HygieneError("select a nonempty list of distinct finding IDs")
    by_id = {finding["id"]: finding for finding in report["findings"]}
    edits = []
    for selected in sorted(ids):
        finding = by_id.get(selected)
        if not finding or finding["kind"] != "exact_duplicate" or not finding["eligible"]:
            raise HygieneError(f"finding is not eligible exact prose: {selected}")
        witness, *removals = finding["occurrences"]
        for removal in removals:
            edits.append({"finding_id": selected, "path": removal["path"],
                          "byte_start": removal["byte_start"], "byte_end": removal["byte_end"],
                          "remove_sha256": removal["sha256"], "retained_witness": witness})
    return {"version": 1, "script_version": VERSION, "manifest_sha256": report["manifest_sha256"],
            "source_sha256": report["source_sha256"], "selected_ids": sorted(ids),
            "edits": sorted(edits, key=lambda e: (e["path"], e["byte_start"]))}


def plan(root, manifest, report, ids):
    current = scan(root, manifest)
    if encoded(report) != encoded(current):
        raise HygieneError("report is stale or altered; scan again")
    return make_plan(current, ids)


def fresh_file(root: Path, value, forbidden=()):
    path = contained(root, value, cli=True)
    if path.exists() or path.is_symlink() or path in forbidden:
        raise HygieneError(f"refusing to overwrite: {path}")
    if not path.parent.is_dir():
        raise HygieneError(f"output parent does not exist: {path.parent}")
    return path


def apply(root, manifest, proposed, output_dir, *, plan_path=None):
    root = root_path(root)
    current = scan(root, manifest)
    if type(proposed) is not dict:
        raise HygieneError("plan must be an object")
    expected = make_plan(current, proposed.get("selected_ids"))
    if encoded(proposed) != encoded(expected):
        raise HygieneError("plan is stale, altered, or contains unsafe edits")
    output = contained(root, output_dir, cli=True)
    if output == root or output.exists() or output.is_symlink() or not output.parent.is_dir():
        raise HygieneError("output directory must be fresh with an existing parent inside root")
    inputs = [contained(root, manifest, cli=True)] + [contained(root, p) for p in current["source_sha256"]]
    if plan_path:
        inputs.append(contained(root, plan_path, cli=True))
    if any(p == output or output in p.parents for p in inputs):
        raise HygieneError("output directory overlaps inputs")
    grouped = defaultdict(list)
    for edit in expected["edits"]:
        grouped[edit["path"]].append(edit)
    copies = {}
    # Prevalidate every source, witness and range before creating any output.
    for path, edits in grouped.items():
        raw = contained(root, path).read_bytes()
        if digest(raw) != current["source_sha256"][path]:
            raise HygieneError("source changed during validation")
        last = 0
        for edit in edits:
            start, end = edit["byte_start"], edit["byte_end"]
            witness = edit["retained_witness"]
            if start < last or end <= start or end > len(raw) or digest(raw[start:end]) != edit["remove_sha256"]:
                raise HygieneError("invalid or overlapping removal")
            if digest(raw[witness["byte_start"]:witness["byte_end"]]) != witness["sha256"]:
                raise HygieneError("retained witness changed")
            last = end
        candidate = raw
        for edit in reversed(edits):
            candidate = candidate[:edit["byte_start"]] + candidate[edit["byte_end"]:]
        copies[path] = candidate
    # Recheck all declared source hashes, including unchanged dependencies.
    for path, sha in current["source_sha256"].items():
        if digest(contained(root, path).read_bytes()) != sha:
            raise HygieneError("source changed during validation")
    if digest(contained(root, manifest, cli=True).read_bytes()) != current["manifest_sha256"]:
        raise HygieneError("manifest changed during validation")
    receipt = {"version": 1, "script_version": VERSION, "plan_sha256": digest(encoded(proposed)),
               "manifest_sha256": current["manifest_sha256"], "source_sha256": current["source_sha256"],
               "candidate_sha256": {p: digest(copies[p]) for p in sorted(copies)},
               "source_overwritten": False, "edits": expected["edits"]}
    if any(path.split("/")[0].casefold() == "receipt.json" for path in copies):
        raise HygieneError("candidate path conflicts with receipt.json")
    output.mkdir()
    for path, raw in copies.items():
        target = output / path
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(raw)
    with (output / "receipt.json").open("xb") as stream:
        stream.write(encoded(receipt))
    return receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("scan", "plan", "apply"):
        sub = commands.add_parser(command)
        sub.add_argument("--root", required=True)
        sub.add_argument("--manifest", required=True)
        if command in ("scan", "plan"):
            sub.add_argument("--report", required=True)
        if command == "plan":
            sub.add_argument("--ids", nargs="+", required=True)
            sub.add_argument("--output", required=True)
        if command == "apply":
            sub.add_argument("--plan", required=True)
            sub.add_argument("--output-dir", required=True)
    args = parser.parse_args(argv)
    try:
        root = root_path(args.root)
        if args.command == "scan":
            value = scan(root, args.manifest)
            output = fresh_file(root, args.report)
        elif args.command == "plan":
            report_path = contained(root, args.report, cli=True)
            value = plan(root, args.manifest, read_json(report_path), args.ids)
            output = fresh_file(root, args.output, (report_path,))
        else:
            input_path = contained(root, args.plan, cli=True)
            apply(root, args.manifest, read_json(input_path), args.output_dir, plan_path=input_path)
            print("Candidate copies and receipt created; sources unchanged.")
            return 0
        with output.open("xb") as stream:
            stream.write(encoded(value))
        print(f"Wrote {output.name}")
        return 0
    except (HygieneError, OSError, UnicodeError) as exc:
        print(f"document_hygiene: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
