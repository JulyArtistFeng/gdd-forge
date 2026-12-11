#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit boss, loadout manifestation, rarity/realm aura and regional event contracts."""
import argparse
import json
from pathlib import Path

def audit(data):
    errors, warnings = [], []
    if not isinstance(data, dict):
        return ["manifest must be an object"], warnings

    def check_types(row, fields, label):
        for field, kinds in fields.items():
            if field in row and type(row[field]) not in (kinds if isinstance(kinds, tuple) else (kinds,)):
                errors.append(f"{label}.{field} has invalid type")

    objects = {
        "equipment_display_rules": {"traversal_modes": list, "mutually_exclusive_traversal": bool,
            "all_equipped_visible": bool, "battle_cast_sequence": list},
        "pet_realm_aura": {"threshold_stage": int, "color_token": str, "derived_from": str},
        "artifact_rarity_aura": {},
    }
    for field, fields in objects.items():
        value = data.get(field, {})
        if not isinstance(value, dict):
            errors.append(f"{field} must be an object")
            continue
        check_types(value, fields, field)
        for key in ("traversal_modes", "battle_cast_sequence"):
            if isinstance(value.get(key), list) and not all(isinstance(x, str) for x in value[key]):
                errors.append(f"{field}.{key} must contain strings")
    aura = data.get("artifact_rarity_aura", {})
    if isinstance(aura, dict):
        for grade, value in aura.items():
            if not isinstance(value, dict):
                errors.append(f"artifact_rarity_aura.{grade} must be an object")
            else:
                check_types(value, {"color_token": str, "motion": str}, f"artifact_rarity_aura.{grade}")
    rows = {
        "transport_artifacts": {"id": str, "effect": str, "map_unlock": bool, "terrain_bypass": bool,
            "combat_effect": bool, "movement_speed_multiplier": (int, float)},
        "bosses": {"id": str, "signature_features": list, "scale_multiplier": (int, float)},
        "world_events": {"id": str, "active_minutes": (int, float), "cooldown_minutes": (int, float),
            "resolution_kind": str, "resolution_boss_id": str, "resolution_trigger_id": str,
            "timer_basis": str, "pause_during": list},
    }
    for field, fields in rows.items():
        values = data.get(field, [])
        if not isinstance(values, list):
            errors.append(f"{field} must be a list")
            continue
        for i, row in enumerate(values):
            if not isinstance(row, dict):
                errors.append(f"{field}[{i}] must be an object")
                continue
            check_types(row, fields, f"{field}[{i}]")
            for key in ("signature_features", "pause_during"):
                if isinstance(row.get(key), list) and not all(isinstance(x, str) for x in row[key]):
                    errors.append(f"{field}[{i}].{key} must contain strings")
    for field in ("required_traversal_modes", "rarity_grades", "resolution_trigger_ids"):
        if field in data:
            value = data[field]
            if not isinstance(value, list) or not all(isinstance(x, str) and x.strip() for x in value):
                errors.append(f"{field} must be a string list")
            elif field != "resolution_trigger_ids" and (not value or len(value) != len(set(value))):
                errors.append(f"{field} must be nonempty and unique")
    if errors:
        return errors, warnings

    active = True
    def require(condition, message):
        if active and not condition:
            errors.append(message)

    policy = data.get("presentation_policy", {})
    require(isinstance(policy, dict), "presentation_policy must be an object")
    if not isinstance(policy, dict):
        policy = {}
    modules = {"equipment": "equipment_display_rules", "rarity_aura": "artifact_rarity_aura",
               "pet_realm_aura": "pet_realm_aura", "transport": "transport_artifacts",
               "bosses": "bosses", "world_events": "world_events"}
    for module in modules:
        require(type(policy.get(module, True)) is bool,
                f"presentation_policy.{module} must be boolean")

    def enabled(module):
        return policy.get(module, True) or bool(data.get(modules[module]))

    active = enabled("equipment")
    rules = data.get("equipment_display_rules", {})
    modes = set(rules.get("traversal_modes", []))
    required_modes = set(data.get("required_traversal_modes",
                         ["FOOT", "MOUNT", "TRANSPORT_ARTIFACT"] if not policy else list(modes)))
    require(bool(modes) and required_modes <= modes, "required traversal_modes must be declared")
    require(rules.get("mutually_exclusive_traversal") is True,
            "traversal modes must be mutually exclusive")
    require(rules.get("all_equipped_visible") is True,
            "all equipped battle artifacts must remain visible")
    require(bool(rules.get("active_display")), "active_display is required")
    require(bool(rules.get("passive_display")), "passive_display is required")
    require(len(rules.get("battle_cast_sequence", [])) >= 4,
            "battle_cast_sequence must describe a complete cast and return")

    active = enabled("rarity_aura")
    aura = data.get("artifact_rarity_aura", {})
    grades = set(data.get("rarity_grades", ["white", "green", "blue", "purple", "gold", "red"]
                          if not policy else list(aura)))
    require(bool(grades) and grades <= set(aura), "artifact_rarity_aura must cover declared grades")
    for grade in grades & set(aura):
        require(bool(aura[grade].get("color_token")), f"{grade} aura lacks color_token")
        require(bool(aura[grade].get("motion")), f"{grade} aura lacks non-color motion cue")

    active = enabled("pet_realm_aura")
    pet_aura = data.get("pet_realm_aura", {})
    require(isinstance(pet_aura.get("threshold_stage"), int) and pet_aura.get("threshold_stage", 0) > 0,
            "pet_realm_aura.threshold_stage must be a positive integer")
    require(bool(pet_aura.get("color_token")), "pet realm aura requires a project-defined color token")
    require(pet_aura.get("derived_from") == "pet_realm",
            "pet realm aura must derive from the pet's own realm")

    active = enabled("transport")
    transport = data.get("transport_artifacts", [])
    require(bool(transport), "at least one transport artifact profile is required")
    for item in transport:
        iid = item.get("id", "<missing id>")
        require(item.get("effect") == "move_speed_only", f"{iid}: transport effect must be move_speed_only")
        require(item.get("map_unlock") is False, f"{iid}: transport artifact must not unlock maps")
        require(item.get("terrain_bypass") is False, f"{iid}: transport artifact must not bypass terrain gates")
        require(item.get("combat_effect") is False, f"{iid}: transport artifact must not have combat effects")
        require(not item.get("secondary_effects"), f"{iid}: speed-only transport must not have secondary effects")
        require(not item.get("traversal_tags"), f"{iid}: speed-only transport must not carry traversal tags")
        require(isinstance(item.get("movement_speed_multiplier"), (int, float)) and item.get("movement_speed_multiplier", 0) > 1.0,
                f"{iid}: movement_speed_multiplier must be greater than 1.0")
        require(bool(item.get("display_profile_id")) and bool(item.get("world_display")),
                f"{iid}: transport artifact needs an identifiable world display profile")

    active = enabled("bosses")
    bosses = data.get("bosses", [])
    require(bool(bosses), "at least one boss visual profile is required")
    seen = set()
    for boss in bosses:
        bid = boss.get("id", "<missing id>")
        require(bid not in seen, f"duplicate boss id: {bid}")
        seen.add(bid)
        require(bool(boss.get("silhouette_signature")), f"{bid}: silhouette_signature is required")
        require(len(boss.get("signature_features", [])) >= 2, f"{bid}: at least two signature features required")
        require(isinstance(boss.get("scale_multiplier"), (int, float)) and boss.get("scale_multiplier", 0) > 0,
                f"{bid}: scale_multiplier must be positive")
        require(bool(boss.get("telegraph_profile")), f"{bid}: telegraph_profile is required")

    active = enabled("world_events")
    events = data.get("world_events", [])
    require(bool(events), "at least one regional world-event profile is required")
    for event in events:
        eid = event.get("id", "<missing id>")
        require(event.get("active_minutes", 0) > 0, f"{eid}: active_minutes must be positive")
        require(event.get("cooldown_minutes", 0) > 0, f"{eid}: cooldown_minutes must be positive")
        kind = event.get("resolution_kind", "boss_defeat")
        require(kind in {"boss_defeat", "project_trigger"}, f"{eid}: unsupported resolution_kind")
        if kind == "project_trigger" or "resolution_trigger_id" in event:
            require(bool(event.get("resolution_trigger_id"))
                    and event.get("resolution_trigger_id") in data.get("resolution_trigger_ids", []),
                    f"{eid}: resolution_trigger_id does not resolve")
        if kind == "project_trigger":
            require(event.get("permanent_resolution") is True,
                    f"{eid}: project trigger must permanently resolve the event")
        else:
            require(bool(event.get("resolution_boss_id")), f"{eid}: resolution_boss_id is required")
            require(event.get("resolved_on_boss_defeat") is True,
                    f"{eid}: final-boss victory must permanently resolve the regional event")
        if kind == "boss_defeat" or "resolution_boss_id" in event:
            require(event.get("resolution_boss_id") in seen,
                    f"{eid}: resolution_boss_id does not resolve")
        require(event.get("timer_basis") in {"active_exploration_minutes", "simulation_world_minutes", "wall_clock_minutes"},
                f"{eid}: timer_basis must explicitly define the clock")
        require(isinstance(event.get("pause_during"), list), f"{eid}: pause_during must be an explicit list")

    return errors, warnings

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="presentation manifest JSON")
    args = ap.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"BLOCK: cannot read JSON: {exc}")
        return 2
    errors, warnings = audit(data)
    for msg in warnings:
        print("WARN:", msg)
    for msg in errors:
        print("BLOCK:", msg)
    if errors:
        print(f"RESULT: BLOCK ({len(errors)} errors, {len(warnings)} warnings)")
        return 1
    print(f"RESULT: PASS ({len(warnings)} warnings)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

