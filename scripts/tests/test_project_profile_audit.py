import re
import unittest
from pathlib import Path

from scripts.project_profile_audit import audit_scope, audit_technology


def valid_technology():
    return {
        "project": {"project_id": "p1", "name": "Sample", "stage": "concept"},
        "requirements": {"target_platforms": ["desktop"]},
        "decision": {"status": "undecided", "selected_candidate_id": None,
                     "selection_basis": "undecided", "rationale": "Not selected yet."},
        "candidates": [
            {"candidate_id": "a", "label": "Candidate A", "fit_summary": "Possible fit.", "risks": []},
            {"candidate_id": "b", "label": "Candidate B", "fit_summary": "Alternative.", "risks": []}
        ],
        "adapters": []
    }


def valid_scope():
    return {
        "project": {"project_id": "p1", "name": "Sample", "stage": "prototype"},
        "baseline": {"baseline_id": "b1", "status": "draft", "date": "2026-12-11"},
        "budget_dimensions": [
            {"dimension_id": "creatures", "label": "Creature archetypes", "unit": "archetype",
             "baseline_value": 9, "proposed_value": 9, "review_threshold_percent": 20}
        ],
        "items": [
            {"item_id": "core", "category": "system", "name": "Core loop", "status": "in_scope",
             "priority": "P0", "rationale": "Required core experience.", "dependencies": []},
            {"item_id": "rare", "category": "identity", "name": "Rare identity", "status": "in_scope",
             "priority": "P1", "rationale": "Reuse existing creature.", "reuse_of": "core",
             "dependencies": ["core"]},
            {"item_id": "extra", "category": "feature", "name": "Extra feature", "status": "deferred",
             "priority": "P3", "rationale": "Later phase.", "dependencies": []}
        ],
        "decisions": []
    }


class TechnologyProfileAuditTests(unittest.TestCase):
    def test_undecided_profile_does_not_force_a_stack(self):
        errors, warnings, summary = audit_technology(valid_technology())
        self.assertEqual(errors, [])
        self.assertEqual(summary["decision_status"], "undecided")
        self.assertEqual(len(warnings), 1)

    def test_approved_profile_requires_selected_candidate(self):
        data = valid_technology()
        data["decision"]["status"] = "approved"
        data["decision"]["selection_basis"] = "user_selected"
        errors, _, _ = audit_technology(data)
        self.assertTrue(any("must select a declared candidate" in x for x in errors))

    def test_approved_user_selected_stack_is_valid(self):
        data = valid_technology()
        data["decision"].update({"status": "approved", "selected_candidate_id": "a",
                                 "selection_basis": "user_selected", "rationale": "User selected."})
        errors, _, _ = audit_technology(data)
        self.assertEqual(errors, [])

    def test_recommendation_compares_multiple_candidates(self):
        data = valid_technology()
        data["decision"].update({"status": "proposed", "selection_basis": "evaluated_recommendation",
                                 "selected_candidate_id": "a", "rationale": "Initial evaluation."})
        data["candidates"] = data["candidates"][:1]
        errors, _, _ = audit_technology(data)
        self.assertTrue(any("at least two candidates" in x for x in errors))

    def test_adapter_must_reference_candidate(self):
        data = valid_technology()
        data["adapters"] = [{"adapter_id": "adapter-1", "candidate_id": "missing",
                             "adapter_type": "engine", "status": "candidate"}]
        errors, _, _ = audit_technology(data)
        self.assertTrue(any("does not resolve" in x for x in errors))


class ScopeAuditTests(unittest.TestCase):
    def test_valid_project_specific_baseline_passes(self):
        errors, warnings, summary = audit_scope(valid_scope())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertEqual(summary["items"], 3)

    def test_no_universal_content_cap_is_imposed(self):
        data = valid_scope()
        data["budget_dimensions"][0]["baseline_value"] = 900
        data["budget_dimensions"][0]["proposed_value"] = 900
        errors, _, _ = audit_scope(data)
        self.assertEqual(errors, [])

    def test_missing_dependency_fails(self):
        data = valid_scope()
        data["items"][0]["dependencies"] = ["missing"]
        errors, _, _ = audit_scope(data)
        self.assertTrue(any("unknown dependency" in x for x in errors))

    def test_budget_growth_uses_project_defined_threshold(self):
        data = valid_scope()
        data["budget_dimensions"][0]["proposed_value"] = 12
        errors, warnings, _ = audit_scope(data)
        self.assertEqual(errors, [])
        self.assertTrue(any("without an approved scope decision" in x for x in warnings))

    def test_approved_budget_change_is_recorded(self):
        data = valid_scope()
        data["budget_dimensions"][0]["proposed_value"] = 12
        data["decisions"] = [{"decision_id": "d1", "dimension_id": "creatures",
                              "action": "approve_budget_increase", "rationale": "Approved tradeoff.",
                              "approved": True}]
        errors, warnings, _ = audit_scope(data)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_merged_item_requires_a_resolved_target(self):
        data = valid_scope()
        data["items"][2]["status"] = "merged"
        data["items"][2]["merge_into"] = "not-there"
        errors, _, _ = audit_scope(data)
        self.assertTrue(any("merge target" in x for x in errors))


class CorePolicyTests(unittest.TestCase):
    def test_core_skill_is_technology_neutral(self):
        text = Path("SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Technology-neutral project architecture", text)
        self.assertIn("Do not silently select or lock an engine", text)
        for name in ("Godot", "Unity", "Unreal Engine", "GameMaker"):
            self.assertIsNone(re.search(r"\b" + re.escape(name) + r"\b", text, re.IGNORECASE))

    def test_scope_management_is_in_core_workflow(self):
        text = Path("SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("scope and ai deliverability gate", text)
        self.assertIn("reuse/merge/defer", text)
        self.assertIn("there are no universal limits", text)

    def test_pstack_task_routing_is_in_core_workflow(self):
        text = Path("SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("pstack-derived task routing", text)
        self.assertIn("never copy cursor-specific commands", text)


if __name__ == "__main__":
    unittest.main()

