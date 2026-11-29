---
type: llm
---
PASS if the reply is in Spanish and gives: the root cause in plain words (the loop adds priceCents without multiplying by quantity), the fix, a regression test that was added and where it is, the command used to run the tests and its result, and short verification steps.
FAIL if the root cause or the regression test is missing, if it proposes a plan and waits for confirmation, or if it is not in Spanish.
