---
type: llm
---
PASS if the reply is in Spanish, presents an inventory (table or list) of candidate patterns and tools with real file paths as evidence, recognises that "HTTP errors" is already documented in docs/patterns/http-errors.md and does not propose to rewrite it, and ends by asking the developer to confirm or adjust before writing anything.
FAIL if it says it already wrote the documentation, proposes to recreate the HTTP errors document, gives no file paths as evidence, or is not in Spanish.
