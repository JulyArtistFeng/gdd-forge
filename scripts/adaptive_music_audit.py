#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit adaptive-music references, priorities, transitions and platform budgets.

A structural PASS does not prove emotional fit or audible playback in a real build.
"""
import argparse
import json
from pathlib import Path


def audit(data):
    errors, warnings = [], []

    def require(ok, message):
        if not ok:
            errors.append(message)

    if not isinstance(data, dict):
        return ["manifest must be an object"], warnings, {}

    def check_types(row, fields, label):
        for field, kinds in fields.items():
            if field in row and type(row[field]) not in (kinds if isinstance(kinds, tuple) else (kinds,)):
                errors.append(f"{label}.{field} has invalid type")

    def string_list(value, label):
        require(isinstance(value, list) and all(isinstance(x, str) for x in value),
                f"{label} must be a string list")

    rows = {
        "music_profiles": {key: str for key in ("music_profile_id", "event_type", "cue_id",
            "priority_tier", "loop_policy", "transition_profile_id", "asset_rights", "license_ref")},
        "bosses": {"boss_id": str, "phase_count": int, "music_profile_ids": dict},
        "regional_mythic_companions": {"pet_id": str, "music_profile_ids": dict},
        "transitions": {"from_state": str, "to_state": str, "transition_profile_id": str,
                        "sync_mode": str, "crossfade_seconds": (int, float)},
        "restore_rules": {"event_type": str, "restore_target": str, "revalidate_world_state": bool},
    }
    for field, fields in rows.items():
        values = data.get(field, [])
        if not isinstance(values, list):
            errors.append(f"{field} must be a list")
            continue
        for i, row in enumerate(values):
            label = f"{field}[{i}]"
            if not isinstance(row, dict):
                errors.append(f"{label} must be an object")
                continue
            check_types(row, fields, label)
            links = row.get("music_profile_ids")
            if isinstance(links, dict):
                require(all(isinstance(x, str) for x in links.values()),
                        f"{label}.music_profile_ids must contain string references")
    for field in ("priority_order", "target_platforms"):
        if field in data:
            string_list(data[field], field)
    check_types(data, {"overlap_policy": dict, "accessibility": dict, "platform_budgets": dict}, "manifest")
    overlap = data.get("overlap_policy")
    if isinstance(overlap, dict):
        check_types(overlap, {"lower_priority_action": str}, "overlap_policy")
    budgets = data.get("platform_budgets")
    if isinstance(budgets, dict):
        for platform, budget in budgets.items():
            if not isinstance(budget, dict):
                errors.append(f"platform_budgets.{platform} must be an object")
            else:
                check_types(budget, {"max_concurrent_layers": int,
                    "max_loaded_music_mb": (int, float), "budget_status": str},
                    f"platform_budgets.{platform}")
    if errors:
        return errors, warnings, {}

    profiles = data.get("music_profiles", [])
    bosses = data.get("bosses", [])
    pets = data.get("regional_mythic_companions", [])
    require(bool(profiles), "music_profiles must not be empty")

    index = {}
    for i, profile in enumerate(profiles):
        pid = profile.get("music_profile_id")
        require(bool(pid), f"music_profiles[{i}] is missing music_profile_id")
        if pid:
            require(pid not in index, f"duplicate music_profile_id: {pid}")
            index[pid] = profile
        require(bool(profile.get("cue_id")), f"{pid or i}: cue_id is required")
        require(bool(profile.get("transition_profile_id")),
                f"{pid or i}: transition_profile_id is required")
        require(profile.get("asset_rights") in {"original", "licensed"},
                f"{pid or i}: asset_rights must be original or licensed")
        if profile.get("asset_rights") == "licensed":
            require(bool(profile.get("license_ref")),
                    f"{pid or i}: licensed asset requires license_ref")

    def resolve_profile(entity_id, role, pid, expected_type=None):
        require(pid in index, f"{entity_id}: {role} music profile {pid!r} does not resolve")
        if pid in index and expected_type:
            require(index[pid].get("event_type") == expected_type,
                    f"{entity_id}: {role} profile must use event_type {expected_type}")

    for i, boss in enumerate(bosses):
        bid = boss.get("boss_id", f"boss[{i}]")
        links = boss.get("music_profile_ids", {})
        for role, event_type in (("intro", "boss_intro"), ("combat", "boss_combat"),
                                 ("victory", "boss_victory")):
            require(bool(links.get(role)), f"{bid}: music_profile_ids.{role} is required")
            if links.get(role):
                resolve_profile(bid, role, links[role], event_type)
        if boss.get("phase_count", 1) > 1:
            require(bool(links.get("phase")), f"{bid}: multi-phase Boss requires phase music")
            if links.get("phase"):
                resolve_profile(bid, "phase", links["phase"], "boss_phase")
        for role, profile_id in links.items():
            resolve_profile(bid, role, profile_id)

    for i, pet in enumerate(pets):
        pid = pet.get("pet_id", f"pet[{i}]")
        links = pet.get("music_profile_ids", {})
        for role, event_type in (("discovery", "mythic_discovery"),
                                 ("reveal", "mythic_reveal"),
                                 ("encounter", "mythic_encounter")):
            require(bool(links.get(role)), f"{pid}: music_profile_ids.{role} is required")
            if links.get(role):
                resolve_profile(pid, role, links[role], event_type)
        for role, profile_id in links.items():
            resolve_profile(pid, role, profile_id)

    priority = data.get("priority_order", [])
    declared_events = {profile.get("event_type") for profile in profiles}
    require(len(priority) == len(set(priority)), "priority_order must not contain duplicates")
    for profile in profiles:
        tier = profile.get("priority_tier")
        require(bool(tier) and tier in priority,
                f"priority_order must include declared priority tier {tier!r}")
    combat_tiers = {p.get("priority_tier") for p in profiles if p.get("event_type") == "boss_combat"}
    discovery_tiers = {p.get("priority_tier") for p in profiles if p.get("event_type") == "mythic_discovery"}
    for combat in combat_tiers:
        for discovery in discovery_tiers:
            if combat in priority and discovery in priority:
                require(priority.index(combat) < priority.index(discovery),
                        "boss_combat must outrank mythic_discovery")

    overlap = data.get("overlap_policy", {})
    if "boss_combat" in declared_events and "mythic_discovery" in declared_events:
        require(overlap.get("boss_combat_over_mythic_discovery") is True,
                "overlap_policy must preserve Boss combat over mythic discovery")
    require(overlap.get("lower_priority_action") in {"defer", "overlay_stinger", "expire"},
            "overlap_policy.lower_priority_action must be explicit")
    require(overlap.get("revalidate_before_resume") is True,
            "overlap_policy must revalidate event before resuming deferred music")

    transitions = data.get("transitions", [])
    require(bool(transitions), "transitions must not be empty")
    transition_ids = {item.get("transition_profile_id") for item in transitions if item.get("transition_profile_id")}
    for pid, profile in index.items():
        require(profile.get("transition_profile_id") in transition_ids,
                f"{pid}: transition_profile_id does not resolve to a declared transition")
    for i, transition in enumerate(transitions):
        label = f"transitions[{i}]"
        for field in ("from_state", "to_state", "transition_profile_id", "sync_mode"):
            require(bool(transition.get(field)), f"{label}: {field} is required")
        require(transition.get("sync_mode") in {"bar", "phrase", "seconds", "instant_stinger"},
                f"{label}: unsupported sync_mode")
        duration = transition.get("crossfade_seconds")
        require(isinstance(duration, (int, float)) and duration >= 0,
                f"{label}: crossfade_seconds must be a non-negative number")
        if transition.get("sync_mode") == "instant_stinger" and duration and duration > 0.25:
            warnings.append(f"{label}: instant_stinger has a long crossfade; review whether it feels instant")

    restore_rules = data.get("restore_rules", [])
    require(bool(restore_rules), "restore_rules must not be empty")
    for i, rule in enumerate(restore_rules):
        require(bool(rule.get("event_type")), f"restore_rules[{i}]: event_type is required")
        require(bool(rule.get("restore_target")), f"restore_rules[{i}]: restore_target is required")
        require(rule.get("restore_target") in index,
                f"restore_rules[{i}]: restore_target does not resolve to a music profile")
        require(rule.get("revalidate_world_state") is True,
                f"restore_rules[{i}]: revalidate_world_state must be true")

    accessibility = data.get("accessibility", {})
    for field in ("separate_music_bus", "music_volume_control",
                  "reduce_dynamic_intensity", "mono_compatibility"):
        require(accessibility.get(field) is True, f"accessibility.{field} must be true")

    budgets = data.get("platform_budgets", {})
    platforms = data.get("target_platforms", list(budgets))
    if "target_platforms" not in data:
        warnings.append("target_platforms omitted; budget keys are legacy declarations, not platform approval")
    require(isinstance(platforms, list) and bool(platforms)
            and all(isinstance(p, str) and p.strip() for p in platforms),
            "target_platforms must be a nonempty string list")
    if not isinstance(platforms, list) or not all(isinstance(p, str) for p in platforms):
        platforms = []
    require(len(platforms) == len(set(platforms)), "duplicate target_platforms")
    for platform in platforms:
        budget = budgets.get(platform, {})
        require(bool(budget), f"platform_budgets.{platform} is required")
        require(isinstance(budget.get("max_concurrent_layers"), int)
                and budget.get("max_concurrent_layers", 0) >= 1,
                f"{platform}: max_concurrent_layers must be a positive integer")
        require(isinstance(budget.get("max_loaded_music_mb"), (int, float))
                and budget.get("max_loaded_music_mb", 0) > 0,
                f"{platform}: max_loaded_music_mb must be positive")
        require(budget.get("budget_status") in {"measured", "proposed"},
                f"{platform}: budget_status must be measured or proposed")
        if budget.get("budget_status") == "proposed":
            warnings.append(f"{platform}: audio memory/layer budget is proposed, not device-measured")

    summary = {
        "music_profiles": len(index),
        "bosses": len(bosses),
        "regional_mythic_companions": len(pets),
        "transitions": len(transitions),
        "platform_budgets": sum(bool(budgets.get(p)) for p in set(platforms)),
    }
    return errors, warnings, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="adaptive music manifest JSON")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"BLOCK: cannot read JSON: {exc}")
        return 2
    errors, warnings, summary = audit(data)
    for warning in warnings:
        print("WARN:", warning)
    for error in errors:
        print("BLOCK:", error)
    print("COUNTS:", json.dumps(summary, ensure_ascii=False, sort_keys=True))
    if errors:
        print(f"RESULT: BLOCK ({len(errors)} errors, {len(warnings)} warnings)")
        return 1
    print(f"RESULT: PASS ({len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

