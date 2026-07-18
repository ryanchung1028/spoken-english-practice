# Curriculum Continuation Protocol

Use this reference for revising an existing curriculum, appending new course days, or migrating a check-in website after the curriculum grows.

## Contents

1. Decide whether to revise or extend
2. Collect continuation inputs
3. Establish sources of truth
4. Preserve identity and progress
5. Design the extension
6. Update the voice-AI state
7. Migrate the optional website
8. Validate and hand off

## 1. Decide whether to revise or extend

Use **Revise** when the cumulative number of course days will not change. Examples include correcting an inaccurate prompt, adjusting feedback rules, replacing a weak topic, or changing the daily duration for future use.

Use **Extend** when at least one new course day or stage is appended. Examples include continuing from Day 120 to Day 180, adding a presentation stage, or creating a targeted recovery block after review.

If the user wants both, revise the existing material first, record that version change, then validate the appended extension against the revised manifest.

## 2. Collect continuation inputs

Ask for or locate:

1. the latest curriculum Markdown;
2. `curriculum-manifest.json`, if it exists;
3. the latest voice-AI execution prompt;
4. the website curriculum data and storage key, if a tracker exists;
5. a JSON progress backup when the user wants migration assurance;
6. what worked, what felt too easy or difficult, and what new context or outcome matters;
7. the number of **additional days** and the intended **new cumulative total**;
8. whether duration, difficulty, category ratio, material sources, or interaction method changes in the new block.

Do not request private progress data unless it is needed for migration or personalization. A redacted fixture is sufficient for structural testing.

If no old manifest exists, reconstruct one from the actual curriculum and website IDs before extending. Mark it as a reconstructed baseline and verify every count; do not infer missing titles or learner records.

## 3. Establish sources of truth

Use this priority by data type:

| Data | Source of truth |
|---|---|
| Curriculum identity, version, day IDs, stage ranges, global order | `curriculum-manifest.json` |
| Daily instructions, tasks, language focus, teaching logic | curriculum Markdown |
| Interaction and correction behavior | voice-AI execution prompt |
| Completion dates, minutes, difficulty, notes | website state or exported learner backup |
| User's newest goals and constraints | latest confirmed requirements |

When sources conflict, stop the affected transformation and report the exact mismatch. Never resolve a missing day, duplicated ID, or inconsistent total by inventing content.

## 4. Preserve identity and progress

Apply append-only rules:

1. Keep `curriculum_id` unchanged.
2. Increase `curriculum_version` by at least one.
3. Keep `base_total_days` unchanged.
4. Preserve the old `days` array as an identical prefix of the new `days` array.
5. Do not rename, recycle, reorder, or renumber an old day ID.
6. Start appended `global_day` values at the old `current_total_days + 1`.
7. Use a new stage ID for a genuinely new stage. If continuing an existing stage, continue its stage-day numbering without collision.
8. Preserve all valid learner records keyed by old day IDs. New IDs begin with no record or an unfinished default.

A textual correction to an old day may be legitimate, but it is not a structural extension. Record the reason in the verification report, update the curriculum version, and confirm that the old ID still represents the same learning unit.

## 5. Design the extension

Do not extend merely by repeating the old topic sequence. Base the new block on at least one confirmed reason:

- the learner is moving into a harder environment;
- a new academic, professional, or daily-life need has appeared;
- performance notes reveal recurring weaknesses;
- supplied materials introduce a new content domain;
- the learner requests consolidation, transfer, or assessment.

For each appended block:

1. define a specific outcome and entry difficulty;
2. preserve or explicitly revise the daily duration and category ratio;
3. connect the first new days to prior learning through retrieval or transfer;
4. increase complexity through spontaneity, interaction, register, listening, or reasoning;
5. include review and assessment without pretending that completion proves formal proficiency;
6. record the added range and source basis in the manifest's `extensions` array.

Example extension entry:

```json
{
  "version": 2,
  "from_global_day": 121,
  "to_global_day": 150,
  "purpose": "Seminar leadership and research-proposal discussion",
  "source_basis": "Learner feedback plus confirmed sociology master's needs"
}
```

## 6. Update the voice-AI state

The voice prompt must read curriculum identity and totals from the manifest or from an equivalent embedded header. Use a state such as:

```text
PRACTICE_STATE={"curriculum_id":"spoken-english-stable-id","curriculum_version":2,"total_days":150,"stage":"advanced-seminar","stage_day":1,"global_day":121,"last_completed_global_day":120,"current_item":"T1","status":"ready","completed_day_ids":["..."],"review_bank":[]}
```

Migration behavior:

1. If the saved `curriculum_id` matches and its version is older, retain all recognized completed IDs and continue with the first unfinished day in the new manifest.
2. If the ID differs, do not combine states automatically.
3. If a state claims a day beyond the current manifest, report the mismatch and ask for the matching curriculum version.
4. Finishing the original base plan is a milestone, not the end of an extended curriculum.
5. If cross-session memory is unavailable, give the updated state to the learner to retain.

## 7. Migrate the optional website

Before editing the website:

1. ask the learner to export a backup or create a tested fixture;
2. locate the existing storage key and keep it stable;
3. make stage rendering data-driven;
4. make total counts and progress-bar maxima derive from current curriculum data;
5. add `curriculumId`, `curriculumVersion`, `curriculumTotalDays`, and `baseTotalDays` to new exports;
6. continue accepting old backups without those four metadata fields;
7. preserve old records verbatim after normalization;
8. show base-plan and extension progress separately once an extension exists.

Do not copy learner records into source code, GitHub, a deployed site, screenshots, or tests. Use synthetic records for validation.

## 8. Validate and hand off

For every revision or extension:

1. run `scripts/validate_curriculum.py <new-manifest> --curriculum <curriculum-markdown>`;
2. for an extension, run `scripts/validate_extension.py <old-manifest> <new-manifest>`;
3. verify the voice prompt reads the new total and resumes at the first unfinished stable ID;
4. run website unit tests, type checks, and production build when a website changed;
5. test an older backup against the new website without touching the learner's real browser data;
6. report old total, added days, new total, version change, unchanged IDs, and validation results.

If a required old file is absent, state what can and cannot be guaranteed. Do not claim that progress migration is safe without verifying the relevant IDs and storage format.
