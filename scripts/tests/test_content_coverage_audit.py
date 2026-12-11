import unittest

from scripts.content_coverage_audit import audit


def valid_manifest():
    return {
        "regions": [
            {"region_id": "r1", "final_boss_id": "b1", "regional_mythic_pet_ids": ["p1"], "regional_event_id": "e1"}
        ],
        "bosses": [
            {"boss_id": "b1", "origin_type": "cultivator", "encounter_role": "regional_final",
             "mechanic_profile_id": "m1", "telegraph_profile_id": "t1", "counterplay_profile_id": "c1"},
            {"boss_id": "b2", "origin_type": "spirit", "encounter_role": "secret_realm",
             "mechanic_profile_id": "m2", "telegraph_profile_id": "t2", "counterplay_profile_id": "c2"}
        ],
        "regional_mythic_pets": [
            {"pet_id": "p1", "identity_class": "regional_mythic", "mutation_state": "baseline",
             "exclusive_region_id": "r1", "visual_profile_id": "v1", "growth_profile_id": "g1",
             "signature_skill_id": "s1"}
        ],
        "secret_realms": [
            {"realm_id": "sr1", "boss_id": "b2", "boss_encounter_guaranteed": False}
        ],
        "world_events": [
            {"event_id": "e1", "region_id": "r1", "resolution_boss_id": "b1",
             "resolved_on_boss_defeat": True, "timer_basis": "active_exploration_minutes",
             "pause_during": ["battle"], "active_minutes": 10, "cooldown_minutes": 30}
        ]
    }


class CoverageAuditTests(unittest.TestCase):
    def test_valid_manifest_passes_with_avoidable_boss_warning(self):
        errors, warnings, summary = audit(valid_manifest())
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)
        self.assertEqual(summary["unique_bosses"], 2)

    def test_every_region_requires_mythic_pet(self):
        data = valid_manifest()
        data["regions"][0]["regional_mythic_pet_ids"] = []
        errors, _, _ = audit(data)
        self.assertTrue(any("at least one regional_mythic_pet_id" in x for x in errors))

    def test_secret_realm_requires_boss_profile_even_if_avoidable(self):
        data = valid_manifest()
        data["secret_realms"][0]["boss_id"] = "missing"
        errors, _, _ = audit(data)
        self.assertTrue(any("every secret realm must reference" in x for x in errors))

    def test_mutation_is_independent_and_profiled(self):
        data = valid_manifest()
        data["regional_mythic_pets"][0]["mutation_state"] = "mutated"
        errors, _, _ = audit(data)
        self.assertTrue(any("requires mutation_profile_id" in x for x in errors))

    def test_event_resolution_boss_matches_region_final_boss(self):
        data = valid_manifest()
        data["world_events"][0]["resolution_boss_id"] = "b2"
        errors, _, _ = audit(data)
        self.assertTrue(any("must match its region final_boss_id" in x for x in errors))


if __name__ == "__main__":
    unittest.main()

