# Parts for the system

Things that have worked, to choose from. Take only what this job needs, and use something else when it fits better.

## The home

One folder holds the files, and every session starts there. Sessions started in different folders split their memory.

The code repository is the home, unless the files hold something that other people who can see it should not read, such as notes about a client or a colleague. A company's shared repository is never the home, and neither is a repository that [several sessions](several-sessions.md) will work in at once. Then take the first of these that fits:

1. **A private parent folder, with the code repository inside it.** Use a folder for this job or area only, because an instructions file there also reaches every other repository below it. Suggest version control for it, with the code folder ignored, unless [several sessions](several-sessions.md) work there.
2. **The code repository, with the files ignored.** In a shared repository use the private list, `.git/info/exclude`, because `.gitignore` belongs to the team. Put the pointer in the agent tool's private instructions file, such as `CLAUDE.local.md`. Ignored files have no history, so move finished items to an archive file.

When a closed model is in the home, move its files to `archive/<job name>/` first.

## Files

| File | When | Keep it under about |
|---|---|---|
| `OPERATING-MODEL.md` | Written in stage 1. It also holds the decisions and the changes | 150 lines or 2,000 words, in a large job 200 lines or 2,500 words |
| `STATUS.md` | The work takes more than one session, and no board or ticket already shows the state | 80 lines |
| `REQUEST-LOG.md` | Requests come from someone else, and no ticket system keeps them | 5 lines for each entry |
| `DECISIONS.md`, `MODEL-CHANGES.md` | Only when the model passes its limit: move that section out, and leave a link | 8 lines for each entry |

When a file is full, finished items leave it. The version history keeps them, or an archive file when there is none.

## The document map

Those files hold how we work and where the work stands. A job also keeps documents about the work itself: why the thing is built this way, its terms, the plan for a piece, what was learned. The map names them, so that each session reads the right one at the right moment, and none is written for nobody.

**A document earns a row** when a reader keeps meeting a question that the code, its settings and its history do not answer: the reason behind a choice, a trap, a rule that comes from outside. Name the reader and the question. What the repository already shows stays there, because a copy goes stale.

A **tiny** job has no map, and a **small** one usually has none: add a row when the same question comes back. A **medium** job has a few rows. A **large** job has a row for each document, with who owns it and when it retires.

A row says what the document holds and for whom, when to read it, and which event changes it. The rows go under "The system" in the model. A paper that the model already names, such as the ones under "What wins", needs no row.

**Let the agent tool load it.** Put each thing where the tool already reads it at the right moment, before you write a rule that sends a session to read it:

- **The instructions file** holds what every session needs on every turn, in 100 lines at most.
- **An import line in the instructions file** loads a whole file when a session opens. The pointer ends with two, `@OPERATING-MODEL.md` and `@STATUS.md`. Claude Code loads them again after the conversation is compacted, when the pointer is in the `CLAUDE.md` at the root of the project. An import costs as much context as the same text in the instructions file, so other documents wait for their moment. From a session started in a folder below the home, Claude Code asks the owner once to allow it.
- **A folder's own instructions file, or a rule limited to its paths,** holds what only that part of the code needs. Claude Code reads both only when the work touches those files.
- **Memory** holds facts about the owner and their preferences.
- **Skills** hold procedures that come back.
- **Settings and hooks** hold what must happen every time, without judgement.
- **An agent's brief** holds its task, its paths and its limits, and points to the safety list in the model.

When two places say the same thing, one keeps it and the other points to it.

## Keeping the state

- Update the state when work starts, finishes or fails, so that a session can close at any moment without loss.
- An agent that stopped by accident is "failed" until someone resumes it. Work closed by the owner is "paused".
- Write "running" only for work that this session started and can still see. For other sessions, write what the files and the repository show.
- At "wrap up", or any clear goodbye: write the state, list uncommitted work, suggest the next item, and stop.
- At "where are we?": say what waits for the owner, which checks are due, and what you suggest. Leave the choice open.

## Automatic help

Optional, and many jobs have none: the pointer already asks for the same things, with less certainty. Offer one when it clearly saves effort in **this** job, or when something in the model keeps being forgotten. These examples are for Claude Code:

| Example | What it makes possible | Worth offering when |
|---|---|---|
| **Change notice** | A session that is already open hears that the model changed. It stays silent otherwise | More than one session is open at a time |
| **Stop guard** | Claude Code asks the owner before commands that reach other people, such as a push | Others see the repository |

Automatic help informs. It does not block the owner, and it does not remind them of duties.

**Change notice.** Copy [scripts/job_hook.py](../scripts/job_hook.py) to `.claude/hooks/job_hook.py` in the home. Merge this into `.claude/settings.local.json` in the home, and keep what is already there. Use `python3` where `python` does not run:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "hooks": [{ "type": "command", "command": "python \"${CLAUDE_PROJECT_DIR}/.claude/hooks/job_hook.py\"", "timeout": 10 }] }
    ]
  }
}
```

On Windows without Git Bash, Claude Code runs hooks in PowerShell: write `$env:CLAUDE_PROJECT_DIR` in place of `${CLAUDE_PROJECT_DIR}`.

Test it from the home. It must name the model version in `STATUS.md`:

```
python .claude/hooks/job_hook.py --check
```

**Stop guard.** Merge "ask" rules into the same file, for the commands this job really uses:

```json
{ "permissions": { "ask": ["Bash(git push *)", "Bash(gh pr create *)"] } }
```

The rules match how a command is written, so another spelling can pass. The guard is a safety net; the hard stops in the model still hold.

**To switch one off,** remove its entry from `.claude/settings.local.json`. New sessions then start without it.
