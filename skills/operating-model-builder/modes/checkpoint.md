# Checkpoint: what should change?

A checkpoint is an **offer**. The state says when the next one is due, if the owner wants them: at the end of a step or a milestone, or each week or two when there are none. Offer it in one line, at a natural pause. The owner can take it, shorten it, move it or skip it. When they skip it, do step 1 in the background, raise only what would hurt to miss, and put the next one in the state, so that the same one is not offered twice.

## 1. Look

Read what was written since the last checkpoint, and what the owner said in that time: for Claude Code, [scripts/past_sessions.py](../scripts/past_sessions.py) with `--since <day>` prints it. Compare the state with the repository. Answer from the evidence. These questions often find something: skip the ones that do not fit this job, and add your own. "Nothing" is a good answer when it is true.

1. Did the last changes help, and which try has ended?
2. What failed, or nearly failed?
3. What did the owner ask more than once, or do differently from the model?
4. Which rule, file, skill or automatic piece did nobody use, which document is no longer true, and which check never found anything?
5. What is settled now that was "not known yet"?
6. Which real world check is overdue?
7. Where did we build something other than the owner meant, and what would have shown it earlier?
8. What does the agent tool's memory hold about this job that the model lacks, or says differently?

You see only what was written down, so ask the owner as well: "What annoyed you since last time?"

## 2. Talk

On one screen: what matters, then **at most three** suggestions, the most useful first. Look for something to remove before something to add. Take each one the owner picks through [change.md](change.md). When there is more to fix than three suggestions can hold, or the same thing came up at the last checkpoint too, suggest a [sweep](sweep.md).

## 3. Keep the lessons

Pick what would help a different job. Write it in general words: no names, no client, no company, no product, no secret. After the owner's yes, add it to `~/.operating-model/lessons.md`, under the headings of [reference/lessons.md](../reference/lessons.md) that you need. For each skill that was tried, add one line under "Skills": the need, the skill, whether it worked, the kind of job, the date. Sharpen an old lesson when the new one repeats it, and keep the file under 200 lines.

## 4. Close

Add a line "checkpoint" under "Changes", and put the next date or step in the state. At the last checkpoint of a job, write "closed" there and in the model.
