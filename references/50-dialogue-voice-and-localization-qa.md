# 50 · Dialogue Craft, Character Voice & Localization QA

## 1. A line must do work

Every line should serve at least one clear function: reveal character, change action, deliver necessary information, express emotion, create tension, set rhythm, conceal/reframe knowledge or alter a relationship. If it serves none, cut or rewrite it.

Avoid:
- characters explaining facts they already know to each other;
- NPCs acting as lore encyclopedias without a reason;
- every speaker using the same polished, aphoristic voice;
- repeated “as you know” exposition and quest-marker dialogue;
- dialogue that reveals information before the speaker can know it;
- emotional lines that describe the emotion instead of dramatizing it.

Use action, silence, physical business, interruption, omission, contradiction and subtext. Do not force every conversation to be poetic.

## 2. Character Voice Card

For every recurring or important speaker define:
- vocabulary range and preferred imagery;
- sentence length, rhythm, syntax and degree of directness;
- address terms, pronouns, honorifics and taboo language;
- humor, evasion, anger, grief and persuasion patterns;
- physical habits and how they affect speech;
- what the character never says;
- what the character knows at each story state;
- sample lines in neutral, emotional, conflict and intimate contexts.

A voice card is not a list of catchphrases. It is a generative rule set that can produce new lines without repeating the sample wording.

## 3. Five-pass dialogue edit

1. **Function pass:** remove redundant lines; make every exchange move a scene or player decision.
2. **Character pass:** rewrite for each speaker's voice, knowledge, status and relationship.
3. **Dramatic pass:** strengthen conflict, subtext, reversals, withheld information and emotional turns.
4. **Spoken pass:** read aloud; fix stiff syntax, repetitive cadence, unnatural transitions and unperformable lines.
5. **Continuity pass:** check timeline, flags, names, titles, injuries, possessions, promises, quest states and what each speaker can know.

Do not ask a single generation pass to optimize all five dimensions at once.

## 4. Coverage and voice tests

Track dialogue coverage by speaker and content type: main story, character quest, repeatable quest, shop/service, ambient/bark, battle, post-event, alternate branch and epilogue. Do not report one grand string count without coverage by role.

Recommended tests:
- **Speaker-blind test:** remove names; reviewers identify speakers from voice alone.
- **Function test:** reviewers explain why each line is present.
- **Knowledge test:** flag any line whose information is unavailable to the speaker.
- **Read-aloud/VO test:** time, breath, emotion, pronunciation and subtitle fit.
- **Skip test:** skip any scene and verify the next state and quest guidance remain coherent.
- **Branch echo test:** verify choices change later dialogue, state or outcome.
- **NPC pool test:** repeat interactions do not reveal stale or contradictory states.

Sample size thresholds are project-configurable. A five-line sample is not proof of a full voice; mark insufficient samples as insufficient rather than passing them.

## 5. English and other localization

Localization has two independent gates:

- **Semantic equivalence:** facts, quantities, time limits, names, choice options, consequences, mechanics and speaker intent match the source.
- **Pragmatic/voice equivalence:** register, rhythm, humor, subtext, status, emotional force and cultural readability work naturally in the target language.

Write target-language dialogue as authored speech, not mechanical sentence-by-sentence translation. Maintain a glossary for cultivation terms, honorifics, sect ranks, items, skills, regional names and UI labels. Define transliteration, translation, explanatory localization and intentional retention policies.

Check stable string keys, placeholder parity, pluralization, variables, line length, subtitle timing, UI expansion, punctuation and font support. Machine checks can catch structural mismatch; they cannot certify native fluency. Major story dialogue requires qualified native-language editorial review and read-aloud testing.

## 6. Release gate

A language is not release-ready solely because every key has a translation. Report key parity, placeholder parity, glossary compliance, line-length review, voice coverage, native review, read-aloud status and in-game verification separately.

