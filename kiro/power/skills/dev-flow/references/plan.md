# Plan

Fill in `docs/plans/<slug>.md` from `templates/plan.md`. Scale it to the size of the task: a small feature gets half a page.

## Rules

- **The reuse analysis is mandatory.** It forces the reuse ladder from `guidelines.md`. List what already exists that you will reuse, with file paths, and what you looked for and did not find.
- The approach is 3 to 8 ordered steps, each small and verifiable.
- "Patterns" lists the existing patterns you will follow (from `docs/patterns/INDEX.md`) and any new pattern or dependency you plan to introduce, each with a one-line reason. New ones will need documentation later.
- "Test strategy" says which automated tests you will add and what the developer will check by hand.
- No open questions. If one remains, go back to the clarify step.
- No code in the plan beyond tiny signatures.

## Present it

Show a chat summary of at most 12 lines: goal, approach in a few bullets, what is reused, new patterns or dependencies (call these out explicitly), risks, and the path of the plan file.

Then end with:

> Confirm, adjust, or skip the plan?

and stop. Do not edit source files until the developer answers.

## After the answer

- Confirm: set `status: approved` and tick "Plan confirmed" in the checklist.
- Adjust: update the plan, summarise what changed, and ask again.
- Skip: note "plan skipped by developer" in the plan file and continue.

If the scope changes during implementation, update the plan and tell the developer before going on.
