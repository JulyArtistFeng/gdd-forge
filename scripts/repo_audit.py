#!/usr/bin/env python3
"""Check distributable links, entry-point size/metadata and JSON syntax."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def audit(root=ROOT):
    root = Path(root).resolve()
    errors = []
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
    if not front or set(re.findall(r"^([a-z_]+):", front.group(1), re.M)) != {"name", "description"}:
        errors.append("SKILL.md must have name/description frontmatter only")
    if len(skill.splitlines()) > 220:
        errors.append("SKILL.md exceeds the project entry-point budget (220 lines)")
    for path in [root / "SKILL.md", root / "README.md", *sorted((root / "references").rglob("*.md"))]:
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if re.match(r"[a-z]+://|#|mailto:", target):
                continue
            local = (path.parent / target.split("#")[0]).resolve()
            if not local.is_relative_to(root) or not local.exists():
                errors.append(f"{path.relative_to(root)}: unresolved local link {target}")
    for path in [*sorted((root / "references").rglob("*.json")),
                 *sorted((root / "examples").rglob("*.json")), root / "evals/suite.json"]:
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")
    return errors


if __name__ == "__main__":
    issues = audit()
    for issue in issues:
        print("BLOCK:", issue)
    print("RESULT:", "BLOCK" if issues else "PASS")
    raise SystemExit(bool(issues))
