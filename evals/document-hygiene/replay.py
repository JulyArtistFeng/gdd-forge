"""Verify retained forward artifacts and re-run read-only final-tool scans."""
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.document_hygiene import scan


def main():
    hashes = json.loads((HERE / "artifact-hashes.json").read_text(encoding="utf-8"))
    for name, expected in hashes.items():
        path = (HERE / name).resolve()
        if not path.is_relative_to(HERE) or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("retained artifact changed: " + name)
    for case in ("clean", "conflict", "necessary"):
        directory = HERE / "cases" / case
        for stage in ("before", "after"):
            actual = scan(directory / stage, "hygiene.json")
            expected = json.loads((directory / "execution-evidence" / ("final-tool-" + stage + ".json")).read_text(encoding="utf-8"))
            if actual != expected:
                raise ValueError("scan no longer reproduces: " + case + "/" + stage)
    print("PASS: retained artifacts and six final-tool scans reproduced")


if __name__ == "__main__":
    main()
