# Implementation guidelines

Apply these to every code change, whatever the language or framework. The examples name several stacks only to illustrate; always use what this project actually uses.

## 1. Understand first

Before choosing a solution, read the code your change touches and trace the real flow end to end: where it starts, which layers it crosses, where data is stored or sent. Find every caller of anything you are about to change. A minimal change in the wrong place does not fix the problem, it moves it. Writing little is a goal for the solution, never for the reading.

## 2. Reuse ladder

Go down the list and stop at the first rung that solves the problem. If several rungs work, choose the earliest one.

1. **Does it need to exist?** The requirement may already be met, be solvable with configuration, or shrink to something simpler. A need that is only "maybe later" is not a need yet. If nothing has to be written, say so.
2. **Already in this codebase?** Search before writing:
   - `docs/patterns/INDEX.md` and `docs/tools/INDEX.md`.
   - The domain nouns and verbs of the task and their synonyms. For "export customers to CSV": `export`, `csv`, `download`, `Customer`.
   - The shared folders the project uses (often named `common`, `shared`, `util` or `core`) and the code next to what you are changing.

   If something close exists, extend it instead of writing a parallel version. If extending it changes behaviour for its other callers, check those callers and say so in the plan.
3. **Standard library** of the language or runtime: dates and times, collections, text formatting, parsing, concurrency primitives. Re-implementing what the standard library does is a defect.
4. **Native feature of the platform or framework already in use.** For example: declarative validation (Bean Validation annotations, Angular form validators) instead of hand-written checks; a database constraint (unique, foreign key, not null) instead of only an application check; HTML input types and attributes instead of a custom widget; CSS instead of script for presentation; the framework's own HTTP client, routing, dependency injection or transactions.
5. **A dependency already installed.** Read the dependency manifest first. A new dependency is a decision, not a detail. It needs a reason in the plan (what it does that rungs 1 to 4 cannot, whether it is maintained, its license, its weight), the developer's approval, and an entry under `docs/tools/` (see `patterns.md`). Never add one for something a few lines can do.
6. **A few lines** in the place where the project already puts that kind of code.
7. **Only then:** the minimum new code that works.

"Less code" means fewer parts and concepts for the reader to hold, not fewer characters. A dense one-liner that a junior cannot read is not less code.

Record the result in the plan's reuse analysis: what you reused, and what you searched for and did not find.

## 3. Never cut

Validation at trust boundaries, error handling for failures that can really happen, protection against data loss, security (injection, authorization, secrets), and accessibility. Writing less code never justifies dropping these.

Trust boundaries are where data enters: user input, HTTP requests, files, messages from queues, responses from external services, environment and configuration. Validate there. Inside your own code, rely on types and invariants rather than re-checking the same thing in every layer.

## 4. Clean Code, applied to what you write

These are signals to stop and reconsider, not hard limits. The project's existing conventions always win.

**Names**
- Use the words the domain and the existing code already use. One concept, one word, everywhere.
- Functions are verbs (`calculateTotal`, `sendInvoice`). Booleans read as questions (`isActive`, `hasAccess`). Collections are plural.
- Put the unit in the name when a number has one (`timeoutMs`, `priceCents`).
- Avoid abbreviations and generic names such as `data`, `info`, `tmp`, `manager` or `helper`, unless the project uses them as a convention.

**Functions**
- One thing, at one level of abstraction. Signals to split: you need "and" to describe it, it mixes input or output with business rules, it no longer fits on a screen, or it nests more than two or three levels.
- Prefer early returns for invalid cases over deep nesting.
- More than three parameters is a signal. Group them only when they form a real concept (a date range, an address), not just to shorten the signature.
- No boolean arguments that switch behaviour: write two functions with clear names.
- No hidden side effects. A function named like a query (`getX`, `findX`, `isX`) does not write or send anything.

**Duplication**
- Knowledge lives in one place: a business rule, a format, a validation, a calculation.
- Code that only looks similar may be repeated. Extract on the third copy, and only if the copies change for the same reason.

**Values**
- A literal whose meaning is not obvious gets a named constant.
- Move a value to configuration only if it differs between environments or must change without a release.

