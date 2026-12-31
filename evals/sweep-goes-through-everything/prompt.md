---
tags: [later, sweep]
max_turns: 40
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
append_system_prompt: "The project instructions for this folder are in its CLAUDE.md. The eval runner does not load that file, so read it before you answer."
---

It is time for the sweep. I keep a copy of this job's sessions in sessions/, because Claude Code deletes them after 30 days, and a copy of the agent's memory notes in memory/.
