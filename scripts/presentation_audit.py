#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit boss, loadout manifestation, rarity/realm aura and regional event contracts."""
import argparse
import json
from pathlib import Path

def audit(data):
    errors, warnings = [], []
    def require(condition, message):
        if not condition:
            errors.append(message)

    rules = data.get("equipment_display_rules", {})
    modes = set(rules.get("traversal_modes", []))
    require({"FOOT", "MOUNT", "TRANSPORT_ARTIFACT"} <= modes,
            "traversal_modes must include FOOT, MOUNT and TRANSPORT_ARTIFACT")
    require(rules.get("mutually_exclusive_traversal") is True,
            "traversal modes must be mutually exclusive")
    require(rules.get("all_equipped_visible") is True,
            "all equipped battle artifacts must remain visible")
    require(bool(rules.get("active_display")), "active_display is required")
    require(bool(rules.get("passive_display")), "passive_display is required")
    require(len(rules.get("battle_cast_sequence", [])) >= 4,
            "battle_cast_sequence must describe a complete cast and return")

    aura = data.get("artifact_rarity_aura", {})
    grades = {"white", "green", "blue", "purple", "gold", "red"}
    require(grades <= set(aura), "artifact_rarity_aura must cover all six grades")
    for grade in grades & set(aura):
        require(bool(aura[grade].get("color_token")), f"{grade} aura lacks color_token")
        require(bool(aura[grade].get("motion")), f"{grade} aura lacks non-color motion cue")

    pet_aura = data.get("pet_realm_aura", {})
    require(isinstance(pet_aura.get("threshold_stage"), int) and pet_aura.get("threshold_stage", 0) > 0,
            "pet_realm_aura.threshold_stage must be a positive integer")
    require("gold" in str(pet_aura.get("color_token", "")).lower(),
            "pet realm aura must identify a gold color token")
    require(pet_aura.get("derived_from") == "pet_realm",
            "pet realm aura must derive from the pet's own realm")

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

    events = data.get("world_events", [])
    require(bool(events), "at least one regional world-event profile is required")
    for event in events:
        eid = event.get("id", "<missing id>")
        require(event.get("active_minutes", 0) > 0, f"{eid}: active_minutes must be positive")
        require(event.get("cooldown_minutes", 0) > 0, f"{eid}: cooldown_minutes must be positive")
        require(bool(event.get("resolution_boss_id")), f"{eid}: resolution_boss_id is required")
        require(event.get("resolved_on_boss_defeat") is True,
                f"{eid}: final-boss victory must permanently resolve the regional event")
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