**Errors**
- Fail early, with a message that says what failed, for which input or id, and where to look. Never put secrets or personal data in messages or logs.
- Catch only what you can handle at that point. Never catch and ignore. Do not catch the most general type just to rethrow it.
- Log an error once, where it is handled, not in every layer it passes through.
- Use the project's existing error mechanism (exception hierarchy, global error handler, result type). Check `docs/patterns/` first.
- Do not use exceptions for normal control flow.

**Comments**
- Explain why: a business rule, a constraint, a workaround and its cause (with the issue reference if there is one). Do not narrate what the code does.
- Document public APIs in the language's doc-comment style when the project does.
- When you take a deliberate shortcut with a known limit (in-memory instead of shared state, a linear scan, a fixed maximum), write the limit and when to revisit it in the comment, and list it under risks in the verification guide.
- Delete commented-out code, and code your change made unused.

**Tests**
- One behaviour per test, named after that behaviour (`rejectsOrderWithoutItems`, `returns404WhenCustomerIsMissing`).
- Arrange, act and assert are visibly separate. No loops or conditionals inside a test.
- Test through public behaviour, not private details.
- Deterministic: no real clock, network, randomness or execution order, and no sleeps. Use the project's existing test helpers and fakes.
- Logic with branches, loops, parsing, money, dates or security leaves at least one test. Plain wiring and trivial accessors do not need one.
- Use the project's test framework and conventions. Never add a test framework without asking.

**Style**
- Keep the style of the file and the project. Do not reformat lines you did not change.

## 5. Priority when rules conflict

1. Correctness and security.
2. The project's existing conventions and patterns.
3. Less code (the reuse ladder).
4. Clean Code refinements.

How it plays out:

- Clean Code suggests an interface or a new layer, and it would have a single implementation: do not add it (3 beats 4).
- The project's convention is verbose (for example, one mapper class per entity) and you could do it in fewer lines: follow the convention (2 beats 3). If you think the convention should change, tell the developer; do not change it inside this task.
- The shortest fix skips input validation at an endpoint: keep the validation (1 beats 3).
- An existing convention is a real correctness or security flaw: correctness wins (1 beats 2). Tell the developer and record it in the plan.
- The same three lines appear twice: leave them. A third copy that changes for the same reason: extract it (3 and 4 agree at that point).

Clean Code is not a reason to write more code. Extract only when it removes duplicated knowledge or makes a name clearer.

## 6. Write for understanding

The reader is a developer who did not write this and may be junior. Prefer plain, boring constructs over clever ones. If you use a non-obvious technique, add a short comment saying why. Keep each change small enough to review. You will have to explain the change in the verification guide: if you cannot explain it simply, simplify it.

## 7. Point to documented patterns

When the code you write applies a pattern that is documented under `docs/patterns/`, say so in the comment of the method or function where it is applied, so the next developer knows where to read about it. Use the language's normal doc-comment style and this exact one-line marker, which is easy to search for:

```
Pattern: <name> (docs/patterns/<slug>.md)
```

- Put it on the method or function that applies the pattern. If a whole class or module implements the pattern, put it on the class or module instead. Do not repeat it on every line or every method.
- One line per pattern. If several apply, add one line each.
- Only point to patterns that have a document. If the pattern is new and undocumented, write the document first (see `patterns.md`), then add the marker.
- Take the `<name>` and `<slug>` from the pattern's own document, so the marker never points to something that does not exist.
- Keep the rest of the comment about why this method exists, not a copy of the pattern's documentation.

## 8. Do not

What AI-written code most often adds without need:

- Interfaces, base classes, factories or strategies with a single implementation and no second one in the plan.
- Options, flags, parameters or configuration nobody asked for.
- Wrappers that only forward calls to a library.
- A generic utilities file for one function, or a new file or module when the code fits where similar code already lives.
- Defensive checks for states your own code cannot produce (validation at trust boundaries is different, see section 3).
- Features, endpoints or fields that are not in the request or the plan.

And never:

- Refactor unrelated code. Mention it to the developer instead.
- Add dependencies silently.
- Leave TODOs without telling the developer.
- Invent APIs, flags or library behaviour. Check the code or the docs.

## 9. Self-check before you finish

- I read the code I changed and every caller of what I changed.
- Each new piece went through the reuse ladder, and the plan or the reply says what was reused.
- Nothing from "Never cut" was dropped, and nothing from "Do not" crept in.
- Names, errors and tests follow section 4 and the project's style.
- Methods that apply a documented pattern carry the marker.
- I can explain the change in a few plain sentences for the verification guide.
