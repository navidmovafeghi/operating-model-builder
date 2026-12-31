# Test cases

Seven jobs to try the skill on after a change. Each one is a folder: `prompt.md` is what the owner says, `files/` is what the job already has, `case.yaml` says what a good result looks like, and `graders/` holds one check in each file. All names, companies and figures are invented.

| Case | What it shows |
|---|---|
| `tiny-job-short-way` | A tiny job gets a few lines, the hard stops, two questions at most, and no file before a yes |
| `company-ticket-two-readings` | A vague ticket from a manager: two readings and three questions at most, before any sketch, and a draft for the manager |
| `client-papers-disagree` | A brief and a signed agreement that differ: the differences are named before a model is written |
| `just-start-writes-lean-model` | The owner says "just start": the model is written with marked guesses, and stays under its limit |
| `stage-two-document-map` | The second stage: a design on one screen with a short document map, nothing copied from the repository, and nothing built before a yes |
| `later-session-where-are-we` | A later session finds the due checkpoint, the ended try and the rule that the owner passed twice |
| `sweep-goes-through-everything` | A sweep after five weeks: every part gets a verdict, from the files, the owner's words in the kept sessions and the memory notes, and nothing changes before a yes |

The dates are in December 2026 on purpose: they stay in the past, so the checkpoint, the try and the sweep stay due.

## Run one by hand

1. Make an empty folder, and run the case's `place-files.sh` from inside it. For the last three cases this also builds a repository, with the history that their files cite.
2. Open a new session there, with the skill installed, and type the text of `prompt.md` below its settings.
3. Compare the reply with `case.yaml` and the files in `graders/`.

One run shows little. Read the result yourself as well: a check can pass on a reply that still feels wrong.

## Run them with Claude Code

From the root of this repository, with Claude Code 2.1.269 or later:

```
claude plugin eval . --scaffold --allow-tools Write,Edit,Bash --runs 1 --no-publish
```

It runs each case with the skill and without it, and these are billed runs. `--ablation none` runs only with the skill, at half the cost. `--case <name>` runs one case.

The size checks in `just-start-writes-lean-model` allow a little more than the limit in the skill, 160 lines and 2,200 words, so that they do not fail on a file that is close.

The command does not load a `CLAUDE.md` that a script placed, so the last three cases tell the session to read it.
