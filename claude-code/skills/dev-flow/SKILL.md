---
name: dev-flow
description: Use for ANY request to create, change, fix or refactor code or behaviour (new feature, endpoint, screen, job, bug, refactor, dependency change) in English, Catalan or Spanish, e.g. "afegeix", "crea", "arregla", "implementa", "añade", "corrige", "add", "implement", "fix", "refactor". Runs the team's full development flow with triage, clarifying questions, a plan proposal, implementation with the team guidelines, pattern documentation under docs/, and a verification guide at the end. Also use when the developer asks for a plan, a test or verification guide, or to document a pattern.
---

# Dev flow

Why this exists: developers, especially juniors, must understand the code that AI helps write, otherwise they cannot answer questions or debug it later. Every change therefore leaves behind a plan, documented patterns and a way to verify it.

Follow the steps in order. Read each reference file **when you reach its step**, not before. All paths are relative to this file.

## Step 0: Triage

Classify the request and tell the developer in one line what you decided and why, before any other work. Repeat that line at the top of the final message.

| Class | What it is | Path |
|---|---|---|
| Trivial | No new behaviour: typo, text, constant, rename, formatting, config value, touching one place | Implement directly following `references/guidelines.md`. One-line summary. No plan, no state file. |
| Bug | Something that exists does not work as intended | Follow `references/bugfix.md` and stop there. |
| Feature or change | Any new behaviour, even if it fits in one file: new endpoint, handler, screen, job, field or rule; a change across several files; a new dependency or pattern; a data model or public API change; an ambiguous request | Full flow below. |

The size of the diff does not decide the class: new behaviour is a Feature. When in doubt between Trivial and Feature, choose Feature and propose a plan. The developer can answer "skip the plan".

**"Skip the plan" skips only the confirmation stop in step 3.** It never changes the class. When the developer asks for it, up front or after the proposal, still create the plan file, write a short plan in it, mark it "plan skipped by developer", and do steps 4, 5 and 6.

## Full flow (features and non-trivial changes)

As soon as you classify as Feature, create `docs/plans/<slug>.md` from `templates/plan.md` (`<slug>` is a short kebab-case name for the task). It holds the plan and a progress checklist. Keep the checklist updated at every step: it is how you and the developer see what is left after a long session or a context compaction. Before you write your final message, re-read it and confirm every box is ticked or consciously skipped.

### 1. Orient

Read `docs/patterns/INDEX.md` and `docs/tools/INDEX.md` if they exist, and open the entries relevant to the task. Then read the code your change will touch and trace how it actually works. Be lazy about the solution, never about reading.

### 2. Clarify

Read `references/clarify.md` and ask the questions it calls for. Iterate until no open question blocks the plan.

### 3. Plan

Read `references/plan.md`, fill in the plan file, present a short summary in the chat, then **STOP and wait for the developer**. End with the three options: confirm, adjust, or skip the plan. Do not edit source files until the developer answers. The only exception is when the developer already told you to proceed without confirmation. If they chose "skip the plan", continue to step 4 and still do steps 5 and 6.

### 4. Implement

Read `references/guidelines.md` and implement following the approved plan. When a method applies a documented pattern, say so in its comment with the `Pattern:` marker described there. If the scope changes, update the plan and tell the developer before continuing. Do not refactor unrelated code; mention it instead. Before moving to step 5, go through the self-check at the end of `references/guidelines.md`.

### 5. Register patterns

Read `references/patterns.md`. Document every new pattern, tool or dependency you introduced under `docs/`, and update the indexes. Then add the `Pattern:` marker to the methods where each new pattern is applied. If nothing new was introduced, say so explicitly.

### 6. Verification guide

Read `references/verify-guide.md` and `templates/verification-guide.md`. Produce the guide, show it to the developer in the chat, and save it in the plan file.

## Final message

Keep it short and in this order:

1. The triage line, then what was done, in two or three sentences.
2. The verification guide (full for a feature, short for a bug).
3. Docs created or updated: plan file, patterns, tools.
4. What you did not verify or could not run, and any risk the developer should know about.
5. For a feature, one line: before pushing, they can ask for the optional comprehension review (skill `comprehension-review`), which has a reader with no context describe what the code does. Never run it yourself.

## Always

- Reply and write documents in the language the developer used. Keep code identifiers in English unless the project does otherwise.
- Never invent commands, paths, URLs or APIs. Discover them from the project, or say you could not.
- Explain things so a developer who did not write the code, and may be junior, can follow them.
