import unittest

from scripts.adaptive_music_audit import audit


def valid_manifest():
    return {
        "target_platforms": ["pc", "mobile"],
        "music_profiles": [
            {"music_profile_id": "boss_intro", "event_type": "boss_intro", "cue_id": "cue.bi",
             "priority_tier": "boss_intro", "loop_policy": "one_shot",
             "transition_profile_id": "tr.bi", "asset_rights": "original"},
            {"music_profile_id": "boss_combat", "event_type": "boss_combat", "cue_id": "cue.bc",
             "priority_tier": "boss_combat", "loop_policy": "loop",
             "transition_profile_id": "tr.bc", "asset_rights": "original"},
            {"music_profile_id": "boss_phase", "event_type": "boss_phase", "cue_id": "cue.bp",
             "priority_tier": "boss_combat", "loop_policy": "layer",
             "transition_profile_id": "tr.bp", "asset_rights": "original"},
            {"music_profile_id": "boss_victory", "event_type": "boss_victory", "cue_id": "cue.bv",
             "priority_tier": "boss_intro", "loop_policy": "one_shot",
             "transition_profile_id": "tr.bv", "asset_rights": "original"},
            {"music_profile_id": "pet_discovery", "event_type": "mythic_discovery", "cue_id": "cue.pd",
             "priority_tier": "mythic_discovery", "loop_policy": "one_shot",
             "transition_profile_id": "tr.pd", "asset_rights": "original"},
            {"music_profile_id": "pet_reveal", "event_type": "mythic_reveal", "cue_id": "cue.pr",
             "priority_tier": "mythic_reveal", "loop_policy": "loop",
             "transition_profile_id": "tr.pr", "asset_rights": "original"},
            {"music_profile_id": "pet_encounter", "event_type": "mythic_encounter", "cue_id": "cue.pe",
             "priority_tier": "mythic_reveal", "loop_policy": "loop",
             "transition_profile_id": "tr.pe", "asset_rights": "original"},
            {"music_profile_id": "exploration", "event_type": "exploration", "cue_id": "cue.ex",
             "priority_tier": "exploration", "loop_policy": "loop",
             "transition_profile_id": "tr.ex", "asset_rights": "original"}
        ],
        "bosses": [{"boss_id": "boss.final", "phase_count": 2,
                    "music_profile_ids": {"intro": "boss_intro", "combat": "boss_combat",
                                          "phase": "boss_phase", "victory": "boss_victory"}}],
        "regional_mythic_companions": [{"pet_id": "pet.mythic",
                    "music_profile_ids": {"discovery": "pet_discovery", "reveal": "pet_reveal",
                                          "encounter": "pet_encounter"}}],
        "priority_order": ["critical_cutscene", "boss_combat", "boss_intro", "mythic_reveal",
                           "mythic_discovery", "ordinary_battle", "regional_event", "exploration"],
        "overlap_policy": {"boss_combat_over_mythic_discovery": True,
                           "lower_priority_action": "defer", "revalidate_before_resume": True},
        "transitions": [
            {"from_state": "EXPLORATION", "to_state": "BOSS_INTRO", "transition_profile_id": "tr.bi", "sync_mode": "bar", "crossfade_seconds": 1.2},
            {"from_state": "BOSS_INTRO", "to_state": "BOSS_COMBAT", "transition_profile_id": "tr.bc", "sync_mode": "bar", "crossfade_seconds": 1.0},
            {"from_state": "BOSS_COMBAT", "to_state": "BOSS_PHASE_2", "transition_profile_id": "tr.bp", "sync_mode": "phrase", "crossfade_seconds": 1.0},
            {"from_state": "BOSS_COMBAT", "to_state": "BOSS_VICTORY", "transition_profile_id": "tr.bv", "sync_mode": "bar", "crossfade_seconds": 1.2},
            {"from_state": "EXPLORATION", "to_state": "MYTHIC_DISCOVERY", "transition_profile_id": "tr.pd", "sync_mode": "instant_stinger", "crossfade_seconds": 0.0},
            {"from_state": "MYTHIC_DISCOVERY", "to_state": "MYTHIC_REVEAL", "transition_profile_id": "tr.pr", "sync_mode": "bar", "crossfade_seconds": 1.2},
            {"from_state": "MYTHIC_REVEAL", "to_state": "MYTHIC_ENCOUNTER", "transition_profile_id": "tr.pe", "sync_mode": "phrase", "crossfade_seconds": 1.2},
            {"from_state": "BOSS_VICTORY", "to_state": "EXPLORATION", "transition_profile_id": "tr.ex", "sync_mode": "bar", "crossfade_seconds": 2.0}
        ],
        "restore_rules": [{"event_type": "boss_victory", "restore_target": "exploration",
                           "revalidate_world_state": True}],
        "accessibility": {"separate_music_bus": True, "music_volume_control": True,
                          "reduce_dynamic_intensity": True, "mono_compatibility": True},
        "platform_budgets": {
            "pc": {"max_concurrent_layers": 6, "max_loaded_music_mb": 160, "budget_status": "proposed"},
            "mobile": {"max_concurrent_layers": 3, "max_loaded_music_mb": 48, "budget_status": "proposed"}
        }
    }


class AdaptiveMusicAuditTests(unittest.TestCase):
    def test_valid_manifest_passes_with_proposed_budget_warnings(self):
        errors, warnings, summary = audit(valid_manifest())
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 2)
        self.assertEqual(summary["music_profiles"], 8)

    def test_boss_combat_must_outrank_rare_discovery(self):
        data = valid_manifest()
        data["priority_order"].reverse()
        errors, _, _ = audit(data)
        self.assertTrue(any("boss_combat must outrank mythic_discovery" in x for x in errors))

    def test_multiphase_boss_requires_phase_music(self):
        data = valid_manifest()
        del data["bosses"][0]["music_profile_ids"]["phase"]
        errors, _, _ = audit(data)
        self.assertTrue(any("multi-phase Boss requires phase music" in x for x in errors))

    def test_pet_requires_discovery_reveal_and_encounter_music(self):
        data = valid_manifest()
        del data["regional_mythic_companions"][0]["music_profile_ids"]["reveal"]
        errors, _, _ = audit(data)
        self.assertTrue(any("music_profile_ids.reveal is required" in x for x in errors))

    def test_licensed_music_requires_license_reference(self):
        data = valid_manifest()
        data["music_profiles"][0]["asset_rights"] = "licensed"
        errors, _, _ = audit(data)
        self.assertTrue(any("licensed asset requires license_ref" in x for x in errors))

    def test_profile_transition_must_resolve(self):
        data = valid_manifest()
        data["transitions"] = []
        errors, _, _ = audit(data)
        self.assertTrue(any("transition_profile_id does not resolve" in x for x in errors))

    def test_restore_rule_must_resolve_to_profile(self):
        data = valid_manifest()
        data["restore_rules"][0]["restore_target"] = "missing"
        errors, _, _ = audit(data)
        self.assertTrue(any("restore_target does not resolve" in x for x in errors))

    def test_both_declared_platform_budgets_are_required(self):
        data = valid_manifest()
        del data["platform_budgets"]["mobile"]
        errors, _, _ = audit(data)
        self.assertTrue(any("platform_budgets.mobile is required" in x for x in errors))


if __name__ == "__main__":
    unittest.main()

