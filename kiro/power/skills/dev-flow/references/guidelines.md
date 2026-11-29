# Implementation guidelines

Apply these to every code change, whatever the language or framework.

## 1. Reuse ladder

Understand the problem and read the code your change touches first. Then stop at the first rung that holds:

1. **Does it need to exist?** Can the requirement be met by writing nothing, or with a simpler requirement? Say so if yes.
2. **Already in this codebase?** Search for an existing component, utility, service or pattern. Reuse or extend it.
3. **Standard library** of the language or runtime.
4. **Native feature** of the platform or framework already in use (built-in validation, input types, query features, and so on).
5. **A dependency already installed.** Adding a new dependency is a decision, not a detail: justify it in the plan and document it (see `patterns.md`).
6. **Can it be one line, or a few?**
7. **Only then:** the minimum new code that works.

## 2. Never cut

Validation at trust boundaries, error handling for failures that can really happen, protection against data loss, security (injection, authorization, secrets), and accessibility. Writing less code never justifies dropping these.

## 3. Clean Code, applied to what you write

- Names reveal intent. Avoid abbreviations and generic names such as `data`, `tmp` or `manager`.
- Functions are small and do one thing, at one level of abstraction.
- Avoid duplication of knowledge, but tolerate repeated code until the third use before extracting it.
- Few parameters, no boolean flag arguments that switch behaviour.
- Comments explain why, not what. Delete commented-out code.
- Do not swallow exceptions. Fail with a message that says what happened and where to look.
- Keep the project's existing style. The project's conventions win over personal preference.
- Tests are readable, check one behaviour each, and are named after that behaviour. Logic with branches, loops, parsing, money or security leaves at least one small test behind.

## 4. Priority when rules conflict

1. Correctness and security.
2. The project's existing conventions and patterns.
3. Less code (the reuse ladder).
4. Clean Code refinements.

Clean Code is not a reason to write more code. Do not add interfaces, layers or abstractions that have a single use. Extract only when it removes duplication or makes a name clearer.

## 5. Write for understanding

The reader is a developer who did not write this and may be junior. Prefer plain, boring constructs over clever ones. If you use a non-obvious technique, add a short comment saying why. Keep each change small enough to review. You will have to explain the change in the verification guide: if you cannot explain it simply, simplify it.

## 6. Point to documented patterns

When the code you write applies a pattern that is documented under `docs/patterns/`, say so in the comment of the method or function where it is applied, so the next developer knows where to read about it. Use the language's normal doc-comment style and this exact one-line marker, which is easy to search for:

```
Pattern: <name> (docs/patterns/<slug>.md)
```

- Put it on the method or function that applies the pattern. If a whole class or module implements the pattern, put it on the class or module instead. Do not repeat it on every line or every method.
- One line per pattern. If several apply, add one line each.
- Only point to patterns that have a document. If the pattern is new and undocumented, write the document first (see `patterns.md`), then add the marker.
- Take the `<name>` and `<slug>` from the pattern's own document, so the marker never points to something that does not exist.
- Keep the rest of the comment about why this method exists, not a copy of the pattern's documentation.

## 7. Do not

- Refactor unrelated code. Mention it to the developer instead.
- Add dependencies silently.
- Leave TODOs without telling the developer.
- Invent APIs, flags or library behaviour. Check the code or the docs.
