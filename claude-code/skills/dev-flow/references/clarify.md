# Clarifying questions

Ask when a wrong guess would be costly. Do not interrogate.

## Before asking

Look first. The answer may be in the code, in `docs/`, or in an existing plan under `docs/plans/`. Never ask what you can find.

## Ask when

- The answer changes the design in a material way.
- The decision is hard to reverse: data model, public API, new dependency, security behaviour.
- Two reasonable readings of the request produce different behaviour for users.
- A business rule is missing and cannot be derived from the code.

## Do not ask when

- It is naming, minor style, or anything the project's conventions already settle.
- It is a detail you can state as an assumption and that is cheap to change later.

## How to ask

- Put all questions in one message, at most five, numbered.
- For each one: one line on why it matters, the options, and your recommended default, so the developer can answer briefly ("1a, 2b").
- Write in the developer's language.

## Iterate

After the answers, if new ambiguity appears, ask again, briefly. Stop when no open question blocks the plan.

## Record

Write the answers under "Decisions and assumptions" in the plan file, and every remaining assumption there too. The "Open questions" list must be empty before you implement.

If the developer says to decide yourself or to just go, take your recommended defaults and list them as assumptions in the plan.
