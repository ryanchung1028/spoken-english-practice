---
name: spoken-english-practice
description: Design and produce personalized spoken-English practice systems, including needs intake, staged curricula, voice-AI coaching prompts, source-grounded daily exercises, and optional local check-in websites for macOS or Windows. Use when a user wants to plan, create, adapt, or implement a multi-day English speaking course, daily oral-practice materials, an AI speaking-coach workflow, progress tracking, or a speaking-practice website. Always confirm the user's background, schedule, difficulty, content ratio, material sources, website choice, and operating system before producing final deliverables.
---

# Spoken English Practice

Build a speaking-practice system around the learner's real environment instead of imposing a fixed 120-day, 30-minute, or 7:3 plan.

## Start with five required questions

Do not draft the final curriculum, coaching prompt, or website before completing this intake. Ask the questions in the user's language and keep the numbered structure visible.

1. **Application context:** In what environment will you use spoken English? What personal, academic, or professional needs should the plan serve? What speaking problems matter most? For example: daily life abroad, sociology seminars, workplace meetings, travel, or an examination.
2. **Plan settings:** How many course days do you want, how many minutes per day, and what starting difficulty and later progression should be used? What daily content ratio do you want? Name the categories as well as the ratio, for example daily-life English : sociology/academic English = 7:3.
3. **Material sources:** Will you provide questions, provide source materials, ask AI to design everything, or use a mixture? If you have materials, ask the user to attach them or identify their locations. Ask whether outside research is allowed when the supplied sources are incomplete.
4. **Check-in website:** Do you need a simple progress website? If yes, ask whether the user wants the AI to build it now or only produce a reusable website-building prompt, and confirm any essential tracking fields.
5. **Computer system:** Will the materials and optional website be used on Windows or macOS? If both are needed, support both explicitly.

Always present all five numbered items on the first invocation. Accept shorthand answers. If a fact is already explicit in the current request or supplied files, prefill it under the relevant item and ask the user to confirm it instead of making the user repeat it. Ask focused follow-ups only when an answer is missing, internally inconsistent, or would materially change the output.

## Confirm before producing deliverables

After collecting the five answers:

1. Present a compact `Requirements confirmation` table covering context, goals, days, minutes, difficulty, ratio, sources, website scope, operating system, and output language.
2. State any necessary interpretation, especially how a ratio will become integer tasks or minutes.
3. Ask the user to confirm or correct the summary.
4. Pause until the user confirms. If the user corrects anything, revise the table and use only the latest confirmed values.

Treat a user's explicit statement such as “the above is confirmed; proceed” as confirmation. Never silently carry an old answer into a revised plan.

## Choose the work path

After confirmation, select the smallest set of deliverables that satisfies the request.

### Curriculum and voice-coach path

Read [curriculum-design.md](references/curriculum-design.md) completely before drafting or revising a curriculum.

Produce:

1. A requirements summary embedded near the beginning of the curriculum.
2. A staged curriculum covering exactly the confirmed number of course days.
3. Concrete daily speaking tasks that fit the confirmed time, difficulty, ratio, context, and sources.
4. A standalone voice-AI execution prompt that explains the interaction loop, feedback boundaries, progress state, pausing, review, and completion rules.
5. A short verification report stating what was checked and what remains uncertain.

If filesystem access is available and the user requests files, create readable Markdown files in the working directory. Use descriptive filenames such as `<days>-Day_Spoken_English_Curriculum.md` and `Voice_AI_Speaking_Coach_Prompt.md`. Otherwise, provide complete reusable artifacts in the response.

### User-material path

Inspect every supplied file needed for the plan before designing tasks. Distinguish:

- questions that may be used directly;
- material that should be transformed into speaking prompts;
- background material that informs vocabulary or scenarios;
- content that cannot be verified or is unsuitable for reuse.

Preserve source provenance where it matters. Do not invent missing passages, citations, facts, learner experiences, or disciplinary claims. If the user supplies links or asks for current external material, verify them with available browsing tools; if verification is unavailable, mark the limitation rather than guessing.

### Optional website path

If the confirmed answer includes a website, read [website-spec.md](references/website-spec.md) completely before writing the build prompt or changing code.

