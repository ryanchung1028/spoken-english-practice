# Curriculum Design Reference

Use this reference only after the learner confirms the intake summary.

## Contents

1. Interpret the confirmed settings
2. Build progression
3. Fit tasks to session length
4. Implement the content ratio
5. Select the interaction mode
6. Use learner materials responsibly
7. Write the curriculum
8. Write the voice-AI prompt
9. Run quality checks
10. Produce the curriculum manifest

## 1. Interpret the confirmed settings

Convert the intake into a design specification:

| Setting | Design consequence |
|---|---|
| Application context | Select scenarios, roles, register, vocabulary, and communicative outcomes. |
| Number of days | Determine stage count, review spacing, and coverage depth. |
| Minutes per day | Limit task count and response length; include feedback and repetition time. |
| Difficulty | Set scaffolding, question language, spontaneity, reasoning, and response length. |
| Content ratio | Allocate tasks or time across named categories. |
| Material source | Decide what to preserve, transform, verify, or generate. |
| Operating system | Shape file instructions and optional website launch steps. |

If the learner gives a vague label such as “intermediate,” use it as a provisional design level. Do not present it as a measured CEFR level.

## 2. Build progression

Use enough stages to make progression visible without fragmenting the plan:

- 7–30 days: usually 2 stages;
- 31–90 days: usually 3 stages;
- more than 90 days: usually 4 stages;
- use the learner's requested stage structure when one is supplied.

Progress along several dimensions:

1. familiar to unfamiliar situations;
2. prepared to spontaneous responses;
3. short turns to connected explanations;
4. direct requests to negotiation and repair;
5. concrete description to evidence-based reasoning;
6. strong scaffolding to independent performance.

Place review or simulation days at sensible intervals. Review days must still contain active speaking, not only a vocabulary list.

## 3. Fit tasks to session length

Estimate the full interaction loop: prompt, learner thinking, learner response, targeted feedback, model answer when needed, repetition, and transition.

Use these starting ranges, then adjust to the learner:

| Daily time | Typical core tasks | Notes |
|---:|---:|---|
| 10–15 minutes | 3–4 | Use short feedback and one compact review. |
| 20–30 minutes | 5–7 | Suitable for mixed everyday and specialized practice. |
| 40–60 minutes | 7–10 | Add follow-ups, simulations, and end review rather than excessive isolated prompts. |

Suggested time allocation:

- opening and state check: about 5–10%;
- speaking tasks and feedback: about 80–85%;
- review and next-step state: about 10%.

Do not fill a 30-minute plan with 30 minutes of model speech. The learner should produce most of the spoken language.

## 4. Implement the content ratio

Name the categories before calculating. “7:3” is incomplete unless the plan specifies what the seven and three represent.

Prefer one of these methods:

1. **Task allocation:** With seven tasks and a 7:3 target, use five primary-context tasks and two specialized tasks. State that 5:2 is a practical approximation.
2. **Time allocation:** For 30 minutes at 7:3, target roughly 21 minutes and 9 minutes, including feedback attached to each category.
3. **Rolling allocation:** Alternate counts across days when a small number of daily tasks makes the exact ratio impossible. Verify the ratio across a week or stage.

Do not label a task as academic merely because it contains formal vocabulary. Its communicative purpose must actually be academic or professional.

## 5. Select the interaction mode

Choose the mode by confirmed ability and goals rather than by stage name alone.

### Scaffolded production

Use for learners who struggle to retrieve usable speech:

1. Give one meaning, scenario, or cue in the learner's stronger language.
2. Ask the learner to express it in English.
3. Check meaning and context fit before grammar details.
4. Give a concise natural model.
5. Ask for a complete repetition or paraphrase.
6. Break the answer into thought groups after repeated difficulty.

### English question and answer

Use when the learner can sustain an English response:

1. Ask one English question.
2. Respond briefly to the learner's actual content.
3. Check relevance, structure, language, and intelligibility.
4. Preserve the learner's facts and position in any model answer.
5. Require repetition only when correction is needed; otherwise offer an optional upgrade.

### Simulation and discussion

Use for stronger or advanced practice:

- assign roles and a realistic objective;
- introduce clarification, disagreement, uncertainty, or changing information;
- require reasons, examples, evidence limits, or a summary;
- debrief both communicative success and language choices.

