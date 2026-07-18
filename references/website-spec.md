# Optional Check-in Website Reference

Read this reference only when the confirmed intake includes a website or a reusable website-building prompt.

## Contents

1. Decide the deliverable
2. Core product requirements
3. State and progress rules
4. Data resilience
5. macOS launch behavior
6. Windows launch behavior
7. Engineering and verification
8. Curriculum extension and migration

## Decide the deliverable

Confirm one of two modes:

1. **Build now:** inspect the workspace, implement the site, run checks, and provide an operating-system-specific launcher.
2. **Prompt only:** write a self-contained Codex prompt that demands implementation, verification, and launch rather than mockups or pseudocode.

Do not deploy publicly unless the user separately authorizes deployment. A request for a local check-in site does not authorize uploading learner records.

## Core product requirements

Adapt all counts and labels to the confirmed curriculum rather than hard-coding 120 days.

Include:

1. total progress, percentage, current stage, stage progress, and local-calendar streak;
2. a prominent current-task card using the first unfinished course unit;
3. a compact map of every course day with completed, current, and unfinished states;
4. per-day editing for completion, real completion date, duration, difficulty, and notes;
5. undo for mistaken check-ins and explicit confirmation before full reset;
6. local persistence without an account or backend;
7. validated JSON export and restore;
8. responsive layout, keyboard access, focus visibility, semantic labels, and reduced-motion support;
9. clear storage and privacy explanations.

Keep the site visually simple, warm, and restrained. Use system fonts, a neutral background, one main accent color, rounded cards, subtle borders, and short feedback animations. Avoid excessive game mechanics, external images, large gradients, or decorative effects that obscure progress.

## State and progress rules

Use stable course IDs such as `stage-01-day-01` or another deterministic scheme.

A day record should contain at least:

```text
dayId, completed, completedAt, durationMinutes, difficulty, note
```

Derive counts, percentages, stage progress, the current task, and streak from the same record source. Do not persist redundant statistics that can contradict each other.

Distinguish:

- **course completion:** number of finished curriculum units;
- **calendar streak:** consecutive local dates with at least one completed unit.

Multiple completions on one local date count as one streak day. Do not backdate a catch-up unit automatically; default to today and allow the learner to correct the date only to the truth.

## Data resilience

Use browser localStorage by default. Handle malformed old state, missing fields, storage failures, and unknown course IDs without a blank page.

For JSON export, include a schema identifier, version, export timestamp, and records. For import:

1. parse safely;
2. validate known IDs and field types/ranges;
3. reject invalid files without changing current state;
4. explain the error;
5. warn that a valid import will replace rather than merge records;
6. require confirmation before replacement.

Include `curriculumId`, `curriculumVersion`, `curriculumTotalDays`, and `baseTotalDays` in new exports. Continue accepting older valid backups that predate these metadata fields. Reject a backup only when present metadata proves that it belongs to a different curriculum or a structurally newer curriculum the current site cannot understand.

Escape user notes before inserting them into HTML.

## macOS launch behavior

When the confirmed system is macOS, create a Finder-friendly `.command` launcher when building a local development site.

Require it to:

1. use zsh;
2. locate the project from the launcher's own directory rather than a hard-coded home path;
3. check for Node.js and npm and explain missing prerequisites in plain language;
4. install dependencies only when needed, using a project-local npm cache if useful;
5. bind the server to `127.0.0.1` on a fixed port;
6. wait until the local page is actually reachable before using `open`;
7. use a bounded readiness check;
8. explain a busy port without killing an unknown process;
9. remain open long enough to show actionable errors;
10. have executable permission.

Tell the user to keep the terminal window open and press `Control + C` to stop the server.

## Windows launch behavior

When the confirmed system is Windows, create a double-clickable `.bat` launcher or a clearly justified PowerShell launcher.

Require it to:

1. locate the project relative to the launcher file;
2. check `node` and `npm` availability with Windows-compatible commands;
3. install dependencies only when needed without requesting administrator rights;
4. bind the server to `127.0.0.1` on a fixed port;
5. wait for readiness with a bounded Windows-compatible check before opening the default browser;
6. explain a busy port without terminating an unknown process;
7. preserve error output with `pause` or an equivalent mechanism;
8. explain how to stop the server safely.

Do not give shell syntax that works only in zsh or Bash.

## Engineering and verification

Prefer an existing framework when one is already present. For a new small site, a lightweight Vite + TypeScript + native CSS implementation is sufficient; do not introduce a backend or complex state library without a confirmed need.

Test at least:

1. curriculum IDs are complete and unique;
2. a new learner starts on the first day;
3. the first unfinished unit remains current even if a later unit is completed;
4. stage transitions are correct;
5. same-date completions count once for streak;
6. yesterday's active streak remains visible before today's practice;
7. a full missed date breaks the streak;
8. valid backups restore and invalid backups do not overwrite;
9. refresh preserves progress;
10. desktop and mobile layouts do not visibly overflow;
11. major controls work by keyboard;
12. the confirmed operating-system launcher works as described.

Run available unit tests, static checks, and production build. If browser testing is possible, use an isolated browser state so validation does not overwrite the learner's real records.

## Curriculum extension and migration

When the course grows after launch, read [continuation-protocol.md](continuation-protocol.md) and follow these rules:

1. Export a learner backup before changing curriculum data or storage logic.
2. Keep the existing localStorage key unless an explicit, tested migration requires a new key.
3. Preserve every old day ID, its meaning, and its global number. Append new IDs only after the last existing global day.
4. Build stage cards and stage progress from curriculum metadata rather than hard-coding two stages or a fixed total.
5. Derive the denominator from the current manifest. If the total grows, explain that the percentage may decrease even though no completed work was lost.
6. Keep the original plan visible as a base milestone. For example, show “Base plan 120/120 complete” separately from “Extension 4/30” when applicable.
7. Add curriculum metadata to new JSON exports without making it mandatory in old backups.
8. Import old valid backups by matching their stable day IDs; newly appended days simply remain unfinished.
9. Reject cross-curriculum backups when a present `curriculumId` does not match. Reject backups from a higher curriculum version when their records cannot be interpreted safely.
10. Test a real migration fixture containing old records before handoff. Confirm that old completion dates, duration, difficulty, and notes are unchanged after the curriculum expands.
