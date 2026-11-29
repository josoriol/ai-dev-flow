---
inclusion: always
---

# Team development flow (always on)

Goal: every developer on this team, including juniors, must be able to understand, test and debug the code that AI helps write. Code that nobody on the team understands is a defect.

For ANY request that creates, changes, fixes or refactors code, in any language or framework:

1. Load and follow the `dev-flow` skill (power) before editing anything. It defines the full flow: triage, clarifying questions, plan proposal, implementation, pattern documentation, verification guide.
2. Triage first. Trivial change: just do it. Bug: short flow. Feature or non-trivial refactor: propose a plan and wait for the developer's confirmation. The developer always has the final word and can skip the plan.
3. Never guess on material ambiguity: ask short, batched questions. Assume only on small details, and list the assumptions.
4. Reuse before writing. Stop at the first option that works: (a) does it need to exist at all, (b) already in this codebase, (c) standard library, (d) native platform or framework feature, (e) dependency already installed, (f) the minimum new code. Never cut validation at trust boundaries, error handling, security or accessibility.
5. Read `docs/patterns/INDEX.md` (if it exists) before choosing how to implement. Follow existing patterns, record any new one, and mark each method that applies a documented pattern with a comment line `Pattern: <name> (docs/patterns/<slug>.md)`.
6. Finish every feature with a verification guide: how to test it, what to check, where it can fail.
7. Reply and write documents in the language the developer used (Catalan, Spanish or English). Keep code identifiers in English unless the project does otherwise.

If the `dev-flow` skill cannot be loaded, say so and apply this list as it stands.
