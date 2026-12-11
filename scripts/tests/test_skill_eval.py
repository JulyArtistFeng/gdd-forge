import copy
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import skill_eval as ev


class EvalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.suite = {"version": 1, "cases": [{"id": "task", "prompt": "Make a playable scene.",
                      "dimensions": sorted(ev.DIMENSIONS), "checks": ["Concrete scene"]}]}
        self.suite_path = self.root / "suite.json"
        ev.write_json(self.suite_path, self.suite)
        (self.root / "SKILL.md").write_text("---\nname: fixture\n---\n", encoding="utf-8")
        self.run = self.root / "run"
        manifest = ev.prepare(self.suite_path, self.root, self.run, "generator-A", "fixture-revision")
        text = "A concrete scene with state changes and evidence.\n"
        output = self.run / "outputs/task.md"
        output.write_text(text, encoding="utf-8")
        item = {"evidence": "concrete scene with state changes", "reason": "Specific evidence supports the decision."}
        self.judgments = {"suite_sha256": manifest["suite_sha256"],
                          "skill_sha256": manifest["skill"]["sha256"], "reviewer": "reviewer-B",
                          "cases": [{"id": "task", "output_sha256": ev.digest(output.read_bytes()),
                                     "checks": {"0": {"pass": True, **item}},
                                     "scores": {d: {"value": 4, **item} for d in ev.DIMENSIONS}}]}
        self.judge_path = self.root / "judgments.json"

    def run_score(self):
        ev.write_json(self.judge_path, self.judgments)
        return ev.score(self.suite_path, self.run, self.judge_path)

    def test_evidence_backed_complete_run_passes(self):
        result = self.run_score()
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(result["evidence"][0]["line"], 1)

    def test_failed_check_blocks_even_with_perfect_scores(self):
        self.judgments["cases"][0]["checks"]["0"]["pass"] = False
        self.assertEqual(self.run_score()["result"], "BLOCK")

    def test_low_dimension_blocks(self):
        self.judgments["cases"][0]["scores"]["genre"]["value"] = 2
        self.assertEqual(self.run_score()["result"], "BLOCK")

    def test_missing_dimension_is_invalid(self):
        del self.judgments["cases"][0]["scores"]["genre"]
        with self.assertRaisesRegex(ValueError, "incomplete scores"):
            self.run_score()

    def test_missing_check_is_invalid(self):
        self.judgments["cases"][0]["checks"] = {}
        with self.assertRaisesRegex(ValueError, "incomplete checks"):
            self.run_score()

    def test_fabricated_quote_is_invalid(self):
        self.judgments["cases"][0]["checks"]["0"]["evidence"] = "fabricated nonexistent quote"
        with self.assertRaisesRegex(ValueError, "exact output"):
            self.run_score()

    def test_changed_output_is_invalid(self):
        (self.run / "outputs/task.md").write_text("Changed output", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "stale output"):
            self.run_score()

    def test_changed_suite_is_invalid(self):
        self.suite["cases"][0]["prompt"] = "Changed prompt"
        ev.write_json(self.suite_path, self.suite)
        with self.assertRaisesRegex(ValueError, "stale suite"):
            self.run_score()

    def test_wrong_skill_is_invalid(self):
        self.judgments["skill_sha256"] = "wrong"
        with self.assertRaisesRegex(ValueError, "skill mismatch"):
            self.run_score()

    def test_duplicate_judgment_is_invalid(self):
        self.judgments["cases"].append(copy.deepcopy(self.judgments["cases"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.run_score()

    def test_missing_output_is_invalid(self):
        (self.run / "outputs/task.md").unlink()
        with self.assertRaisesRegex(ValueError, "missing or unexpected outputs"):
            self.run_score()

    def test_bool_float_nan_and_string_scores_are_invalid(self):
        for bad in (True, 3.5, float("nan"), "4", 5, -1):
            with self.subTest(bad=bad):
                self.judgments["cases"][0]["scores"]["genre"]["value"] = bad
                with self.assertRaisesRegex(ValueError, "integer 0..4"):
                    self.run_score()

    def test_self_review_identity_is_invalid(self):
        self.judgments["reviewer"] = "generator-A"
        with self.assertRaisesRegex(ValueError, "separately"):
            self.run_score()

    def test_unsafe_and_duplicate_case_ids_are_invalid(self):
        for bad in ("../outside", "/absolute", "C:\\outside", "", "has space"):
            self.suite["cases"][0]["id"] = bad
            with self.assertRaisesRegex(ValueError, "unsafe"):
                ev.validate_suite(self.suite)
        self.suite["cases"][0]["id"] = "task"
        self.suite["cases"].append(copy.deepcopy(self.suite["cases"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            ev.validate_suite(self.suite)

    def test_prepare_does_not_leak_checks_or_overwrite_run(self):
        prompt = (self.run / "prompts/task.txt").read_text(encoding="utf-8")
        self.assertNotIn("Concrete scene", prompt)
        with self.assertRaisesRegex(ValueError, "already prepared"):
            ev.prepare(self.suite_path, self.root, self.run, "generator", "revision")

    def test_new_json_and_prompts_have_portable_lf_bytes(self):
        self.assertNotIn(b"\r\n", (self.run / "manifest.json").read_bytes())
        self.assertNotIn(b"\r\n", (self.run / "prompts/task.txt").read_bytes())

    def test_optional_generator_runs_without_shell_and_refuses_overwrite(self):
        (self.run / "outputs/task.md").unlink()
        ev.generate(self.run, [sys.executable, "-c", "import sys,json; r=json.load(sys.stdin); print(r['prompt'])"], skill_root=self.root, suite_path=self.suite_path)
        self.assertIn("Make a playable scene", (self.run / "outputs/task.md").read_text())
        with self.assertRaisesRegex(ValueError, "overwrite"):
            ev.generate(self.run, [sys.executable, "-c", "print('hello')"], skill_root=self.root, suite_path=self.suite_path)

    def test_generator_failure_and_timeout_are_not_passes(self):
        (self.run / "outputs/task.md").unlink()
        with self.assertRaisesRegex(ValueError, "generator failed"):
            ev.generate(self.run, [sys.executable, "-c", "raise SystemExit(1)"], skill_root=self.root, suite_path=self.suite_path)
        with self.assertRaises(subprocess.TimeoutExpired):
            ev.generate(self.run, [sys.executable, "-c", "import time; time.sleep(2)"], timeout=0.05, skill_root=self.root, suite_path=self.suite_path)

    def test_changed_prepared_prompt_is_rejected_before_generation(self):
        (self.run / "outputs/task.md").unlink()
        (self.run / "prompts/task.txt").write_text("Changed task.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "prompt differs"):
            ev.generate(self.run, [sys.executable, "-c", "print('must not run')"],
                        skill_root=self.root, suite_path=self.suite_path)
        self.assertFalse((self.run / "outputs/task.md").exists())

    def test_changed_prepared_prompt_cannot_score_as_original(self):
        (self.run / "prompts/task.txt").write_text("Changed task.\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "prompt differs"):
            self.run_score()

    def test_audit_scripts_are_bound_to_snapshot(self):
        before = ev.skill_snapshot(self.root)
        (self.root / "scripts").mkdir()
        (self.root / "scripts/audit.py").write_text("raise RuntimeError('changed')\n", encoding="utf-8")
        self.assertNotEqual(ev.skill_snapshot(self.root), before)

    def test_cli_returns_distinct_pass_block_and_invalid_codes(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assert_cli_codes()

    def assert_cli_codes(self):
        args = ["score", "--suite", str(self.suite_path), "--run", str(self.run),
                "--judgments", str(self.judge_path), "--report", str(self.root / "report.json")]
        self.run_score()
        self.assertEqual(ev.main(args), 0)
        self.judgments["cases"][0]["checks"]["0"]["pass"] = False
        ev.write_json(self.judge_path, self.judgments)
        self.assertEqual(ev.main(args), 1)
        self.judgments["cases"] = []
        ev.write_json(self.judge_path, self.judgments)
        self.assertEqual(ev.main(args), 2)


if __name__ == "__main__":
    unittest.main()
