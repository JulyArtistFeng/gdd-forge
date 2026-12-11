"""Published schema/auditor agreement. CI installs requirements-dev.txt."""
import copy
import json
import unittest
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None

from scripts.tests.test_applicability import noncombat
from scripts.tests.test_presentation_audit import minimal_presentation
from scripts.tests.test_adaptive_music_audit import valid_manifest

ROOT = Path(__file__).resolve().parents[2]


@unittest.skipUnless(Draft202012Validator, "install requirements-dev.txt for schema validation")
class SchemaTests(unittest.TestCase):
    def validator(self, name):
        schema = json.loads((ROOT / f"references/schemas/{name}.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema)

    def test_all_published_schemas_are_valid(self):
        for path in (ROOT / "references/schemas").glob("*.json"):
            with self.subTest(path=path):
                Draft202012Validator.check_schema(json.loads(path.read_text(encoding="utf-8")))

    def test_all_six_examples_validate(self):
        pairs = [("adaptive-music", "audio/adaptive-music"), ("content-coverage", "coverage/coverage"),
                 ("narrative-qa", "narrative/narrative-qa"),
                 ("presentation-manifest", "presentation/lingyou-presentation"),
                 ("project-technology-profile", "technology/technology-profile"),
                 ("scope-baseline", "scope/scope-baseline")]
        for schema, example in pairs:
            with self.subTest(schema=schema):
                data = json.loads((ROOT / f"examples/{example}.sample.json").read_text(encoding="utf-8"))
                self.validator(schema).validate(data)

    def test_noncombat_coverage_validates(self):
        self.validator("content-coverage").validate(noncombat())

    def test_no_combat_or_equipment_presentation_validates(self):
        self.validator("presentation-manifest").validate(minimal_presentation())

    def test_disabled_empty_presentation_objects_validate(self):
        data = minimal_presentation()
        data.update(equipment_display_rules={}, artifact_rarity_aura={}, pet_realm_aura={})
        self.validator("presentation-manifest").validate(data)

    def test_empty_enabled_and_populated_incomplete_modules_are_invalid(self):
        validator = self.validator("presentation-manifest")
        for flag, field in (("equipment", "equipment_display_rules"),
                            ("rarity_aura", "artifact_rarity_aura"),
                            ("pet_realm_aura", "pet_realm_aura")):
            with self.subTest(module=flag):
                data = minimal_presentation()
                data["presentation_policy"][flag] = True
                data[field] = {}
                self.assertTrue(list(validator.iter_errors(data)))
        data = minimal_presentation()
        data["equipment_display_rules"] = {"traversal_modes": ["FOOT"]}
        self.assertTrue(list(validator.iter_errors(data)))

    def test_legacy_coverage_cannot_omit_boss_or_pet(self):
        data = noncombat()
        del data["coverage_policy"]
        self.assertTrue(list(self.validator("content-coverage").iter_errors(data)))

    def test_pc_mobile_and_console_are_independent_audio_targets(self):
        for target in ("pc", "mobile", "console"):
            with self.subTest(target=target):
                data = valid_manifest()
                data["target_platforms"] = [target]
                data["platform_budgets"] = {target: copy.deepcopy(data["platform_budgets"]["pc"])}
                self.validator("adaptive-music").validate(data)

    def test_bossless_custom_event_music_validates(self):
        data = valid_manifest()
        data["bosses"], data["regional_mythic_companions"] = [], []
        data["music_profiles"][-1]["event_type"] = "puzzle_solved"
        data["overlap_policy"].pop("boss_combat_over_mythic_discovery")
        self.validator("adaptive-music").validate(data)

    def test_undecided_platform_cannot_select_target(self):
        data = json.loads((ROOT / "examples/technology/technology-profile.sample.json").read_text(encoding="utf-8"))
        data["platform_decision"] = {"status": "undecided", "selected_targets": []}
        self.validator("project-technology-profile").validate(data)
        data["platform_decision"]["selected_targets"] = ["mobile"]
        self.assertTrue(list(self.validator("project-technology-profile").iter_errors(data)))


if __name__ == "__main__":
    unittest.main()
