"""Check explicit lineage of the composite v5.8 release regression."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    prior = ROOT / "evals/runs/v5.8.0-final"
    release = ROOT / "evals/runs/v5.8.0-release"
    old, new = read(prior / "manifest.json"), read(release / "manifest.json")
    provenance = read(release / "provenance.json")
    expected = set(new["case_ids"])
    assert set(old["case_ids"]) == expected
    assert set(provenance["origins"]) == expected
    changed = {p for p in new["skill"]["files"] if new["skill"]["files"][p] != old["skill"]["files"].get(p)}
    assert changed == {"SKILL.md"}
    assert sha(ROOT / "evals/snapshots/v5.8.0-full-core.md") == old["skill"]["files"]["SKILL.md"]
    for cid, origin in provenance["origins"].items():
        current = release / "outputs" / (cid + ".md")
        assert sha(current) == origin["output_sha256"], cid
        if cid == "rhythm":
            assert origin["method"] == "fresh isolated generation and review"
            assert origin["generation_skill_sha256"] == new["skill"]["sha256"]
            assert current.read_bytes() != (prior / "outputs" / current.name).read_bytes()
        else:
            assert origin["method"] == "exact-byte carry-forward after independent review"
            assert origin["generation_skill_sha256"] == old["skill"]["sha256"]
            assert current.read_bytes() == (prior / "outputs" / current.name).read_bytes(), cid
    print("PASS:17 retained origins and1 fresh targeted origin; not18 fresh release generations")


if __name__ == "__main__":
    main()
