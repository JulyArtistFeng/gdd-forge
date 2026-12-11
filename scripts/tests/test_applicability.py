import copy
import unittest

from scripts.adaptive_music_audit import audit as audio
from scripts.content_coverage_audit import audit as coverage
from scripts.tests.test_adaptive_music_audit import valid_manifest
from scripts.project_profile_audit import audit_technology
from scripts.tests.test_project_profile_audit import valid_technology


def noncombat():
    return {"coverage_policy": {"region_final_bosses": False, "regional_mythic_pets": False,
                                "secret_realm_bosses": False},
            "regions": [{"region_id": "island"}], "bosses": [], "regional_mythic_pets": [],
            "secret_realms": [{"realm_id": "cave"}]}


class ApplicabilityTests(unittest.TestCase):
    def test_noncombat_region_needs_no_boss_or_pet(self):
        self.assertEqual(coverage(noncombat())[0], [])

    def test_legacy_policy_still_requires_rpg_coverage(self):
        data = noncombat()
        del data["coverage_policy"]
        self.assertTrue(coverage(data)[0])

    def test_optout_does_not_hide_dangling_reference(self):
        data = noncombat()
        data["regions"][0]["final_boss_id"] = "missing"
        self.assertTrue(any("does not resolve" in e for e in coverage(data)[0]))

    def test_repair_trigger_resolves_without_a_boss(self):
        data = noncombat()
        data["resolution_trigger_ids"] = ["lighthouse.repaired"]
        event = {"event_id": "storm", "region_id": "island", "resolution_kind": "project_trigger",
                 "resolution_trigger_id": "lighthouse.repaired", "permanent_resolution": True,
                 "timer_basis": "simulation_world_minutes", "pause_during": [],
                 "active_minutes": 2, "cooldown_minutes": 3}
        data["world_events"] = [event]
        self.assertEqual(coverage(data)[0], [])
        event["resolution_trigger_id"] = "unknown"
        self.assertTrue(any("trigger_id does not resolve" in e for e in coverage(data)[0]))

    def test_malformed_policy_does_not_silently_opt_out(self):
        data = noncombat()
        data["coverage_policy"]["region_final_bosses"] = "false"
        self.assertTrue(any("must be boolean" in e for e in coverage(data)[0]))

    def test_pc_only_music_does_not_require_mobile(self):
        data = valid_manifest()
        data["target_platforms"] = ["pc"]
        del data["platform_budgets"]["mobile"]
        self.assertEqual(audio(data)[0], [])

    def test_mobile_only_music_does_not_require_pc(self):
        data = valid_manifest()
        data["target_platforms"] = ["mobile"]
        del data["platform_budgets"]["pc"]
        self.assertEqual(audio(data)[0], [])

    def test_console_noncombat_music_is_valid(self):
        data = valid_manifest()
        data["target_platforms"] = ["console"]
        data["platform_budgets"] = {"console": copy.deepcopy(data["platform_budgets"]["pc"])}
        data["bosses"], data["regional_mythic_companions"] = [], []
        profile = data["music_profiles"][-1]
        data["music_profiles"] = [profile]
        data["priority_order"] = ["exploration"]
        data["overlap_policy"].pop("boss_combat_over_mythic_discovery")
        self.assertEqual(audio(data)[0], [])

    def test_declared_platform_missing_budget_blocks(self):
        data = valid_manifest()
        data["target_platforms"] = ["console"]
        self.assertTrue(any("console" in e for e in audio(data)[0]))

    def test_unknown_platform_does_not_default_to_pc_or_mobile(self):
        data = valid_manifest()
        data["target_platforms"] = []
        self.assertTrue(any("nonempty" in e for e in audio(data)[0]))

    def test_undecided_platforms_remain_undecided(self):
        data = valid_technology()
        data["platform_decision"] = {"status": "undecided", "selected_targets": []}
        self.assertEqual(audit_technology(data)[0], [])

    def test_unapproved_platform_selection_is_blocked(self):
        data = valid_technology()
        data["platform_decision"] = {"status": "undecided", "selected_targets": ["mobile"]}
        self.assertTrue(any("undecided platform" in e for e in audit_technology(data)[0]))

    def test_approved_platform_requires_explicit_target(self):
        data = valid_technology()
        data["platform_decision"] = {"status": "approved", "selected_targets": []}
        self.assertTrue(any("approved/locked platform" in e for e in audit_technology(data)[0]))


if __name__ == "__main__":
    unittest.main()
