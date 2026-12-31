# Adopt: a job that is already under way

The two stages are the same. The difference is that the sketch comes from how the job **really** runs today, not from guesses.

## 1. Look at what is there

Read the instructions file and memory, every document about the job, the recent history of the repository with its uncommitted work, and the installed skills that the job uses. Read the earlier conversations too, where the agent tool keeps them: they show how the job really ran, and what the owner asked for twice, corrected or stopped. For Claude Code, [scripts/past_sessions.py](../scripts/past_sessions.py) prints what the owner said in this folder's sessions, and its first lines list its options. In a company, read the team's rules too: they are fixed points, not things to clean up. Ask the owner which other sessions are open, because no file can tell you that reliably.

Note, with the file and line, the commit, or the day of the conversation:

- two places that say **different** things, or the **same** thing
- a statement that is **no longer true**
- a written rule that the **practice** does not follow
- work or a promise that exists **only in a conversation**

## 2. Stage 1, from the real job

Follow [model.md](model.md), and sketch how the job runs **today**. Where a rule and the practice differ, take the practice. Show the three findings that matter most next to the sketch, and offer the rest.

The skills already in use come first. Suggest another one only when one caused trouble, or when a need has none.

## 3. Stage 2, around what exists

Follow [system.md](system.md), and build on the documents that are there. Make a new file only for a gap.

Suggest what to do with each old document: keep, point to, merge or retire. One that stays gets its row in the document map. Move or retire one only after a yes for that document, with a line at its top that says what replaced it. Delete nothing. Shortening the instructions file is a step of its own: show which lines go where.

## 4. Then improve

Write the other findings in the state or as "proposed" under "Changes". Suggest the one that would help most, and take it through [change.md](change.md).
