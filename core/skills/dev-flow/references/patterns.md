# Pattern registry

The registry lives in the repository so developers can learn from it:

- `docs/patterns/INDEX.md`: one line per pattern (name, what it is, file).
- `docs/patterns/<slug>.md`: one document per pattern.
- `docs/tools/INDEX.md` and `docs/tools/<slug>.md`: libraries, frameworks and tools used in the project.

Use `templates/patterns-index.md` for an index and `templates/pattern.md` for an entry.

## Before implementing (Orient step)

Read the indexes and open the relevant entries. Prefer an existing pattern over a new one. If you must deviate, say so in the plan and give the reason.

## After implementing (Register patterns step)

Look at what you introduced.

**Document it when it is:**
- A new pattern: a recurring structure or approach, such as a new way of handling errors, a layering rule, a base class, a state management approach, an API convention. The first use of a generic pattern in this project counts.
- A new tool, library, framework or build or config tool.
- A non-obvious technical decision the next developer will wonder about.

**Do not document:**
- One-off code.
- Routine use of patterns that are already documented.

For each item:

1. Create the document from the template.
2. Add or update its line in the index.
3. Link it from the plan file.

## Mark the code

Documentation that nobody can find from the code gets forgotten. Every method or function that applies a documented pattern carries the marker `Pattern: <name> (docs/patterns/<slug>.md)` in its comment, as described in `guidelines.md` (section 7, "Point to documented patterns").

- When you apply an **existing** pattern, add the marker as you write the method.
- When you introduce a **new** pattern, create its document first, then add the marker to every place you applied it.
- When you modify a method that already has a marker, keep it accurate. If the method no longer applies that pattern, remove the marker.
- In the pattern's document, "Where it is used" must list the same places, so the link works both ways.

## What a good entry contains

It must teach. It covers what the pattern is, the problem it solves, where it is used (real file paths from this codebase), why it was chosen over the alternatives, a minimal example taken from this codebase, how to use and extend it, and its pitfalls. Add links to external documentation only when you know the URL is real. If you are not sure, name what to search for instead. Never invent a URL.

## If `docs/` is missing or incomplete

Create the minimal index files and document only what you introduced. Do not try to document the whole project. Tell the developer that the initial project documentation has not been generated yet, and that the `bootstrap-docs` skill can generate it as a separate task.

## Report

In the final message, list every doc you created or updated. If nothing new was introduced, say "no new patterns".
