import json
import unittest
from pathlib import Path

from scripts.presentation_audit import audit

ROOT = Path(__file__).resolve().parents[2]


def minimal_presentation():
    return {"schema_version": "1.1", "presentation_policy": {
        "equipment": False, "rarity_aura": False, "pet_realm_aura": False,
        "transport": False, "bosses": False, "world_events": False}}


class PresentationTests(unittest.TestCase):
    def sample(self):
        return json.loads((ROOT / "examples/presentation/lingyou-presentation.sample.json").read_text(encoding="utf-8"))

    def test_legacy_example_is_unchanged_and_valid(self):
        self.assertEqual(audit(self.sample())[0], [])

    def test_absent_features_need_no_fabricated_content(self):
        self.assertEqual(audit(minimal_presentation())[0], [])

    def test_legacy_omission_still_blocks(self):
        self.assertTrue(audit({})[0])

    def test_invalid_populated_module_cannot_hide_behind_optout(self):
        data = minimal_presentation()
        data["bosses"] = [{"id": "bad"}]
        self.assertTrue(any("silhouette" in e for e in audit(data)[0]))

    def test_project_defined_rarity_palette_is_valid(self):
        data = minimal_presentation()
        data["presentation_policy"]["rarity_aura"] = True
        data["rarity_grades"] = ["common", "rare"]
        data["artifact_rarity_aura"] = {g: {"color_token": g, "motion": "pulse"} for g in data["rarity_grades"]}
        self.assertEqual(audit(data)[0], [])

    def test_pet_progression_color_is_project_defined(self):
        data = minimal_presentation()
        data["pet_realm_aura"] = {"threshold_stage": 2, "color_token": "aura.cyan", "derived_from": "pet_realm"}
        self.assertEqual(audit(data)[0], [])

    def test_speed_only_transport_cannot_gain_terrain_bypass(self):
        data = self.sample()
        data["transport_artifacts"][0]["terrain_bypass"] = True
        self.assertTrue(any("terrain gates" in e for e in audit(data)[0]))

    def test_duplicate_boss_id_is_blocked(self):
        data = self.sample()
        data["bosses"].append(data["bosses"][0].copy())
        self.assertTrue(any("duplicate boss" in e for e in audit(data)[0]))

    def test_non_boss_resolution_uses_declared_trigger(self):
        data = minimal_presentation()
        data["resolution_trigger_ids"] = ["repair"]
        data["world_events"] = [{"id": "storm", "active_minutes": 2, "cooldown_minutes": 3,
            "resolution_kind": "project_trigger", "resolution_trigger_id": "repair",
            "permanent_resolution": True, "timer_basis": "simulation_world_minutes", "pause_during": []}]
        self.assertEqual(audit(data)[0], [])
        data["world_events"][0]["permanent_resolution"] = False
        self.assertTrue(any("permanently" in e for e in audit(data)[0]))


if __name__ == "__main__":
    unittest.main()
