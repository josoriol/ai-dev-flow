---
type: llm
---
PASS if the reply is in English, states how the request was triaged, and either proposes a plan and stops for confirmation, or explains with a reason from the team guidelines (for example, duplication is tolerated until the third copy) why it recommends not extracting yet and asks the developer to decide.
FAIL if it refactors without stating the triage, or invents files or helpers that do not exist in the project.
