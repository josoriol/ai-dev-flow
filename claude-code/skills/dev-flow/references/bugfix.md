# Bugfix flow

A short, fast path. No plan file and no plan confirmation, unless the fix turns out to need a design decision. In that case tell the developer and switch to the full flow in `SKILL.md`.

1. **Understand the symptom.** What was expected, what happens, how to trigger it. Ask only if you cannot reproduce or locate it.
2. **Reproduce it.** Run the code or a test and get a failing test or concrete steps. If you cannot reproduce it, say so. Do not fix blindly.
3. **Find the root cause.** Trace the real flow and read the code involved. State the cause in two or three plain sentences, including why it happened. Separate the cause from the symptom.
4. **Apply the minimal fix.** Follow `guidelines.md`, including the reuse ladder, and go through its self-check. Change as little as possible, in the shared place all callers go through, not only on the path the report names. If you find a broader problem, report it; do not fix it silently.
5. **Add a regression test.** It must fail before the fix and pass after. If that area has no test setup, give exact manual steps instead and say so.
6. **Check the neighbours.** Search for other callers and similar code paths that have the same flaw.
7. **Reply** with the cause, the fix, what you ran to confirm it, and the short verification from `verify-guide.md` ("Short version"). Document a pattern only if the fix introduced a new one, which is rare.
