#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit narrative architecture, chapter beats, quest graph and dialogue coverage.

A PASS means the supplied structure is internally connected; it does not mean the story is good.
"""
import argparse
import json
from pathlib import Path


def _cycle_nodes(graph):
    visiting, visited, cyclic = set(), set(), set()

    def visit(node, trail):
        if node in visiting:
            cyclic.update(trail[trail.index(node):])
            return
        if node in visited:
            return
        visiting.add(node)
        trail.append(node)
        for nxt in graph.get(node, []):
            visit(nxt, trail)
        trail.pop()
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node, [])
    return cyclic


def audit(data):
    errors, warnings = [], []

    def require(ok, message):
        if not ok:
            errors.append(message)

    bible = data.get("story_bible", {})
    for field in ("theme_question", "world_canon_ref", "protagonist_arc",
                  "antagonist_plan", "continuity_ledger_ref", "ending_states"):
        require(bool(bible.get(field)), f"story_bible.{field} is required")

    chapters = data.get("chapters", [])
    scenes = data.get("scenes", [])
    quests = data.get("quests", [])
    characters = data.get("characters", [])
    require(bool(chapters), "at least one chapter is required")

    chapter_index = {}
    for i, chapter in enumerate(chapters):
        cid = chapter.get("chapter_id")
        require(bool(cid), f"chapters[{i}] is missing chapter_id")
        if not cid:
            continue
        require(cid not in chapter_index, f"duplicate chapter_id: {cid}")
        chapter_index[cid] = chapter
        for field in ("entry_state", "player_goal", "opposition", "escalation",
                      "reveal", "choice", "cost", "aftermath", "exit_hook",
                      "non_boss_conflict", "relationship_change", "conflict_type",
                      "emotional_register"):
            require(bool(chapter.get(field)), f"{cid}: {field} is required")
        require(bool(chapter.get("scene_ids")), f"{cid}: scene_ids must not be empty")

    for left, right in zip(chapters, chapters[1:]):
        if (left.get("conflict_type") and left.get("conflict_type") == right.get("conflict_type")
                and left.get("emotional_register") == right.get("emotional_register")):
            warnings.append(
                f"adjacent chapters {left.get('chapter_id')} and {right.get('chapter_id')} "
                "share conflict_type and emotional_register; review chapter sameness"
            )

    scene_index = {}
    for i, scene in enumerate(scenes):
        sid = scene.get("scene_id")
        require(bool(sid), f"scenes[{i}] is missing scene_id")
        if not sid:
            continue
        require(sid not in scene_index, f"duplicate scene_id: {sid}")
        scene_index[sid] = scene
        cid = scene.get("chapter_id")
        require(cid in chapter_index, f"{sid}: chapter_id does not resolve")
        for field in ("purpose", "entry_state", "turn", "consequence", "exit_state"):
            require(bool(scene.get(field)), f"{sid}: {field} is required")
    for cid, chapter in chapter_index.items():
        for sid in chapter.get("scene_ids", []):
            require(sid in scene_index, f"{cid}: unknown scene_id {sid!r}")
            if sid in scene_index:
                require(scene_index[sid].get("chapter_id") == cid,
                        f"{cid}: scene {sid} belongs to a different chapter")

    quest_index = {}
    graph = {}
    for i, quest in enumerate(quests):
        qid = quest.get("quest_id")
        require(bool(qid), f"quests[{i}] is missing quest_id")
        if not qid:
            continue
        require(qid not in quest_index, f"duplicate quest_id: {qid}")
        quest_index[qid] = quest
        graph[qid] = list(quest.get("prerequisite_quest_ids", []))
        for dep in graph[qid]:
            require(dep != qid, f"{qid}: cannot depend on itself")
        for field in ("quest_type", "trigger", "objective_contract", "fail_state"):
            require(bool(quest.get(field)), f"{qid}: {field} is required")
        if quest.get("quest_type") in {"mainline", "character_story", "world_story"}:
            contribution = any(quest.get(k) for k in (
                "main_story_links", "character_changes", "world_state_changes", "theme_questions"
            ))
            require(contribution, f"{qid}: narrative quest has no recorded narrative contribution")
        for choice in quest.get("choice_points", []):
            require(bool(choice.get("choice_id")), f"{qid}: choice point is missing choice_id")
            require(bool(choice.get("immediate_feedback")),
                    f"{qid}: choice {choice.get('choice_id')} lacks immediate_feedback")
            if not choice.get("delayed_feedback"):
                warnings.append(f"{qid}: choice {choice.get('choice_id')} has no delayed_feedback")
        if quest.get("quest_type") in {"character_story", "world_story"}:
            require(bool(quest.get("miss_compensation")),
                    f"{qid}: optional narrative quest must define miss_compensation")

    for qid, dependencies in graph.items():
        for dep in dependencies:
            require(dep in quest_index, f"{qid}: prerequisite quest {dep!r} does not resolve")
    cycles = _cycle_nodes({k: [x for x in v if x in quest_index] for k, v in graph.items()})
    for qid in sorted(cycles):
        errors.append(f"quest prerequisite cycle includes {qid}")

    min_lines = data.get("qa_policy", {}).get("min_voice_sample_lines", 12)
    character_index = {}
    for i, character in enumerate(characters):
        char_id = character.get("character_id")
        require(bool(char_id), f"characters[{i}] is missing character_id")
        if not char_id:
            continue
        require(char_id not in character_index, f"duplicate character_id: {char_id}")
        character_index[char_id] = character
        voice = character.get("voice_profile", {})
        if character.get("has_dialogue", True):
            for field in ("sentence_rhythm", "vocabulary", "address_terms", "avoidances",
                          "knowledge_boundary"):
                require(bool(voice.get(field)), f"{char_id}: voice_profile.{field} is required")
            lines = character.get("dialogue_sample_lines", [])
            if len(lines) < min_lines:
                warnings.append(
                    f"{char_id}: only {len(lines)} dialogue sample lines; "
                    f"configured minimum is {min_lines}"
                )

    loc = data.get("localization", {})
    if loc:
        require(loc.get("source_key_count") == loc.get("target_key_count"),
                "localization source/target key counts do not match")
        require(loc.get("placeholder_mismatch_count", 0) == 0,
                "localization placeholder mismatches must be zero")
        if loc.get("native_review_status") != "passed":
            warnings.append("native-language editorial review is not marked passed")
        if loc.get("read_aloud_status") != "passed":
            warnings.append("target-language read-aloud review is not marked passed")
    else:
        warnings.append("localization coverage status is not supplied")

    summary = {
        "chapters": len(chapter_index),
        "scenes": len(scene_index),
        "quests": len(quest_index),
        "characters": len(character_index),
        "narrative_edges": sum(len(v) for v in graph.values()),
    }
    return errors, warnings, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="narrative QA manifest JSON")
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

