#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit GDD Forge project technology profiles and scope baselines."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

TECH_STATUS = {"undecided", "proposed", "approved", "locked"}
TECH_BASIS = {"undecided", "user_selected", "existing_project", "evaluated_recommendation"}
SCOPE_STATUS = {"candidate", "in_scope", "deferred", "merged", "removed"}
PRIORITIES = {"P0", "P1", "P2", "P3"}
SCOPE_ACTIONS = {"keep", "reuse", "merge", "prototype", "defer", "remove",
                 "approve_budget_increase", "replace"}


def audit_technology(data):
    errors, warnings = [], []
    if not isinstance(data, dict):
        return ["technology profile must be an object"], warnings, {}

    def require(ok, message):
        if not ok:
            errors.append(message)

    project = data.get("project", {})
    requirements = data.get("requirements", {})
    decision = data.get("decision", {})
    candidates = data.get("candidates", [])
    adapters = data.get("adapters", [])
    require(isinstance(project, dict) and bool(project.get("project_id")),
            "project.project_id is required")
    require(isinstance(requirements, dict), "requirements must be an object")
    require(isinstance(decision, dict), "decision must be an object")
    require(isinstance(candidates, list), "candidates must be a list")
    require(isinstance(adapters, list), "adapters must be a list")
    if not isinstance(decision, dict) or not isinstance(candidates, list) or not isinstance(adapters, list):
        return errors, warnings, {}

    status = decision.get("status")
    basis = decision.get("selection_basis")
    selected = decision.get("selected_candidate_id")
    require(isinstance(status, str) and status in TECH_STATUS,
            f"decision.status must be one of {sorted(TECH_STATUS)}")
    require(isinstance(basis, str) and basis in TECH_BASIS,
            f"decision.selection_basis must be one of {sorted(TECH_BASIS)}")
    if not isinstance(status, str) or not isinstance(basis, str):
        return errors, warnings, {}

    platform = data.get("platform_decision")
    if "platform_decision" in data:
        require(isinstance(platform, dict), "platform_decision must be an object")
        if isinstance(platform, dict):
            platform_status = platform.get("status")
            targets = platform.get("selected_targets", [])
            valid_status = isinstance(platform_status, str) and platform_status in TECH_STATUS
            require(valid_status, "platform_decision.status is invalid")
            valid_targets = (isinstance(targets, list)
                             and all(isinstance(t, str) and t.strip() for t in targets))
            require(valid_targets, "platform selected_targets must be a string list")
            if valid_targets:
                require(len(targets) == len(set(targets)), "duplicate selected platform targets")
                if platform_status == "undecided":
                    require(not targets, "undecided platform decision must not select targets")
                if valid_status and platform_status in {"approved", "locked"}:
                    require(bool(targets), "approved/locked platform decision requires targets")

    candidate_index = {}
    for i, candidate in enumerate(candidates):
        require(isinstance(candidate, dict), f"candidates[{i}] must be an object")
        if not isinstance(candidate, dict):
            continue
        candidate_id = candidate.get("candidate_id")
        require(isinstance(candidate_id, str) and bool(candidate_id.strip()),
                f"candidates[{i}].candidate_id is required")
        if isinstance(candidate_id, str) and candidate_id:
            require(candidate_id not in candidate_index, f"duplicate candidate_id {candidate_id}")
            candidate_index[candidate_id] = candidate
        require(bool(candidate.get("label")), f"{candidate_id or i}: label is required")
        require(bool(candidate.get("fit_summary")), f"{candidate_id or i}: fit_summary is required")
        require(isinstance(candidate.get("risks"), list), f"{candidate_id or i}: risks must be a list")

    if status in {"approved", "locked"}:
        require(isinstance(selected, str) and selected in candidate_index,
                "approved/locked technology decision must select a declared candidate")
        require(bool(decision.get("rationale")), "approved/locked technology decision requires rationale")
        require(basis != "undecided", "approved/locked decision cannot have undecided selection_basis")
    elif status == "undecided":
        require(selected in (None, ""), "undecided technology profile must not select a candidate")
        if candidates:
            warnings.append("technology is undecided; candidate list is exploratory, not an approved stack")
    elif status == "proposed" and selected:
        require(selected in candidate_index, "proposed selected_candidate_id does not resolve")

    if basis == "evaluated_recommendation" and status in {"proposed", "approved", "locked"}:
        require(len(candidate_index) >= 2,
                "evaluated_recommendation should compare at least two candidates or change selection_basis")
        require(bool(decision.get("rationale")), "evaluated recommendation requires decision rationale")

    adapter_ids = set()
    for i, adapter in enumerate(adapters):
        require(isinstance(adapter, dict), f"adapters[{i}] must be an object")
        if not isinstance(adapter, dict):
            continue
        adapter_id = adapter.get("adapter_id")
        require(isinstance(adapter_id, str) and bool(adapter_id),
                f"adapters[{i}].adapter_id is required")
        if adapter_id:
            require(adapter_id not in adapter_ids, f"duplicate adapter_id {adapter_id}")
            adapter_ids.add(adapter_id)
        candidate_id = adapter.get("candidate_id")
        require(candidate_id in candidate_index,
                f"{adapter_id or i}: adapter candidate_id {candidate_id!r} does not resolve")
        if adapter.get("status") == "selected":
            require(bool(selected), f"{adapter_id or i}: selected adapter requires an approved/proposed candidate")
            if selected:
                require(candidate_id == selected,
                        f"{adapter_id or i}: selected adapter must match the selected technology candidate")

    summary = {
        "project_id": project.get("project_id") if isinstance(project, dict) else None,
        "decision_status": status,
        "selection_basis": basis,
        "selected_candidate_id": selected,
        "candidate_count": len(candidate_index),
        "adapter_count": len(adapters)
    }
    return errors, warnings, summary