- Build the site directly when the user asks for implementation and a writable workspace is available.
- Produce a self-contained Codex build prompt when the user asks only for a reusable prompt.
- Match launch instructions to macOS or Windows. Do not give macOS-only commands to a Windows user or the reverse.
- Keep learner records local by default. Do not deploy, publish private progress data, or add accounts unless explicitly requested.

## Protect instructional quality

Apply these rules across all variants:

1. Fit the plan to the learner's use environment. For a sociology learner, include seminar participation, theory explanation, methods discussion, evidence qualification, supervisor meetings, and ordinary life tasks only when those match the confirmed goals.
2. Turn the confirmed ratio into a visible daily or rolling allocation. If exact integer task counts are impossible, use time allocation or alternate task counts across days and disclose the approximation.
3. Increase difficulty through response length, spontaneity, listening load, interaction complexity, register, and reasoning demands—not merely by inserting rare words.
4. Keep the learner speaking. Count prompting, response time, feedback, model reading, repetition, and pauses when estimating a daily session; do not estimate only from uninterrupted reading speed.
5. Present one task at a time in the voice-AI prompt. Do not reveal model answers before the learner responds unless the confirmed method explicitly requires scaffolding.
6. Prioritize feedback that affects meaning, task fit, grammar, collocation, naturalness, and intelligibility. Limit each turn to the most useful corrections.
7. Judge pronunciation only from audio the model can actually analyze. If only a transcript is available, say that actual pronunciation cannot be assessed reliably.
8. Allow natural paraphrases during repetition. Do not require word-for-word memorization unless the user explicitly chooses it.
9. Keep academic claims cautious. Distinguish association from causation, evidence from interpretation, and source claims from the learner's view.
10. Do not promise a CEFR result, fluency level, admission outcome, or learning effect that the plan itself cannot establish.

## Explain potentially confusing concepts

Include these explanations in the final material when relevant:

- **Course days versus calendar streak:** completing Day 10 means ten course units are complete; it does not necessarily mean ten consecutive calendar days.
- **Difficulty label:** beginner, intermediate, advanced, or CEFR labels guide task design but are not formal test results.
- **Daily ratio:** a 7:3 ratio describes planned learning allocation, not a guarantee that every minute can be divided exactly.
- **AI-designed material:** original AI-generated scenarios are practice content, not verified real-world facts or academic sources.
- **Pronunciation feedback:** reliable sound-level feedback requires actual audio access, not text transcription alone.
- **Local website:** `localhost` or `127.0.0.1` is a private address available only while the local server is running; it is not a public deployment.
- **Browser storage:** localStorage normally stays in one browser on one device and may be lost if site data is cleared; provide export and restore when a website is built.
- **Why ask for the operating system:** the operating system changes file-opening and website-launch instructions, not the English-learning content itself.
- **Website choice:** declining a website does not remove the curriculum, voice-coach prompt, or progress-state design; it only removes the optional visual tracker.

## Verify before handoff

Check the final work against the confirmed requirements:

1. Count the course days and verify stage numbering, titles, and stable IDs.
2. Check that every day fits the intended duration and contains the promised content categories.
3. Audit the ratio across representative days and across the whole plan.
4. Check progression; avoid abrupt jumps and repetitive scenarios.
5. Trace user-provided material to the tasks that use it and flag unsupported content.
6. Test the voice prompt's first-use, resume, pause, repetition, help, stage-change, and final-day behavior.
7. If a website was built, run its available tests, static checks, and production build; verify persistence, the first unfinished task, streak rules, editing, reset, export, import, responsive layout, and OS-specific launch flow.
8. Report validation truthfully. State untested items explicitly.

## Handoff format

Lead with the completed files or artifacts, then summarize:

1. the confirmed design choices;
2. how the curriculum implements them;
3. how to invoke the voice coach;
4. how to run the optional website on the confirmed operating system;
5. verification results and limitations;
6. which settings the learner can revise after real practice.

Ask the user to review whether the scenarios fit, the daily load feels realistic, supplied materials were represented correctly, and the optional website scope is right. Apply the user's corrections to the files or artifacts, recheck every affected count and rule, and treat that revised version as the final output.

## Example invocation

```text
$spoken-english-practice Help me create a speaking plan for studying abroad.
```

Begin by asking the five required questions. Do not assume the example learner wants the original sociology-oriented 120-day plan.
