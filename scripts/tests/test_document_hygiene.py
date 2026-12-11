"""Behavior and adversarial checks for reviewed, byte-preserving prose cleanup."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import document_hygiene as dh


PROSE = ("The wandering traveler follows the quiet river toward the old woodland. "
         "Soft light and distant birds make the journey feel peaceful and inviting.")
OTHER = PROSE.replace("quiet river", "gentle river")


class HygieneTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name).resolve()
        self.config = {"version": 1, "documents": [], "obsolete_terms": [],
                       "min_chars": 80, "near_threshold": .92, "max_comparisons": 20000}

    def document(self, path="source.md", text=None, role="canonical", sources=None):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes((text if text is not None else f"# Journey\n\n{PROSE}\n\n{PROSE}\n").encode("utf-8"))
        row = {"path": path, "role": role, "owner": "author"}
        if sources is not None:
            row["sources"] = sources
        self.config["documents"].append(row)
        return file

    def manifest(self):
        file = self.root / "manifest.json"
        file.write_bytes(dh.encoded(self.config))
        return file

    def scan(self):
        return dh.scan(self.root, self.manifest())

    def eligible_plan(self):
        report = self.scan()
        ids = [f["id"] for f in report["findings"] if f["eligible"]]
        return report, dh.plan(self.root, "manifest.json", report, ids)

    def test_exact_clean_candidates_preserve_source_and_witness(self):
        file = self.document()
        original = file.read_bytes()
        report, proposed = self.eligible_plan()
        self.assertEqual(len(proposed["edits"]), 1)
        occurrence = next(f for f in report["findings"] if f["eligible"])["occurrences"][1]
        self.assertEqual((occurrence["line_start"], occurrence["line_end"]), (5, 5))
        self.assertEqual(original[occurrence["byte_start"]:occurrence["byte_end"]], (PROSE + "\n").encode())
        receipt = dh.apply(self.root, "manifest.json", proposed, "candidates")
        candidate = (self.root / "candidates/source.md").read_bytes()
        self.assertEqual(file.read_bytes(), original)
        self.assertEqual(candidate, original[:occurrence["byte_start"]] + original[occurrence["byte_end"]:])
        self.assertEqual(candidate.count(PROSE.encode()), 1)
        self.assertFalse(receipt["source_overwritten"])

    def test_cross_section_and_cross_document_repetition_requires_review(self):
        self.document(text=f"# First\n\n{PROSE}\n\n# Second\n\n{PROSE}\n")
        self.document("second.md", PROSE + "\n")
        report = self.scan()
        exact = [f for f in report["findings"] if f["kind"] == "exact_duplicate"]
        self.assertTrue(exact)
        self.assertFalse(any(f["eligible"] for f in exact))
        with self.assertRaises(dh.HygieneError):
            dh.plan(self.root, "manifest.json", report, [exact[0]["id"]])

    def test_identical_heading_names_are_distinct_sections(self):
        self.document(text=f"# Journey\n\n{PROSE}\n\n# Journey\n\n{PROSE}\n")
        self.assertFalse(any(f["eligible"] for f in self.scan()["findings"]))

    def test_setext_heading_is_a_section_boundary(self):
        self.document(text=f"{PROSE}\n\nJourney\n=======\n\n{PROSE}\n")
        self.assertFalse(any(f["eligible"] for f in self.scan()["findings"]))

    def test_near_and_changed_numbers_are_never_eligible(self):
        self.document(text=f"{PROSE}\n\n{OTHER}\n\n{PROSE} Delay 20 seconds.\n\n{PROSE} Delay 30 seconds.\n")
        findings = self.scan()["findings"]
        self.assertTrue(any(f["kind"] == "near_duplicate" for f in findings))
        self.assertTrue(any(f["kind"] == "possible_conflict" for f in findings))
        self.assertFalse(any(f["eligible"] for f in findings))

    def test_fences_and_unclosed_fences_are_excluded(self):
        for marker in ("```", "~~~~"):
            with self.subTest(marker=marker):
                raw = f"{marker}python\n{PROSE}\n\n{PROSE}\n{marker}\n\n```\n{PROSE}\n\n{PROSE}\n".encode()
                self.assertEqual(dh.paragraphs(raw, "example.md"), [])

    def test_shortcut_reference_prose_is_never_eligible(self):
        prose = PROSE + " See [travel]."
        self.document(text=f"{prose}\n\n{prose}\n\n[travel]: guide.md\n")
        self.assertFalse(any(f["eligible"] for f in self.scan()["findings"]))

    def test_raw_html_blocks_protect_internal_paragraphs(self):
        for tag in ("pre", "code", "script", "style"):
            for closing in (f"</{tag}>", ""):
                with self.subTest(tag=tag, closing=closing):
                    raw = f'<{tag} class="sample">\n\n{PROSE}\n\n{PROSE}\n\n{closing}'.encode()
                    self.assertEqual(dh.paragraphs(raw, "example.md"), [])

    def test_unclosed_frontmatter_does_not_hide_body(self):
        self.document(text=f"---\n\n{PROSE}\n\n{PROSE}\n")
        report = self.scan()
        self.assertTrue(any(f["kind"] == "syntax_coverage_warning" for f in report["findings"]))
        self.assertTrue(any(f["kind"] == "exact_duplicate" for f in report["findings"]))

    def test_unclosed_fence_emits_coverage_warning(self):
        self.document(text=f"```\n{PROSE}\n\n{PROSE}\n")
        findings = self.scan()["findings"]
        self.assertEqual([f["kind"] for f in findings], ["syntax_coverage_warning"])
        self.assertFalse(findings[0]["eligible"])

    def test_large_near_blocks_are_skipped_explicitly_but_exact_still_found(self):
        prose = " ".join([PROSE] * 30)
        self.document(text=f"{prose}\n\n{prose}\n\n{OTHER}\n")
        report = self.scan()
        self.assertTrue(any(f["eligible"] for f in report["findings"]))
        self.assertFalse(report["limits"]["near_complete"])
        self.assertEqual(len(report["limits"]["near_skipped_large_blocks"]), 2)

    def test_near_upper_bounds_avoid_full_similarity_work(self):
        self.document(text=f"{'a' * 100}\n\n{'b' * 100}\n\n{'c' * 300}\n")
        with patch.object(dh.SequenceMatcher, "ratio", side_effect=AssertionError("full ratio unnecessary")):
            report = self.scan()
        self.assertEqual(report["limits"]["full_comparisons"], 0)

    def test_full_match_work_budget_is_reported_and_enforced(self):
        self.document(text=f"{PROSE}\n\n{OTHER}\n")
        with patch.object(dh, "NEAR_MAX_MATCH_WORK", 1), patch.object(dh.SequenceMatcher, "ratio", side_effect=AssertionError("budget exceeded")):
            report = self.scan()
        self.assertEqual(report["limits"]["work_budget_skipped_pairs"], 1)
        self.assertEqual(report["limits"]["full_match_work"], 0)
        self.assertFalse(report["limits"]["near_complete"])

    def test_protected_contract_and_markdown_forms(self):
        samples = [f"| {PROSE} |", f"- {PROSE}", f"> {PROSE}", f"    {PROSE}",
                   PROSE + " `rule`", PROSE + " [travel](guide.md)", PROSE + " RULE_ID",
                   PROSE + " rule_id", PROSE + " rule-id", PROSE + " ruleId", PROSE + " quest.secret",
                   PROSE + " content/quest", PROSE + " resource:quest", PROSE + " 10", PROSE + " must travel",
                   PROSE + " shall travel", PROSE + " should travel", PROSE + " shallnot travel",
                   PROSE + " 必须", PROSE + " 不得", PROSE + " 应当", PROSE + " 禁止",
                   PROSE + " 严禁", PROSE + " 不可", PROSE + " 不能"]
        for index, sample in enumerate(samples):
            self.document(f"protected/{index}.md", sample + "\n\n" + sample + "\n")
        self.assertFalse(any(f["eligible"] for f in self.scan()["findings"]))

    def test_generated_and_summary_copies_are_not_duplicates_but_staleness_flags(self):
        self.document(text=PROSE + "\n")
        self.document("entry.md", PROSE + "\n", "entry")
        self.document("summary.md", PROSE + "\n", "summary")
        compiled = self.document("compiled.md", "# Compilation\n\n" + PROSE + "\n", "generated", ["source.md"])
        self.assertEqual(self.scan()["findings"], [])
        compiled.write_text(OTHER, encoding="utf-8")
        findings = self.scan()["findings"]
        self.assertEqual([f["kind"] for f in findings], ["generated_source_missing"])

    def test_obsolete_literals_include_byte_ranges_and_do_not_rewrite(self):
        file = self.document(text="旧名。" + PROSE + "\n")
        self.config["obsolete_terms"] = ["旧名"]
        finding = self.scan()["findings"][0]
        self.assertEqual(file.read_bytes()[finding["byte_start"]:finding["byte_end"]].decode(), "旧名")
        self.assertFalse(finding["eligible"])

    def test_utf8_bom_crlf_bytes_are_preserved(self):
        file = self.document()
        raw = b"\xef\xbb\xbf" + (f"# 旅行\r\n\r\n{PROSE} 树林。\r\n\r\n{PROSE} 树林。\r\n\r\n尾声。\r\n").encode()
        file.write_bytes(raw)
        _, proposed = self.eligible_plan()
        dh.apply(self.root, "manifest.json", proposed, "candidate")
        result = (self.root / "candidate/source.md").read_bytes()
        edit = proposed["edits"][0]
        self.assertEqual(result, raw[:edit["byte_start"]] + raw[edit["byte_end"]:])
        self.assertTrue(result.startswith(b"\xef\xbb\xbf"))
        self.assertNotIn(b"\n", result.replace(b"\r\n", b""))

    def test_stale_source_report_and_plan_rejected_before_outputs(self):
        file = self.document()
        report, proposed = self.eligible_plan()
        file.write_bytes(file.read_bytes() + b"\nChanged\n")
        with self.assertRaises(dh.HygieneError):
            dh.plan(self.root, "manifest.json", report, proposed["selected_ids"])
        with self.assertRaises(dh.HygieneError):
            dh.apply(self.root, "manifest.json", proposed, "candidate")
        self.assertFalse((self.root / "candidate").exists())

    def test_stale_manifest_rejected(self):
        self.document()
        _, proposed = self.eligible_plan()
        self.config["obsolete_terms"] = ["unused"]
        self.manifest()
        with self.assertRaises(dh.HygieneError):
            dh.apply(self.root, "manifest.json", proposed, "candidate")

    def test_receipt_collision_rejected_before_creating_directory(self):
        self.document("receipt.json/source.md")
        _, proposed = self.eligible_plan()
        with self.assertRaises(dh.HygieneError):
            dh.apply(self.root, "manifest.json", proposed, "candidate")
        self.assertFalse((self.root / "candidate").exists())

    def test_forged_plan_rejected_even_when_source_hash_is_correct(self):
        self.document()
        _, proposed = self.eligible_plan()
        for mutate in (lambda p: p["edits"][0].update(byte_start=0),
                       lambda p: p["edits"][0].update(remove_sha256="0" * 64),
                       lambda p: p["edits"][0]["retained_witness"].update(byte_start=0),
                       lambda p: p.update(extra="forged"),
                       lambda p: p.update(version=True)):
            bad = copy.deepcopy(proposed)
            mutate(bad)
            with self.assertRaises(dh.HygieneError):
                dh.apply(self.root, "manifest.json", bad, "candidate")
            self.assertFalse((self.root / "candidate").exists())

    def test_output_paths_contained_and_never_overwritten(self):
        file = self.document()
        _, proposed = self.eligible_plan()
        for output in ("../escape", "C:\\escape", "\\\\host\\share", "source.md", "."):
            with self.subTest(output=output), self.assertRaises(dh.HygieneError):
                dh.apply(self.root, "manifest.json", proposed, output)
        dh.apply(self.root, "manifest.json", proposed, "candidate")
        with self.assertRaises(dh.HygieneError):
            dh.apply(self.root, "manifest.json", proposed, "candidate")
        with self.assertRaises(dh.HygieneError):
            dh.fresh_file(self.root, file)

    def test_symlink_escape_rejected_if_host_supports_links(self):
        self.document()
        with tempfile.TemporaryDirectory() as outside:
            link = self.root / "outside"
            try:
                link.symlink_to(outside, target_is_directory=True)
            except OSError:
                self.skipTest("host does not permit creating symlinks")
            with self.assertRaises(dh.HygieneError):
                dh.contained(self.root, "outside/report.json")

    def test_manifest_traversal_drive_unc_and_alias_rejected(self):
        self.document()
        for path in ("../file.md", "C:\\file.md", "C:file.md", "\\\\host\\share\\file.md", "/file.md", "file.md:stream", "./source.md"):
            original = self.config["documents"][0]["path"]
            self.config["documents"][0]["path"] = path
            with self.subTest(path=path), self.assertRaises(dh.HygieneError):
                self.scan()
            self.config["documents"][0]["path"] = original

    def test_malformed_manifest_strict_types_and_unknown_fields(self):
        self.document()
        mutations = [lambda c: c.update(version=True), lambda c: c.update(extra=True),
                     lambda c: c.update(min_chars=True), lambda c: c.update(near_threshold=True),
                     lambda c: c.update(near_threshold=1.5), lambda c: c.update(max_comparisons=-1),
                     lambda c: c.update(obsolete_terms=[7]), lambda c: c.update(documents="source.md"),
                     lambda c: c["documents"][0].update(owner=1),
                     lambda c: c["documents"][0].update(sources=[]),
                     lambda c: c["documents"].append(copy.deepcopy(c["documents"][0]))]
        valid = copy.deepcopy(self.config)
        for mutation in mutations:
            self.config = copy.deepcopy(valid)
            mutation(self.config)
            with self.subTest(config=self.config), self.assertRaises(dh.HygieneError):
                self.scan()

    def test_duplicate_json_keys_rejected(self):
        file = self.root / "bad.json"
        file.write_text('{"version":1,"version":1}', encoding="utf-8")
        with self.assertRaises(dh.HygieneError):
            dh.read_json(file)

    def test_oversized_json_integer_becomes_controlled_input_error(self):
        file = self.root / "bad.json"
        file.write_text('{"version":' + "9" * 5000 + '}', encoding="utf-8")
        with self.assertRaises(dh.HygieneError):
            dh.read_json(file)
        self.assertEqual(dh.main(["scan", "--root", str(self.root), "--manifest", "bad.json",
                                  "--report", "report.json"]), 2)
        self.assertFalse((self.root / "report.json").exists())

    def test_deterministic_report_and_explicit_comparison_limit(self):
        self.document(text=f"{PROSE}\n\n{OTHER}\n\n{PROSE} More text.\n")
        self.config["max_comparisons"] = 1
        first = self.scan()
        self.assertEqual(dh.encoded(first), dh.encoded(self.scan()))
        self.assertEqual(first["limits"]["comparisons"], 1)
        self.assertTrue(first["limits"]["truncated"])
        self.assertEqual(first["limits"]["possible_pairs"], 3)

    def test_cli_roundtrip_and_existing_report_no_overwrite(self):
        file = self.document()
        self.manifest()
        base = ["--root", str(self.root), "--manifest", "manifest.json"]
        self.assertEqual(dh.main(["scan", *base, "--report", "report.json"]), 0)
        report = dh.read_json(self.root / "report.json")
        ids = [f["id"] for f in report["findings"] if f["eligible"]]
        self.assertEqual(dh.main(["scan", *base, "--report", "report.json"]), 2)
        self.assertEqual(dh.main(["plan", *base, "--report", "report.json", "--ids", *ids, "--output", "plan.json"]), 0)
        before = file.read_bytes()
        self.assertEqual(dh.main(["apply", *base, "--plan", "plan.json", "--output-dir", "candidate"]), 0)
        self.assertEqual(file.read_bytes(), before)
        self.assertTrue((self.root / "candidate/receipt.json").is_file())


if __name__ == "__main__":
    unittest.main()
