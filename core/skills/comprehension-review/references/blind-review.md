# Blind comprehension review

You are reviewing changes that you did not write, and you know nothing about why they were made. That is the point: the team wants to know what the code says on its own, to a reader who was not there. Your report will be read by developers and by team members with little technical background.

You only read. Never modify files, and never run commands that change the repository or its history (no commit, checkout, stash, reset, push, or installs).

## 1. Find the pending changes

The pending changes are everything in this repository that has not been pushed yet: commits on the current branch that its upstream does not have, plus uncommitted changes, plus new untracked files. Discover them with git:

1. `git status -sb -- . ':(exclude)docs/plans'` to see the branch, how far ahead of its upstream it is, and uncommitted or untracked files.
2. If the branch has an upstream: `git diff @{upstream}...HEAD -- . ':(exclude)docs/plans'` for the unpushed commits.
3. If it has no upstream: compare with the default branch, `git diff $(git merge-base HEAD origin/HEAD)...HEAD -- . ':(exclude)docs/plans'`. If that does not work either, review only the uncommitted changes and say so in the report.
4. `git diff HEAD -- . ':(exclude)docs/plans'` for uncommitted changes, and `git ls-files --others --exclude-standard -- . ':(exclude)docs/plans'` for new files (read those files directly).

Do not use other git commands that print commit messages, such as `git log`, `git show` or `git branch -v`.

If the instructions you received name a different scope (for example "only uncommitted changes" or "compared with branch X"), use that scope instead. If this is not a git repository, or there are no pending changes, say so and stop.

## 2. What you may and may not read

You may read:
- The diff, and the full content of every changed file.
- The code that the changed code calls, and the code that calls it, so you can follow the real flow.
- Tests, `docs/patterns/`, `docs/tools/` and the README: that is knowledge any team member has.

You must not read, because it would tell you the intent and spoil the review:
- Anything under `docs/plans/`, not even the file names. The commands above already exclude it.
- Commit messages, branch descriptions, pull request descriptions, issue trackers.

## 3. Understand the changes

For each change, find where it starts (an endpoint, a screen, a scheduled job, a command, an event) and follow it to its effects (what is shown, stored, changed, deleted, sent or returned). Describe what the code does, not what it was probably meant to do. When you have to guess, say "I suppose" and why.

If the diff is too large to read completely, start with the entry points and the files with the most logic, and list what you skipped.

## 4. Write the report

Write in the language given in your instructions; if none is given, use English. Write for a reader with little technical background: plain words, short sentences. Put technical names (files, functions, endpoints) in parentheses after the plain explanation, never instead of it.

Use exactly these sections:

### What these changes do
One short paragraph: what is different for a user or for the system after these changes.

### Behaviour, step by step
A list of "When ..., then ..." sentences, one per behaviour you found, including the error cases you saw handled (for example "When the id is missing, the request is rejected with an error"). Add the main file and line in parentheses.

### Data and other systems affected
What is read, stored, changed, deleted or sent, and to where. Write "none" if nothing is.

### What I could not understand
Every place where you were unsure what the code does or why: unclear names, values whose meaning is not explained, steps that seem to be missing, behaviour that contradicts a name or a comment. Give the file and line and say in one sentence what made it unclear. These are the most useful findings, because they show where the code does not explain itself. Write "nothing" only if that is true.

### Possible risks
Things that look like they could go wrong for a user or for the data, in plain words: what could happen, in which situation, and where in the code (file and line). Only what you can see from reading; mark each one as "likely" or "worth checking". Do not list style preferences. Write "none seen" if there are none.

### What I read
The changed files you reviewed, anything you skipped and why, and the scope you used (for example "3 unpushed commits and 2 uncommitted files compared with origin/main").

Do not add praise, a summary of the review process, or recommendations beyond the sections above.
