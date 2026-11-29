# Verification guide

Goal: the developer can validate the work and understand it, without having written it. Use `templates/verification-guide.md`.

## Rules

- Be concrete. Name real files, functions, endpoints, screens and data. Never write generic advice that would fit any change.
- Never invent commands. Discover how to build, run and test from the project itself: build files, package scripts, a Makefile, the README, the CI configuration. If you cannot determine a command, write "could not determine" and say where the developer should look.
- Be honest about what you ran and what you did not. Separate "verified by me" from "to be verified by you".
- Failure points must name where to look when they break.

## Full version (features)

1. **What changed and how it works.** The understanding summary: what changed and why, the files and the role of each, how data or control flows, the patterns used and why.
2. **How to run and test.** Commands discovered from the project, plus any setup or data needed.
3. **Functional test cases.** A table with scenario, steps and expected result. Cover the happy path, boundaries, invalid input, and error paths. Pick the cases that matter, not as many as possible.
4. **Possible failure points.** Where it could break, what the symptom would be, and where to look.
5. **Automated tests.** Which were added, what they cover, and what they do not.
6. **Not verified and risks.** What you could not run or check.

## Short version (bugs)

1. Reproduce the original problem and confirm it no longer happens (exact steps).
2. The regression test: where it is and how to run it.
3. Neighbouring paths checked or worth checking.
4. What was not verified.
