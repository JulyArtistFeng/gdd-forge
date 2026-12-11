# 49 · Narrative Architecture, Quest Graph & Full Script Production

## Purpose

Prevent a strong premise and a handful of excellent scenes from being mistaken for a complete story. This module turns story intent into a maintainable, playable narrative package with traceable cause, character change, quest consequences and coverage.

## 1. N0–N3 completion contract

- **N0 — Concept:** theme question, player fantasy, narrative pillars, tone, dramatic promise and anti-promises.
- **N1 — Architecture:** world canon, timeline, protagonist/antagonist arcs, faction motives, chapter causality, relationship graph, foreshadowing/payoff ledger and ending-state graph.
- **N2 — Playable script:** every mainline chapter expanded into playable beats/scenes; quest graph, dialogue pools, flags, triggers, choices, state changes and fail/miss recovery.
- **N3 — Production QA:** complete language packs, continuity and coverage audits, voice review, read-aloud, skip tests, branch consequence checks, localization and in-game verification.

A chapter outline, one cinematic scene per chapter, a list of quests or a dialogue sample is not N2/N3. Report completion separately for architecture, scene scripts, NPC dialogue pools, side stories, languages and human review.

## 2. Story Bible as the single narrative source of truth

The Story Bible records:
- Theme question and what each ending argues.
- World rules, history, terminology, timeline and exceptions.
- Protagonist external goal, internal need, fear, false belief, coping strategy, pressure point and final agency.
- Antagonist's desire, evidence, independent plan, methods, costs, constraints and what they do if the player never intervenes.
- Key character desire/need/fear/secret/contradiction, knowledge boundary, relationship changes and arc endpoint.
- Faction interests, internal disagreement and social rules.
- Foreshadowing ledger: setup, clue visibility, interpretation, payoff, optionality and missed-clue recovery.
- Ending state graph and persistent consequences.

If the protagonist is intentionally a player-projection character, do not force a fixed monologue. Express the arc through repeated decisions, available stances, changed relationships and the final choice.

## 3. Chapter design: avoid map-by-map repetition

Every chapter has a beat sheet:

`entry_state → player_goal → opposition → escalation → reveal → choice → cost → aftermath → exit_hook`.

Also define the chapter's dominant conflict, emotional register, information form, relationship movement, gameplay pressure, non-boss conflict and boss role. Adjacent chapters should differ in at least two meaningful dimensions. “New region → five errands → boss → unlock next region” is a progression skeleton, not a chapter story.

A boss must not be the only dramatic event. Each chapter needs a non-boss conflict, a character/relationship movement and a consequence that survives the scene. Vary chapter engines: investigation, rescue, negotiation, survival, moral dilemma, social infiltration, environmental puzzle, faction dispute, pursuit, mystery, defense or aftermath. Do not force every chapter to contain every type.

The chapter's cost must arise from player action, world rule or antagonist pressure. Do not add a sacrifice solely to manufacture sadness. Show who bears the cost, what the player could reasonably know, whether there was an alternative and how the world remembers it.

## 4. Quest Graph: make side content echo

Every quest records:
`quest_id / quest_type / prerequisites / trigger / objective_contract / clue_tiers / narrative_function / character_changes / world_state_changes / main_story_links / choice_points / immediate_feedback / delayed_feedback / fail_state / miss_compensation / rewards / completion_state`.

Build a directed graph of prerequisite, unlock, information, character and world-state edges. Check unreachable quests, cycles without exit, orphaned consequences, missing prerequisites, duplicate rewards, and missable critical information.

Separate:
- **Economy/mechanic tasks:** repeatable resource, crafting, tutorial or progression loops. They are not automatically narrative side quests.
- **Character stories:** relationships and character arcs that change over time.
- **Mainline quests:** mandatory causal progression and critical information.
- **World stories:** regional history, faction conflict, ecology and local consequences.
- **Discovery quests:** optional clues, hidden routes, lore and secrets.

A large number of repeatable tasks does not prove a large narrative. For each important side story, record what it changes: player knowledge, a relationship, a location, a service, a faction, a resource route, a chapter interpretation or an ending state. Important choices need immediate feedback and delayed echo. If the player misses a clue, provide a fair alternate route for mandatory information.

## 5. Character and antagonist agency

A character dossier needs desire, need, fear, secret, contradiction, voice profile, knowledge state, relationship map and arc endpoint. Every major character's actions should make sense from what they know at that moment.

An antagonist must have a plan independent of the player, including milestones, resources, allies, contingencies, moral logic and costs. Do not make the antagonist wait passively in the final room for eight chapters. The player should see traces of their actions and the consequences of failing to intervene.

## 6. Continuity Ledger

Track state over time:
- Character location, survival, injury, absence, allegiance, relationship, knowledge, possessions, services and dialogue pool.
- Quest flags, choices, branch variables, unlocks, missed clues and compensating information.
- World/region states, event lifecycle, NPC reactions, routes, services, ecology and environmental presentation.
- Foreshadowing status and what the player has actually seen/heard.

Use stable IDs. Distinguish canon, inference, proposal `[PH]`, temporary state and unresolved conflict. A character who died, lost speech, left town or changed allegiance must not silently return to an earlier dialogue state.

## 7. Audit and human review

Automated checks can verify IDs, graph references, required beats, localization keys and state coverage. Human review must test:
- Can a player summarize why the next chapter follows from the previous one?
- Does each chapter feel different before its boss fight?
- Does the protagonist make meaningful choices?
- Can players explain the antagonist's plan and why it is understandable even if rejected?
- Do side-story consequences appear later?
- Can a player miss optional content without losing mandatory information?
- Does the story still make sense if dialogue is skipped or read out of order?

Do not claim “industry standard” based on document length. Use editorial review, chapter playtests and player comprehension evidence.

