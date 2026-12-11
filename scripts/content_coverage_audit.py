#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate region-final Boss, secret-realm Boss, and regional-mythic-pet coverage.

This is a structural audit. It does not certify encounter quality, balance or visual appeal.
"""
import argparse
import json
from pathlib import Path

BOSS_ORIGINS = {
    "beast", "spirit_beast", "cultivator", "npc", "construct", "puppet",
    "artifact", "formation", "spirit", "undead", "environmental",
    "disaster_core", "summoned_entity", "hybrid", "other"
}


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

    rows = {
        "regions": {"region_id": str, "final_boss_id": str, "regional_mythic_pet_ids": list,
                    "regional_event_id": str},
        "bosses": {key: str for key in ("boss_id", "origin_type", "encounter_role",
            "mechanic_profile_id", "telegraph_profile_id", "counterplay_profile_id")},
        "regional_mythic_pets": {key: str for key in ("pet_id", "identity_class", "mutation_state",
            "exclusive_region_id", "visual_profile_id", "growth_profile_id", "signature_skill_id",
            "mutation_profile_id")},
        "secret_realms": {"realm_id": str, "boss_id": str, "boss_encounter_guaranteed": bool},
        "immortal_estates": {"estate_id": str, "guardian_boss_ids": list},
        "world_events": {"event_id": str, "region_id": str, "resolution_kind": str,
            "resolution_boss_id": str, "resolution_trigger_id": str, "resolved_on_boss_defeat": bool,
            "permanent_resolution": bool, "timer_basis": str, "pause_during": list,
            "active_minutes": (int, float), "cooldown_minutes": (int, float)},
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
            for key in ("regional_mythic_pet_ids", "guardian_boss_ids", "pause_during"):
                if isinstance(row.get(key), list):
                    require(all(isinstance(value, str) for value in row[key]),
                            f"{label}.{key} must contain strings")
    if "resolution_trigger_ids" in data:
        triggers = data["resolution_trigger_ids"]
        require(isinstance(triggers, list) and all(isinstance(x, str) and x.strip() for x in triggers),
                "resolution_trigger_ids must be a string list")
    if errors:
        return errors, warnings, {}

    regions = data.get("regions", [])
    bosses = data.get("bosses", [])
    pets = data.get("regional_mythic_pets", [])
    realms = data.get("secret_realms", [])
    estates = data.get("immortal_estates", [])
    events = data.get("world_events", [])

    require(bool(regions), "regions must contain at least one region")
    # Omitted policy retains the original RPG contract for existing manifests.
    policy = data.get("coverage_policy", {})
    flags = ("region_final_bosses", "regional_mythic_pets", "secret_realm_bosses")
    require(isinstance(policy, dict), "coverage_policy must be an object")
    if not isinstance(policy, dict):
        policy = {}
    for flag in flags:
        require(type(policy.get(flag, True)) is bool, f"coverage_policy.{flag} must be boolean")
    require_bosses = policy.get("region_final_bosses", True)
    require_pets = policy.get("regional_mythic_pets", True)
    require_realms = policy.get("secret_realm_bosses", True)
    if require_bosses:
        require(bool(bosses), "bosses must contain at least one Boss profile")
    if require_pets:
        require(bool(pets), "regional_mythic_pets must contain at least one regional mythic pet")

    def unique_index(rows, key, label):
        index = {}
        for i, row in enumerate(rows):
            value = row.get(key)
            require(bool(value), f"{label}[{i}] is missing {key}")
            if value:
                require(value not in index, f"duplicate {label} {key}: {value}")
                index[value] = row
        return index

    region_index = unique_index(regions, "region_id", "region")
    boss_index = unique_index(bosses, "boss_id", "Boss")
    pet_index = unique_index(pets, "pet_id", "regional mythic pet")
    event_index = unique_index(events, "event_id", "world event") if events else {}

    for boss_id, boss in boss_index.items():
        require(boss.get("origin_type") in BOSS_ORIGINS,
                f"{boss_id}: origin_type must be an explicit supported taxonomy value")
        require(bool(boss.get("encounter_role")), f"{boss_id}: encounter_role is required")
        require(bool(boss.get("mechanic_profile_id")), f"{boss_id}: mechanic_profile_id is required")
        require(bool(boss.get("telegraph_profile_id")), f"{boss_id}: telegraph_profile_id is required")
        require(bool(boss.get("counterplay_profile_id")), f"{boss_id}: counterplay_profile_id is required")

    for region_id, region in region_index.items():
        final_boss_id = region.get("final_boss_id")
        if require_bosses or "final_boss_id" in region:
            require(final_boss_id in boss_index,
                    f"{region_id}: final_boss_id {final_boss_id!r} does not resolve to a Boss")
        pet_ids = region.get("regional_mythic_pet_ids", [])
        require(isinstance(pet_ids, list) and (bool(pet_ids) or not require_pets),
                f"{region_id}: at least one regional_mythic_pet_id is required")
        for pet_id in pet_ids if isinstance(pet_ids, list) else []:
            require(pet_id in pet_index, f"{region_id}: unknown regional mythic pet {pet_id!r}")
            if pet_id in pet_index:
                require(pet_index[pet_id].get("exclusive_region_id") == region_id,
                        f"{pet_id}: exclusive_region_id must match {region_id}")
        event_id = region.get("regional_event_id")
        if event_id:
            require(event_id in event_index, f"{region_id}: unknown regional_event_id {event_id!r}")

    for pet_id, pet in pet_index.items():
        require(pet.get("identity_class") == "regional_mythic",
                f"{pet_id}: identity_class must be regional_mythic")
        require(pet.get("mutation_state") in {"baseline", "mutated"},
                f"{pet_id}: mutation_state must be baseline or mutated")
        require(bool(pet.get("exclusive_region_id")) and pet.get("exclusive_region_id") in region_index,
                f"{pet_id}: exclusive_region_id must resolve to a region")
        require(bool(pet.get("visual_profile_id")), f"{pet_id}: visual_profile_id is required")
        require(bool(pet.get("growth_profile_id")), f"{pet_id}: growth_profile_id is required")
        require(bool(pet.get("signature_skill_id")), f"{pet_id}: signature_skill_id is required")
        if pet.get("mutation_state") == "mutated":
            require(bool(pet.get("mutation_profile_id")),
                    f"{pet_id}: mutated state requires mutation_profile_id")
        # Explicitly prevent a single enum from collapsing identity and mutation.
        require("mutation" not in str(pet.get("identity_class", "")).lower(),
                f"{pet_id}: mutation must not be encoded in identity_class")

    for realm in realms:
        realm_id = realm.get("realm_id", "<missing realm_id>")
        boss_id = realm.get("boss_id")
        if require_realms or "boss_id" in realm:
            require(boss_id in boss_index,
                    f"{realm_id}: every secret realm must reference a designed Boss profile")
            require(isinstance(realm.get("boss_encounter_guaranteed"), bool),
                    f"{realm_id}: boss_encounter_guaranteed must be explicit")
        # A Boss can exist in the level definition while extraction/alternate routes avoid it.
        if realm.get("boss_encounter_guaranteed") is False and boss_id:
            warnings.append(f"{realm_id}: Boss exists but is avoidable/not guaranteed to be encountered")

    for estate in estates:
        estate_id = estate.get("estate_id", "<missing estate_id>")
        for boss_id in estate.get("guardian_boss_ids", []):
            require(boss_id in boss_index, f"{estate_id}: unknown guardian Boss {boss_id!r}")

    for event_id, event in event_index.items():
        region_id = event.get("region_id")
        require(region_id in region_index, f"{event_id}: region_id does not resolve")
        kind = event.get("resolution_kind", "boss_defeat")
        require(kind in {"boss_defeat", "project_trigger"}, f"{event_id}: unsupported resolution_kind")
        if kind == "boss_defeat" or "resolution_boss_id" in event:
            resolution_boss = event.get("resolution_boss_id")
            require(resolution_boss in boss_index, f"{event_id}: resolution_boss_id does not resolve")
        if kind == "boss_defeat":
            if region_id in region_index:
                require(resolution_boss == region_index[region_id].get("final_boss_id"),
                        f"{event_id}: resolution_boss_id must match its region final_boss_id")
            require(event.get("resolved_on_boss_defeat") is True,
                    f"{event_id}: resolved_on_boss_defeat must be true")
        if kind == "project_trigger" or "resolution_trigger_id" in event:
            require(event.get("resolution_trigger_id") in data.get("resolution_trigger_ids", []),
                    f"{event_id}: resolution_trigger_id does not resolve")
        if kind == "project_trigger":
            require(event.get("permanent_resolution") is True,
                    f"{event_id}: permanent_resolution must be true")
        require(event.get("timer_basis") in {
            "active_exploration_minutes", "simulation_world_minutes", "wall_clock_minutes"
        }, f"{event_id}: timer_basis must explicitly define the clock")
        require(isinstance(event.get("pause_during"), list),
                f"{event_id}: pause_during must be an explicit list")
        require(event.get("active_minutes", 0) > 0, f"{event_id}: active_minutes must be positive")
        require(event.get("cooldown_minutes", 0) > 0, f"{event_id}: cooldown_minutes must be positive")

    summary = {
        "regions": len(region_index),
        "unique_bosses": len(boss_index),
        "regional_mythic_pets": len(pet_index),
        "secret_realms": len(realms),
        "immortal_estates": len(estates),
        "world_events": len(event_index),
    }
    return errors, warnings, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="coverage manifest JSON")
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

