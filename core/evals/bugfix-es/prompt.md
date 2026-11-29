---
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, 'Bash(node:*)', 'Bash(npm:*)']
---

Corrige el bug: totalCents en src/price.js ignora la cantidad de cada línea.
