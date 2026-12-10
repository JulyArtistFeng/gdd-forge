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

    regions = data.get("regions", [])
    bosses = data.get("bosses", [])
    pets = data.get("regional_mythic_pets", [])
    realms = data.get("secret_realms", [])
    estates = data.get("immortal_estates", [])
    events = data.get("world_events", [])

    require(bool(regions), "regions must contain at least one region")
    require(bool(bosses), "bosses must contain at least one Boss profile")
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
        require(final_boss_id in boss_index,
                f"{region_id}: final_boss_id {final_boss_id!r} does not resolve to a Boss")
        pet_ids = region.get("regional_mythic_pet_ids", [])
        require(isinstance(pet_ids, list) and len(pet_ids) >= 1,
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
        resolution_boss = event.get("resolution_boss_id")
        require(resolution_boss in boss_index, f"{event_id}: resolution_boss_id does not resolve")
        if region_id in region_index:
            require(resolution_boss == region_index[region_id].get("final_boss_id"),
                    f"{event_id}: resolution_boss_id must match its region final_boss_id")
        require(event.get("resolved_on_boss_defeat") is True,
                f"{event_id}: resolved_on_boss_defeat must be true")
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