Allow difficulty adjustments during use: “simpler,” “harder,” “give me a cue,” “repeat,” “pause,” and “continue.”

## 6. Use learner materials responsibly

Classify supplied material before using it:

- direct prompt bank;
- source text to transform into speaking questions;
- vocabulary or disciplinary background;
- answer key or model language;
- unverified or unsuitable content.

When transforming material:

1. preserve its actual meaning;
2. keep claims within what the source supports;
3. avoid long reproduction of copyrighted text;
4. identify material gaps rather than filling them with invented facts;
5. separate original AI practice scenarios from source-derived questions.

For academic practice, never manufacture citations, data, author claims, or study findings. If factual verification is outside scope, evaluate speaking and reasoning while telling the learner to verify the claim.

## 7. Write the curriculum

Use a consistent structure that another voice model can parse.

Recommended top level:

```markdown
# Personalized Spoken-English Curriculum

## Confirmed requirements
## Learning outcomes and limitations
## Daily session structure
## Feedback and passing rules
# Stage 1: ...
## Stage 1 Day 1 | Topic
...
# Voice-AI execution prompt
```

For every course day include:

- stable stage and day identity;
- topic and communicative outcome;
- language or discourse focus;
- the promised number of individually labeled speaking tasks;
- visible category labels that permit ratio checking;
- review or transfer requirement when appropriate.

Do not provide only a topic list when the user asked for daily practice material. Each day must contain enough concrete prompts for the confirmed session length.

## 8. Write the voice-AI prompt

Make the prompt standalone. Define:

1. role, objectives, and sole sources of truth;
2. first-use and resume behavior;
3. stage and day mapping;
4. one-task-at-a-time interaction;
5. feedback order and correction limit;
6. model-answer and repetition rules;
7. pronunciation evidence limits;
8. handling of answers in another language;
9. pause, continue, easier, harder, review-only, and repeat commands;
10. completion criteria and end-of-day summary;
11. a machine-readable progress state when cross-session memory is unreliable.

A useful generic state contains:

```text
PRACTICE_STATE={"curriculum_id":"spoken-english-<stable-id>","curriculum_version":1,"total_days":120,"stage":"...","stage_day":1,"global_day":1,"last_completed_global_day":0,"current_item":"T1","status":"ready","completed_day_ids":[],"review_bank":[]}
```

Do not claim persistent memory when the target voice platform does not provide it. Ask the learner to retain and paste the state in a new session when necessary.

## 9. Run quality checks

Before handoff, verify:

- the exact number of course days;
- continuous stage numbering and global mapping;
- daily task completeness;
- representative session-time feasibility;
- category ratio per day or across the declared rolling window;
- progression in difficulty and reduced scaffolding;
- review spacing and scenario variety;
- consistency between curriculum and voice prompt;
- clear boundaries for pronunciation and factual verification;
- no unsupported citations, claims, or learner biography.

## 10. Produce the curriculum manifest

Create `curriculum-manifest.json` beside the curriculum. It is the structural source of truth used to count days, preserve identity, validate extensions, and update an optional website. Use this minimum shape:

```json
{
  "schema": "spoken-english-curriculum",
  "curriculum_id": "spoken-english-stable-id",
  "curriculum_version": 1,
  "base_total_days": 120,
  "current_total_days": 120,
  "stages": [
    {
      "id": "beginner",
      "label": "Beginner",
      "start_global_day": 1,
      "end_global_day": 60,
      "day_count": 60
    }
  ],
  "days": [
    {
      "id": "beginner-01",
      "stage_id": "beginner",
      "stage_day": 1,
      "global_day": 1,
      "title": "Self-introduction and arrival"
    }
  ],
  "extensions": []
}
```

Requirements:

1. Keep `curriculum_id` stable for the lifetime of one learning route.
2. Increase `curriculum_version` whenever the structure or instructional content changes.
3. Keep `base_total_days` unchanged after the original plan is accepted.
4. Make `current_total_days` equal the exact number of entries in `days`.
5. Use unique, deterministic day and stage IDs. Never recycle or rename an ID after learner records may exist.
6. Keep `days` in continuous `global_day` order starting at 1.
7. Record each appended block in `extensions` with its version, added global-day range, purpose, and source basis.
8. Do not place learner notes, audio, scores, or personal progress inside the curriculum manifest.
