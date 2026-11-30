---
name: comprehension-review
description: Use only when the developer explicitly asks for a comprehension review or a last check of their pending (not yet pushed) changes, in English, Catalan or Spanish, e.g. "comprehension review", "review my pending changes before I push", "what do you understand my changes do", "revisió de comprensió", "revisa els canvis pendents abans de pujar", "què entens que fan els meus canvis", "revisión de comprensión", "revisa los cambios pendientes antes de subir". A reviewer with a fresh context reads only the code and describes in plain functional language what the changes do, what it could not understand and what looks risky, so the developer can check that the code explains itself. This skill is optional and standalone; it never changes code and is not part of dev-flow.
---

# Comprehension review

Why this exists: code that only its author understands cannot be maintained by the team. Before pushing, a reader who knows nothing about the work describes what the code does. If that description differs from what the developer meant, the code does not explain itself yet, and the developer can fix that before anyone else has to guess.

This review never modifies code. All paths are relative to this file.

## Step 1: Blind read in a fresh context

The reader must not know anything about the work. You probably do: this conversation may contain the request, the plan or the implementation. So do not review the changes yourself. Start a sub-agent with a fresh, isolated context (in Claude Code, a general-purpose sub-agent through the Agent tool; in Kiro, the general-purpose sub-agent). It needs to read files and run read-only git commands.

Give it exactly this prompt and nothing else:

1. The full content of `references/blind-review.md`, copied verbatim.
2. A final line: `Repository: <absolute path of the repository root>. Report language: <the language the developer is using>.`
3. Only if the developer asked for a specific scope (for example "only uncommitted changes" or "compared with develop"), one more line stating that scope.

Never add a description, summary, file list, plan, goal or hint about the changes. Any of these spoils the review.

If you cannot start a sub-agent:
- If this conversation contains no work on these changes (for example, a new session where the first request is this review), follow `references/blind-review.md` yourself, without reading anything else first.
- Otherwise, tell the developer that the review needs a fresh context and ask them to run it in a new session (`/clear` in Claude Code, a new chat in Kiro). Then stop.

## Step 2: Deliver the report as it is

Show the sub-agent's report to the developer unchanged. Do not correct it, soften it, or complete it with what you know: the gaps are the result.

Then add one short paragraph on how to read it: where the description matches their intent, the code explains itself; where it differs, or appears under "What I could not understand", a teammate would have the same trouble. Keep this paragraph general. Do not judge the report with what you know about the work: that is step 3, and only if the developer asks.

End with:

> Do you want me to compare it with what you intended?

## Step 3: Optional comparison

Only if the developer says yes. Now you may use what the reader could not see:

- The plan in `docs/plans/` for this work, if there is one.
- What the developer tells you they meant. If there is no plan and they have not said it, ask them in one or two sentences.

Present a table with one row per difference:

| What was intended | What the reader understood | Where in the code | How to make the code say it |
|---|---|---|---|

Suggestions in the last column are about making the code explain itself: a clearer name, a short comment that says why, a named constant, splitting a function, a test that shows the behaviour. If the reader found a real behaviour difference, not just a reading difference, say so clearly: that is a possible bug.

Also list the intended behaviours the reader did not mention at all.

Do not change any code in this skill. If the developer wants to apply the suggestions, that is a normal change and goes through the `dev-flow` skill.

## Always

- Reply in the language the developer used.
- Never invent commands, paths or results. If git or the repository state prevents the review, say what happened.
