"""Applicability does not excuse malformed data or unresolved supplied references."""
import copy
import unittest

from scripts.adaptive_music_audit import audit as audio
from scripts.content_coverage_audit import audit as coverage
from scripts.presentation_audit import audit as presentation
from scripts.project_profile_audit import audit_technology
from scripts.tests.test_adaptive_music_audit import valid_manifest as music_manifest
from scripts.tests.test_content_coverage_audit import valid_manifest as coverage_manifest
from scripts.tests.test_presentation_audit import minimal_presentation
from scripts.tests.test_project_profile_audit import valid_technology


class AuditBoundaryTests(unittest.TestCase):
    def test_custom_audio_tiers_preserve_actual_event_priority(self):
        data = music_manifest()
        mapping = {"boss_combat": "low", "mythic_discovery": "high"}
        for profile in data["music_profiles"]:
            profile["priority_tier"] = mapping.get(profile["priority_tier"], profile["priority_tier"])
        data["priority_order"] = [mapping.get(tier, tier) for tier in data["priority_order"]]
        data["priority_order"].remove("high")
        data["priority_order"].insert(0, "high")
        self.assertTrue(any("outrank" in e for e in audio(data)[0]))
        data["priority_order"].remove("low")
        data["priority_order"].insert(0, "low")
        self.assertEqual(audio(data)[0], [])

    def test_console_budget_is_counted(self):
        data = music_manifest()
        data["target_platforms"] = ["console"]
        data["platform_budgets"] = {"console": data["platform_budgets"]["pc"]}
        self.assertEqual(audio(data)[2]["platform_budgets"], 1)

    def test_optional_music_links_cannot_hide_dangling_profiles(self):
        data = music_manifest()
        data["regional_mythic_companions"][0]["music_profile_ids"]["capture"] = "missing"
        self.assertTrue(any("capture" in e and "does not resolve" in e for e in audio(data)[0]))
        data["regional_mythic_companions"][0]["music_profile_ids"]["capture"] = "pet_reveal"
        self.assertEqual(audio(data)[0], [])

    def test_supplied_event_references_resolve_in_either_resolution_mode(self):
        data = coverage_manifest()
        event = data["world_events"][0]
        event.update(resolution_kind="project_trigger", resolution_trigger_id="repair",
                     permanent_resolution=True, resolution_boss_id="missing")
        data["resolution_trigger_ids"] = ["repair"]
        self.assertTrue(any("resolution_boss_id" in e for e in coverage(data)[0]))
        event.update(resolution_kind="boss_defeat", resolution_boss_id="b1",
                     resolution_trigger_id="missing")
        self.assertTrue(any("resolution_trigger_id" in e for e in coverage(data)[0]))

    def test_presentation_supplied_boss_reference_must_resolve(self):
        data = minimal_presentation()
        data["resolution_trigger_ids"] = ["repair"]
        data["world_events"] = [{"id": "storm", "active_minutes": 2, "cooldown_minutes": 3,
            "resolution_kind": "project_trigger", "resolution_trigger_id": "repair",
            "resolution_boss_id": "missing", "permanent_resolution": True,
            "timer_basis": "simulation_world_minutes", "pause_during": []}]
        self.assertTrue(any("resolution_boss_id" in e for e in presentation(data)[0]))
        data["world_events"][0].update(resolution_kind="boss_defeat",
            resolution_trigger_id="missing", resolved_on_boss_defeat=True)
        self.assertTrue(any("resolution_trigger_id" in e for e in presentation(data)[0]))

    def test_disabled_empty_presentation_objects_are_valid(self):
        data = minimal_presentation()
        data.update(equipment_display_rules={}, artifact_rarity_aura={}, pet_realm_aura={})
        self.assertEqual(presentation(data)[0], [])

    def test_explicit_null_platform_decision_is_invalid(self):
        data = valid_technology()
        data["platform_decision"] = None
        self.assertTrue(any("platform_decision" in e for e in audit_technology(data)[0]))

    def test_malformed_root_and_containers_report_errors(self):
        fixtures = [(audio, music_manifest(), "music_profiles"),
                    (coverage, coverage_manifest(), "regions"),
                    (presentation, minimal_presentation(), "equipment_display_rules"),
                    (audit_technology, valid_technology(), "platform_decision")]
        for audit, fixture, field in fixtures:
            for bad in (None, [], "bad", 3):
                with self.subTest(audit=audit.__module__, root=bad):
                    self.assertTrue(audit(bad)[0])
            for bad in (None, "bad", 3):
                with self.subTest(audit=audit.__module__, field=field, value=bad):
                    data = copy.deepcopy(fixture)
                    data[field] = bad
                    self.assertTrue(audit(data)[0])

    def test_malformed_nested_fields_report_errors(self):
        cases = [
            (audio, music_manifest, ("music_profiles", 0, "event_type"), []),
            (audio, music_manifest, ("music_profiles", 0, "priority_tier"), {}),
            (audio, music_manifest, ("priority_order",), [[]]),
            (audio, music_manifest, ("bosses", 0, "music_profile_ids"), None),
            (audio, music_manifest, ("platform_budgets", "pc"), None),
            (coverage, coverage_manifest, ("regions", 0, "final_boss_id"), []),
            (coverage, coverage_manifest, ("world_events", 0, "resolution_kind"), []),
            (coverage, coverage_manifest, ("world_events", 0, "active_minutes"), "soon"),
            (presentation, minimal_presentation, ("rarity_grades",), [[]]),
            (presentation, minimal_presentation, ("artifact_rarity_aura",), {"rare": None}),
            (presentation, minimal_presentation, ("world_events",), [None]),
            (presentation, minimal_presentation, ("rarity_grades",), []),
            (presentation, minimal_presentation, ("required_traversal_modes",), ["FOOT", "FOOT"]),
            (audit_technology, valid_technology, ("platform_decision",), {"status": [], "selected_targets": []}),
        ]
        for audit, factory, path, bad in cases:
            with self.subTest(audit=audit.__module__, field=path):
                data = factory()
                target = data
                for part in path[:-1]:
                    target = target[part]
                target[path[-1]] = bad
                self.assertTrue(audit(data)[0])


if __name__ == "__main__":
    unittest.main()
