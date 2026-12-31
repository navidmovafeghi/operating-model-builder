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

Another file is fine when the job needs one: design it for whoever reads it. When a file is full, finished items leave it. The version history keeps them, or an archive file when there is none.

**What goes where:**

- **The instructions file** holds what every session needs on every turn, in 100 lines at most.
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
| **Status on open** | Nobody has to ask "where are we?", also after the conversation is compacted | Sessions open and close often |
| **Change notice** | A session that is already open hears that the model changed. It stays silent otherwise | More than one session is open at a time |
| **Stop guard** | Claude Code asks the owner before commands that reach other people, such as a push | Others see the repository |

Automatic help informs. It does not block the owner, and it does not remind them of duties.

**Status on open, and change notice.** Copy [scripts/job_hook.py](../scripts/job_hook.py) to `.claude/hooks/job_hook.py` in the home. Merge this into `.claude/settings.local.json` in the home, with only the events that the owner accepted, and keep what is already there. Use `python3` where `python` does not run:

```json
{
  "hooks": {
    "SessionStart": [
      { "hooks": [{ "type": "command", "command": "python \"${CLAUDE_PROJECT_DIR}/.claude/hooks/job_hook.py\"", "timeout": 10 }] }
    ],
    "UserPromptSubmit": [
      { "hooks": [{ "type": "command", "command": "python \"${CLAUDE_PROJECT_DIR}/.claude/hooks/job_hook.py\"", "timeout": 10 }] }
    ]
  }
}
```

On Windows without Git Bash, Claude Code runs hooks in PowerShell: write `$env:CLAUDE_PROJECT_DIR` in place of `${CLAUDE_PROJECT_DIR}`.

Test it from the home. It must print the status:

```
echo '{"hook_event_name":"SessionStart","session_id":"test"}' | python .claude/hooks/job_hook.py
```

**Stop guard.** Merge "ask" rules into the same file, for the commands this job really uses:

```json
{ "permissions": { "ask": ["Bash(git push *)", "Bash(gh pr create *)"] } }
```

The rules match how a command is written, so another spelling can pass. The guard is a safety net; the hard stops in the model still hold.

**To switch one off,** remove its entry from `.claude/settings.local.json`. New sessions then start without it.
