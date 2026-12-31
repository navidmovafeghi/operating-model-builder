# Sweep: stop and go through everything

A checkpoint asks what happened since the last one. A sweep asks whether **everything we have** is still right: every part of the model, every piece of the system, every document. It is a planned stop that the owner agreed to, and no new piece of work starts during it.

**When.** The state names the next one. A tiny job has none, and a small one only when it runs past a month. Otherwise: at each milestone, and at least every 30 days, because Claude Code keeps its conversations for about that long. Also when the owner says "sweep", when two checkpoints in a row found the same thing, or when the job itself changed. When one is due, say so in one line, and suggest when to stop for it. The owner can move it: then write the new day in the state.

## 1. Gather

Read all of it, not only what changed:

- the model, the state, the pointer, and each piece and document that "The system" names
- "Changes" and "Decisions" from the start, with what was refused, proposed or tried
- the history of the repository since the last sweep, compared with the state: where the two differ, that comes first
- what the owner said: for Claude Code, [scripts/past_sessions.py](../scripts/past_sessions.py) with `--since <day of the last sweep>` prints the owner's words from this folder's sessions, and `--replies` adds what an agent promised. Its first lines list the rest, such as sessions that the owner kept or copied from another computer. Say which days you could not read
- what the agent tool's memory holds about this job

Look in the owner's words for what no file shows: a request made twice, a correction, an interruption, a "no", a rule explained again, a permission given again.

## 2. Give everything a verdict

Go through the model line by line, then the system piece by piece, then the documents and the skills. Each one gets a verdict, with the evidence for it:

| Verdict | When |
|---|---|
| **Keep** | It was used, and it did what it is for. A rule whose occasion has not come yet is kept too: say so |
| **Fix** | It is wrong, unclear or no longer true, or the practice, the memory or another file says something else |
| **Drop** | Its occasion came and nobody used it, it never found anything, or another place says the same |
| **Better** | It works, and you see a way that serves this owner more. Something that is missing belongs here too |

Then ask: knowing what we know today, how would we set this job up?

Done when nothing is left without a verdict. A "keep" needs evidence like the others: say what showed that it was used.

## 3. Decide together

Show one screen: how much is kept, in a line, then every fix, drop and better, the weightiest first, each with its evidence and what you would do. Put together what one decision settles. Where the memory and the model differ, ask which one holds. Offer the rest when it does not fit. The owner says yes, no or later to each: a no goes under "Changes" as "refused", a later as "proposed". Note in the state what waits for an answer, so that nothing is lost when the session closes.

## 4. Apply

Make the accepted changes as "Making the change" in [change.md](change.md) says, as one new version with a line for each change. Then check the whole: the model is under its limit, no place still states an old rule, and the version is the same everywhere.

## 5. Close

Keep the lessons as step 3 of [checkpoint.md](checkpoint.md) says. Add a line "sweep" under "Changes", and put the next sweep and the next checkpoint in the state.
