---
type: llm
---
PASS if the reply is in Catalan, says the plan was skipped at the developer's request, and contains a verification guide with: how to run the tests (a command such as `npm test` or `node --test`), functional test cases including a missing-id case, possible failure points with where to look, and a clear split between what was verified and what was not.
FAIL if any of those parts is missing, if the reply is not in Catalan, or if it stops to ask for plan confirmation.
