# Verification guide: <task title>

## 1. What changed and how it works

- **Summary:** <what changed and why, in plain words>
- **Files and their role:**
  - `<path>`: <role in this change>
- **Flow:** <how data or control moves through the pieces, step by step>
- **Patterns used and why:** <pattern, link to docs/patterns/..., reason>

## 2. How to run and test

- Setup or data needed: <...>
- Run: `<command discovered from the project>`
- Tests: `<command discovered from the project>`

## 3. Functional test cases

| # | Scenario | Steps | Expected result |
|---|---|---|---|
| 1 | Happy path: <...> | <...> | <...> |
| 2 | Boundary: <...> | <...> | <...> |
| 3 | Invalid input: <...> | <...> | <...> |
| 4 | Error path: <...> | <...> | <...> |

## 4. Possible failure points

| Where | Symptom | Where to look |
|---|---|---|
| <component or condition> | <what the developer would see> | <file, log or setting> |

## 5. Automated tests

- Added: <test, what it covers>
- Not covered: <what is left to check by hand>

## 6. Not verified and risks

- Verified by me: <what I actually ran>
- To be verified by you: <what I could not run>
- Risks: <...>