def audit_scope(data):
    errors, warnings = [], []

    def require(ok, message):
        if not ok:
            errors.append(message)

    project = data.get("project", {})
    baseline = data.get("baseline", {})
    dimensions = data.get("budget_dimensions", [])
    items = data.get("items", [])
    decisions = data.get("decisions", [])
    require(isinstance(project, dict) and bool(project.get("project_id")),
            "project.project_id is required")
    require(isinstance(baseline, dict) and bool(baseline.get("baseline_id")),
            "baseline.baseline_id is required")
    require(isinstance(dimensions, list), "budget_dimensions must be a list")
    require(isinstance(items, list), "items must be a list")
    require(isinstance(decisions, list), "decisions must be a list")
    if not all(isinstance(x, list) for x in (dimensions, items, decisions)):
        return errors, warnings, {}

    def index_rows(rows, key, label):
        result = {}
        for i, row in enumerate(rows):
            require(isinstance(row, dict), f"{label}[{i}] must be an object")
            if not isinstance(row, dict):
                continue
            value = row.get(key)
            require(isinstance(value, str) and bool(value.strip()), f"{label}[{i}] requires {key}")
            if isinstance(value, str) and value:
                require(value not in result, f"duplicate {label} {key}: {value}")
                result[value] = row
        return result

    dimension_index = index_rows(dimensions, "dimension_id", "budget dimension")
    item_index = index_rows(items, "item_id", "scope item")
    decision_index = index_rows(decisions, "decision_id", "decision")

    for dimension_id, row in dimension_index.items():
        base, proposed = row.get("baseline_value"), row.get("proposed_value")
        for key, value in (("baseline_value", base), ("proposed_value", proposed)):
            require(isinstance(value, (int, float)) and not isinstance(value, bool) and value >= 0,
                    f"{dimension_id}: {key} must be a non-negative number")
        threshold = row.get("review_threshold_percent")
        if threshold is not None:
            require(isinstance(threshold, (int, float)) and not isinstance(threshold, bool) and threshold >= 0,
                    f"{dimension_id}: review_threshold_percent must be non-negative")
        if (isinstance(base, (int, float)) and not isinstance(base, bool) and
                isinstance(proposed, (int, float)) and not isinstance(proposed, bool) and
                proposed > base and isinstance(threshold, (int, float))):
            denominator = base if base > 0 else 1
            increase = (proposed - base) / denominator * 100
            approved = any(d.get("dimension_id") == dimension_id and
                           d.get("action") == "approve_budget_increase" and
                           d.get("approved") is True for d in decisions if isinstance(d, dict))
            if increase > threshold and not approved:
                warnings.append(
                    f"{dimension_id}: proposed budget increases by {increase:.1f}% "
                    f"(project threshold {threshold:.1f}%) without an approved scope decision"
                )

    graph = defaultdict(list)
    active_names = {}
    status_counts, priority_counts = Counter(), Counter()
    for item_id, row in item_index.items():
        status, priority = row.get("status"), row.get("priority")
        require(status in SCOPE_STATUS, f"{item_id}: invalid status {status!r}")
        require(priority in PRIORITIES, f"{item_id}: invalid priority {priority!r}")
        status_counts[status] += 1
        priority_counts[priority] += 1
        if status == "in_scope":
            require(bool(row.get("rationale")), f"{item_id}: in_scope item requires rationale")
        if status == "merged":
            target = row.get("merge_into")
            require(bool(target), f"{item_id}: merged item requires merge_into")
            if target:
                require(target in item_index, f"{item_id}: merge target {target!r} does not resolve")
        reuse_of = row.get("reuse_of")
        if reuse_of:
            require(reuse_of in item_index, f"{item_id}: reuse_of {reuse_of!r} does not resolve")
        deps = row.get("dependencies", [])
        require(isinstance(deps, list), f"{item_id}: dependencies must be a list")
        for dep in deps if isinstance(deps, list) else []:
            require(dep in item_index, f"{item_id}: unknown dependency {dep!r}")
            if dep in item_index:
                graph[item_id].append(dep)
        for score_key in ("player_value", "uniqueness", "reuse_value", "implementation_cost"):
            score = row.get(score_key)
            if score is not None:
                require(isinstance(score, int) and not isinstance(score, bool) and 1 <= score <= 5,
                        f"{item_id}: {score_key} must be an integer from 1 to 5")
        if status in {"candidate", "in_scope"}:
            signature = (str(row.get("category", "")).strip().lower(),
                         " ".join(str(row.get("name", "")).strip().lower().split()))
            if all(signature):
                if signature in active_names:
                    warnings.append(
                        f"{item_id}: possible duplicate of {active_names[signature]} "
                        "(same normalized category and name); confirm merge or variant intent"
                    )
                else:
                    active_names[signature] = item_id

    for decision_id, row in decision_index.items():
        action = row.get("action")
        require(action in SCOPE_ACTIONS, f"{decision_id}: invalid action {action!r}")
        item_id, dimension_id = row.get("item_id"), row.get("dimension_id")
        if item_id:
            require(item_id in item_index, f"{decision_id}: item_id {item_id!r} does not resolve")
        if dimension_id:
            require(dimension_id in dimension_index, f"{decision_id}: dimension_id {dimension_id!r} does not resolve")
        if action == "approve_budget_increase":
            require(bool(dimension_id), f"{decision_id}: approve_budget_increase requires dimension_id")
            require(row.get("approved") is True, f"{decision_id}: budget increase approval must be explicit")

    visiting, visited, cycle_nodes = set(), set(), set()
    def visit(node):
        if node in visiting:
            cycle_nodes.add(node)
            return
        if node in visited:
            return
        visiting.add(node)
        for child in graph.get(node, []):
            visit(child)
        visiting.remove(node)
        visited.add(node)
    for node in graph:
        visit(node)
    if cycle_nodes:
        warnings.append("dependency cycle detected involving: " + ", ".join(sorted(cycle_nodes)))

    summary = {
        "project_id": project.get("project_id") if isinstance(project, dict) else None,
        "baseline_id": baseline.get("baseline_id") if isinstance(baseline, dict) else None,
        "budget_dimensions": len(dimension_index),
        "items": len(item_index),
        "status_counts": dict(status_counts),
        "priority_counts": dict(priority_counts),
        "decisions": len(decision_index),
        "universal_content_caps": False
    }
    return errors, warnings, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", required=True, choices=("technology", "scope"))
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--fail-on-warnings", action="store_true")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"errors": [str(exc)], "warnings": [], "summary": {}}, ensure_ascii=False, indent=2))
        return 2
    audit_fn = audit_technology if args.kind == "technology" else audit_scope
    errors, warnings, summary = audit_fn(data)
    print(json.dumps({"errors": errors, "warnings": warnings, "summary": summary},
                     ensure_ascii=False, indent=2))
    return 1 if errors or (warnings and args.fail_on_warnings) else 0


if __name__ == "__main__":
    raise SystemExit(main())

