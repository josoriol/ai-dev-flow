---
name: bootstrap-docs
description: Use when the developer asks to generate the initial documentation of an existing project, so that later changes can follow its patterns, in English, Catalan or Spanish, e.g. "document the project", "bootstrap docs", "document the existing patterns", "documenta el projecte", "genera la documentació inicial", "documenta el proyecto", "genera la documentación inicial". Surveys the codebase, proposes an inventory of patterns and tools with evidence, waits for confirmation, then writes docs/patterns and docs/tools with their indexes. Also use when dev-flow found no docs/patterns/INDEX.md and the developer agrees to generate it. Not for code changes, which go through dev-flow.
---

# Bootstrap docs

Why this exists: `dev-flow` reads `docs/patterns/INDEX.md` and `docs/tools/INDEX.md` before implementing, so that new code follows the team's way of doing things and every developer can look up why. In an existing project those files do not exist yet. This skill writes the first version, from what the code actually does.

It documents. It does not change source code. All paths are relative to this file.

## Step 0: Check what exists

Look for `docs/patterns/`, `docs/tools/` and any other architecture or contributing docs (README, `docs/`, ADRs, wiki links in the README). Never overwrite an existing entry: extend the indexes and add only what is missing. Existing docs are evidence too; reuse what they say and link to them.

## Step 1: Survey

Read, in this order, and stop reading a category once it stops telling you something new:

1. Build and dependency manifests, whatever the stack (discover them, never assume one). List only **direct** dependencies.
2. The README, CI configuration and scripts: how the project is built, run and tested.
3. The directory layout: modules, layers, where tests live.
4. A sample of real code per layer or module: the entry points, a few typical files, and the tests next to them.

For a large repository, ask the developer whether to cover everything or one module or layer first, and recommend the area where most changes happen.

## Step 2: Find candidates

**A pattern** is a structure or approach that repeats: layering rules, how errors are handled and reported, validation, mapping between layers, data access, configuration, security checks, state management, API conventions, test conventions, naming conventions that carry meaning. Count it only if you can point to **at least two real places** that use it. Do not document one-off code.

**A tool** is a direct dependency, framework, build tool or service that a developer needs to know to work here. Group trivial libraries in one line rather than one document each.

**An inconsistency** is two or more competing ways of doing the same thing (for example, two error-handling styles). Do not pick a winner. Note which one is more frequent and where each is used; the team decides.

Aim for what a new developer needs first: about 5 to 15 patterns in a first pass. More can be added later.

## Step 3: Propose the inventory and STOP

Show a short table in the chat, one line each:

| Kind | Name | Evidence (count and two example paths) | Document? |
|---|---|---|---|

List the inconsistencies separately, each with the question the team has to answer. Then end with:

> Confirm, adjust (add, remove, rename), or go ahead?

and stop. Do not write any file until the developer answers. If they already told you to proceed without confirmation, continue.

## Step 4: Write the documents

For each confirmed item:

- Patterns: `docs/patterns/<slug>.md` from `../dev-flow/templates/pattern.md`.
- Tools: `docs/tools/<slug>.md` from the same template with `Type: tool`, and without the "Code marker" section.
- Indexes: `docs/patterns/INDEX.md` and `docs/tools/INDEX.md` from `../dev-flow/templates/patterns-index.md`, sorted by name.

Rules for the content:

- Follow "What a good entry contains" in `../dev-flow/references/patterns.md`. The entry must teach a developer who did not write the code.
- "Introduced in": write `existing before docs bootstrap (<YYYY-MM-DD>)`, unless the history or the docs say when and why it was introduced.
- "Where it is used": real paths only. For a widespread pattern, list the representative places and say how to find the rest (a search term, a folder).
- "Example from this codebase": a short excerpt copied from a real file, with its path. Never write an idealised example and present it as project code.
- "Why this and not the alternatives": if the reason is not written down anywhere, say "reason not documented" and give the likely reason as an assumption, marked as such. Do not invent history.
- External links only when you know the URL is real; otherwise name what to search for.
- Write in the developer's language. Keep code identifiers as they are.

## Step 5: Code markers

Do not add `Pattern:` markers to source code in this skill: it would touch many files at once and mix documentation with code changes. `dev-flow` adds the marker when a method that applies the pattern is next written or changed (see `../dev-flow/references/guidelines.md`). If the developer explicitly asks for a marker pass, do it as a separate change, limited to the places listed under "Where it is used", and keep both lists in step.

## Final message

1. Documents created or extended, with paths.
2. Inconsistencies found and the question for the team on each.
3. What was not covered (modules not surveyed, candidates dropped and why), so a second pass knows where to start.
