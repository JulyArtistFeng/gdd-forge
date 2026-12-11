#!/usr/bin/env python3
"""Reproducible, provider-neutral Skill eval preparation and evidence scoring.

No network or model dependency. Human/isolated model reviewers supply judgments;
the runner validates provenance, completeness, quotes and release thresholds.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIMENSIONS = {"genre", "narrative", "research", "technology", "scope", "deliverability"}
ID = re.compile(r"[a-z][a-z0-9-]{0,63}\Z")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_suite(suite):
    require(isinstance(suite, dict), "suite must be an object")
    require(suite.get("version") == 1, "unsupported suite version")
    cases = suite.get("cases")
    require(isinstance(cases, list) and bool(cases), "suite requires cases")
    seen, covered = set(), set()
    for case in cases:
        require(isinstance(case, dict), "case must be an object")
        cid = case.get("id", "")
        require(isinstance(cid, str) and ID.fullmatch(cid), "unsafe case id")
        require(cid not in seen, "duplicate case id")
        seen.add(cid)
        require(isinstance(case.get("prompt"), str) and case["prompt"].strip(), f"{cid}: empty prompt")
        dims = case.get("dimensions")
        require(isinstance(dims, list) and dims and len(set(dims)) == len(dims)
                and set(dims) <= DIMENSIONS, f"{cid}: invalid dimensions")
        covered.update(dims)
        checks = case.get("checks")
        require(isinstance(checks, list) and checks and all(isinstance(c, str) and c.strip()
                for c in checks), f"{cid}: empty checks")
    require(covered == DIMENSIONS, "suite must cover all six dimensions")
    return suite


def skill_snapshot(root):
    root = Path(root)
    paths = ([root / "SKILL.md"] + sorted((root / "references").rglob("*"))
             + sorted((root / "scripts").rglob("*.py")))
    files = {p.relative_to(root).as_posix(): digest(p.read_bytes()) for p in paths if p.is_file()}
    require("SKILL.md" in files, "missing SKILL.md")
    return {"sha256": digest(json.dumps(files, sort_keys=True).encode()), "files": files}


def validate_run_prompts(suite, manifest, run):
    """Bind actual generation inputs to the frozen suite, including legacy runs."""
    require(manifest["case_ids"] == [c["id"] for c in suite["cases"]], "manifest case mismatch")
    expected_hashes = {}
    for case in suite["cases"]:
        cid = case["id"]
        expected = case["prompt"] + "\n"
        actual = (Path(run) / "prompts" / (cid + ".txt")).read_text(encoding="utf-8-sig")
        require(actual == expected, f"{cid}: prepared prompt differs from frozen suite")
        expected_hashes[cid] = digest(expected.encode("utf-8"))
    if "prompt_sha256" in manifest:
        require(manifest["prompt_sha256"] == expected_hashes, "manifest prompt hashes mismatch")


def prepare(suite_path, skill_root, run, generator, source_revision):
    suite_path, run = Path(suite_path), Path(run)
    suite = validate_suite(read_json(suite_path))
    require(bool(generator.strip()) and bool(source_revision.strip()), "generator/revision required")
    require(not (run / "manifest.json").exists(), "run already prepared; use a fresh directory")
    manifest = {"version": 1, "suite_sha256": digest(suite_path.read_bytes()),
                "source_revision": source_revision, "generator": generator,
                "skill": skill_snapshot(skill_root),
                "case_ids": [c["id"] for c in suite["cases"]],
                "prompt_sha256": {c["id"]: digest((c["prompt"] + "\n").encode("utf-8"))
                                  for c in suite["cases"]}}
    for case in suite["cases"]:
        target = run / "prompts" / (case["id"] + ".txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(case["prompt"] + "\n", encoding="utf-8", newline="\n")
    (run / "outputs").mkdir(parents=True, exist_ok=True)
    write_json(run / "manifest.json", manifest)
    return manifest


def generate(run, command, timeout=180, skill_root=ROOT, suite_path=None):
    """Optional adapter: argv list, JSON stdin, UTF-8 Markdown stdout; shell=False."""
    run = Path(run)
    manifest = read_json(run / "manifest.json")
    suite_path = Path(suite_path) if suite_path is not None else ROOT / "evals/suite.json"
    suite = validate_suite(read_json(suite_path))
    require(manifest["suite_sha256"] == digest(suite_path.read_bytes()), "stale suite")
    validate_run_prompts(suite, manifest, run)
    require(skill_snapshot(skill_root) == manifest["skill"], "generator skill snapshot mismatch")
    require(isinstance(command, list) and command and all(isinstance(x, str) for x in command),
            "command must be a nonempty JSON argv array")
    for cid in manifest["case_ids"]:
        require(ID.fullmatch(cid), "unsafe case id")
        output = run / "outputs" / (cid + ".md")
        require(not output.exists(), f"refusing to overwrite {cid}")
        request = {"id": cid, "prompt": (run / "prompts" / (cid + ".txt")).read_text(encoding="utf-8"),
                   "skill": manifest["skill"], "skill_root": str(Path(skill_root).resolve()),
                   "skill_markdown": (Path(skill_root) / "SKILL.md").read_text(encoding="utf-8")}
        result = subprocess.run(command, input=json.dumps(request, ensure_ascii=False),
                                capture_output=True, text=True, encoding="utf-8", timeout=timeout,
                                check=False, shell=False)
        require(result.returncode == 0 and result.stdout.strip(), f"generator failed for {cid}")
        output.write_text(result.stdout, encoding="utf-8", newline="\n")


def score(suite_path, run, judgments_path):
    suite_path, run = Path(suite_path), Path(run)
    suite = validate_suite(read_json(suite_path))
    manifest, judgments = read_json(run / "manifest.json"), read_json(judgments_path)
    require(manifest["suite_sha256"] == digest(suite_path.read_bytes()), "stale suite")
    cases = {c["id"]: c for c in suite["cases"]}
    require(manifest["case_ids"] == list(cases), "manifest case mismatch")
    validate_run_prompts(suite, manifest, run)
    require(judgments.get("suite_sha256") == manifest["suite_sha256"], "judgment suite mismatch")
    require(judgments.get("skill_sha256") == manifest["skill"]["sha256"], "judgment skill mismatch")
    reviewer = judgments.get("reviewer")
    require(isinstance(reviewer, str) and reviewer.strip() and reviewer != manifest["generator"],
            "reviewer must be identified separately from generator")
    entries = judgments.get("cases", [])
    require(isinstance(entries, list), "judgment cases must be a list")
    require(len(entries) == len(cases) and {c.get("id") for c in entries} == set(cases),
            "missing, duplicate or unknown judgments")
    actual_outputs = {p.stem for p in (run / "outputs").glob("*.md")}
    require(actual_outputs == set(cases), "missing or unexpected outputs")
    totals = {d: [] for d in sorted(DIMENSIONS)}
    failures, evidence_records = [], []

    def evidence(item, text, label):
        quote, reason = item.get("evidence"), item.get("reason")
        require(isinstance(quote, str) and len(quote.strip()) >= 8 and quote in text,
                f"{label}: evidence must quote at least 8 exact output characters")
        require(isinstance(reason, str) and len(reason.strip()) >= 8, f"{label}: rationale required")
        return {"quote": quote, "line": text[:text.index(quote)].count("\n") + 1, "reason": reason}

    for entry in entries:
        cid, case = entry["id"], cases[entry["id"]]
        path = run / "outputs" / (cid + ".md")
        raw, text = path.read_bytes(), path.read_text(encoding="utf-8-sig")
        require(bool(text.strip()), f"{cid}: empty output")
        require(entry.get("output_sha256") == digest(raw), f"{cid}: stale output hash")
        checks = entry.get("checks", {})
        require(set(checks) == {str(i) for i in range(len(case["checks"]))}, f"{cid}: incomplete checks")
        for key, check in checks.items():
            require(type(check.get("pass")) is bool, f"{cid}: check pass must be boolean")
            record = evidence(check, text, cid + ":check:" + key)
            evidence_records.append({"id": cid, "check": key, **record})
            if not check["pass"]:
                failures.append(f"{cid}: {case['checks'][int(key)]}")
        scores = entry.get("scores", {})
        require(set(scores) == set(case["dimensions"]), f"{cid}: incomplete scores")
        for dim, item in scores.items():
            value = item.get("value")
            require(type(value) is int and 0 <= value <= 4, f"{cid}: score must be integer 0..4")
            evidence(item, text, cid + ":" + dim)
            totals[dim].append(value)
            if value < 3:
                failures.append(f"{cid}: {dim} below 3/4")
    means = {d: round(sum(v) / len(v), 3) for d, v in totals.items()}
    for dim, mean in means.items():
        if mean < 3.2:
            failures.append(f"{dim}: mean below 3.2/4")
    return {"result": "BLOCK" if failures else "PASS", "cases": len(cases),
            "dimension_means": means, "dimension_samples": {d: len(v) for d, v in totals.items()},
            "failures": failures, "reviewer": reviewer, "evidence": evidence_records,
            "suite_sha256": manifest["suite_sha256"], "skill_sha256": manifest["skill"]["sha256"],
            "limitations": "One sample per task; reviewer judgment, not human playtest or native certification."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    prep = sub.add_parser("prepare")
    prep.add_argument("--suite", default=str(ROOT / "evals/suite.json"))
    prep.add_argument("--skill-root", default=str(ROOT))
    prep.add_argument("--run", required=True)
    prep.add_argument("--generator", required=True)
    prep.add_argument("--source-revision", required=True)
    gen = sub.add_parser("generate")
    gen.add_argument("--run", required=True)
    gen.add_argument("--command", required=True, help="JSON argv array; never shell code")
    gen.add_argument("--timeout", type=int, default=180)
    gen.add_argument("--skill-root", default=str(ROOT))
    gen.add_argument("--suite", default=str(ROOT / "evals/suite.json"))
    judge = sub.add_parser("score")
    judge.add_argument("--suite", default=str(ROOT / "evals/suite.json"))
    judge.add_argument("--run", required=True)
    judge.add_argument("--judgments", required=True)
    judge.add_argument("--report", required=True)
    verify = sub.add_parser("verify", help="Replay stored judgments; baseline may legitimately BLOCK")
    verify.add_argument("--suite", default=str(ROOT / "evals/suite.json"))
    verify.add_argument("--run", required=True)
    verify.add_argument("--judgments", required=True)
    verify.add_argument("--expected", required=True)
    verify.add_argument("--skill-root", help="Require the current distributable to match this run")
    args = parser.parse_args(argv)
    try:
        if args.action == "prepare":
            result = prepare(args.suite, args.skill_root, args.run, args.generator, args.source_revision)
        elif args.action == "generate":
            generate(args.run, json.loads(args.command), args.timeout, args.skill_root, args.suite)
            result = {"result": "GENERATED"}
        elif args.action == "score":
            result = score(args.suite, args.run, args.judgments)
            write_json(args.report, result)
        else:
            result = score(args.suite, args.run, args.judgments)
            require(result == read_json(args.expected), "stored report does not reproduce")
            if args.skill_root:
                require(skill_snapshot(args.skill_root) == read_json(Path(args.run) / "manifest.json")["skill"],
                        "current skill differs from evaluated snapshot; rerun affected evaluation")
            print(json.dumps({"result": "VERIFIED", "stored_result": result["result"]}))
            return 0
        print(json.dumps(result, ensure_ascii=False))
        return int(result.get("result") == "BLOCK")
    except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.SubprocessError) as exc:
        print(json.dumps({"result": "INVALID", "error": str(exc)}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
