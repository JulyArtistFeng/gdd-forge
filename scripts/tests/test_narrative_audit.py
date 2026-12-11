import unittest

from scripts.narrative_audit import audit


def valid_manifest():
    chapter = {
        "chapter_id": "ch1", "entry_state": "arrive", "player_goal": "investigate",
        "opposition": "local conflict", "escalation": "evidence is destroyed",
        "reveal": "the seal is failing", "choice": "save witness or evidence",
        "cost": "one resource lost", "aftermath": "witness survives",
        "exit_hook": "the next clue points north", "non_boss_conflict": "rescue under pressure",
        "relationship_change": "ally begins to trust player", "conflict_type": "investigation",
        "emotional_register": "unease", "scene_ids": ["s1"]
    }
    return {
        "story_bible": {"theme_question": "order or freedom?", "world_canon_ref": "canon.md",
                        "protagonist_arc": "learn to choose", "antagonist_plan": "independent plan",
                        "continuity_ledger_ref": "ledger.csv", "ending_states": ["order", "freedom"]},
        "chapters": [chapter],
        "scenes": [{"scene_id": "s1", "chapter_id": "ch1", "purpose": "reveal clue",
                    "entry_state": "arrive", "turn": "witness lies", "consequence": "trust changes",
                    "exit_state": "clue found"}],
        "quests": [{"quest_id": "q1", "quest_type": "character_story", "trigger": "meet ally",
                    "objective_contract": "learn why ally hid map", "fail_state": "ally leaves",
                    "main_story_links": ["ch1"], "miss_compensation": "archived letter",
                    "choice_points": [{"choice_id": "c1", "immediate_feedback": "ally reacts",
                                       "delayed_feedback": "later scene changes"}]}],
        "characters": [{"character_id": "npc1", "has_dialogue": True,
                        "voice_profile": {"sentence_rhythm": "short", "vocabulary": "practical",
                                          "address_terms": "formal", "avoidances": "no metaphors",
                                          "knowledge_boundary": "knows only local events"},
                        "dialogue_sample_lines": [f"line {i}" for i in range(12)]}],
        "localization": {"source_key_count": 10, "target_key_count": 10,
                         "placeholder_mismatch_count": 0, "native_review_status": "passed",
                         "read_aloud_status": "passed"}
    }


class NarrativeAuditTests(unittest.TestCase):
    def test_valid_manifest_passes(self):
        errors, warnings, summary = audit(valid_manifest())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(summary["chapters"], 1)

    def test_chapter_requires_non_boss_conflict(self):
        data = valid_manifest()
        data["chapters"][0]["non_boss_conflict"] = ""
        errors, _, _ = audit(data)
        self.assertTrue(any("non_boss_conflict is required" in x for x in errors))

    def test_quest_prerequisite_cycle_is_blocked(self):
        data = valid_manifest()
        data["quests"].append({"quest_id": "q2", "quest_type": "economy",
                               "trigger": "x", "objective_contract": "x", "fail_state": "x",
                               "prerequisite_quest_ids": ["q1"]})
        data["quests"][0]["prerequisite_quest_ids"] = ["q2"]
        errors, _, _ = audit(data)
        self.assertTrue(any("quest prerequisite cycle" in x for x in errors))

    def test_short_voice_sample_is_warning_not_false_pass(self):
        data = valid_manifest()
        data["characters"][0]["dialogue_sample_lines"] = ["one", "two"]
        errors, warnings, _ = audit(data)
        self.assertEqual(errors, [])
        self.assertTrue(any("only 2 dialogue sample lines" in x for x in warnings))

    def test_localization_key_mismatch_is_blocked(self):
        data = valid_manifest()
        data["localization"]["target_key_count"] = 9
        errors, _, _ = audit(data)
        self.assertTrue(any("key counts do not match" in x for x in errors))


if __name__ == "__main__":
    unittest.main()

