# Operating model builder

A skill for AI coding agents that sets up how you and the agent work together on a job, and keeps improving it while the job runs. It is made for client work, a job in a company, or a project of your own, on the first day or already under way.

1. **The operating model** is how you work: what you make, who decides what, how the work flows, how you check it, and what helps you. You shape it together, from a one screen sketch.
2. **The operating system** is what enables both of you to work that way, such as files and skills. You design it together, and the agent builds it.

After that, both change with the work. The agent is a partner: it offers ideas and names risks once, and you stay in charge.

## It checks that it understood you

You say one thing, the agent understands another, and everything after that is built on the wrong base. The skill closes that gap before anything rests on it. The agent:

- says back what it understood in its own words, with an example from a real day
- asks when your words can mean two things, and shows you both
- names what you may have forgotten to say, and asks what a request is for
- never guesses the foundation in silence: why you make it, for whom, what done means, and who decides
- writes down your words with the meaning you agreed on, so that later sessions do not guess again
- starts with a small first piece that you can look at, before it builds the rest

It asks at most three questions at a time, and it does not ask again about what is settled. Small details stay guesses, marked as guesses.

## It leaves room to think

A few things are fixed: your word, the hard stops, a foundation that you confirmed or chose to leave open, and the safety of secrets and personal data. Everything else is a default. The agent first thinks about what is special in your job, and then uses the skill to test its idea. It can change, drop or invent parts, and it tells you in one line what it did differently and why. When nobody can know whether an idea works, it offers a try with an end date.

The model it writes leaves the same room to the agents who work with it later.

## Any size of job

The skill sizes the job first, and then uses only what that size needs:

| Size | Roughly | What you get |
|---|---|---|
| Tiny | An evening, or a demo | A few lines, one yes, and start |
| Small | Up to about a week | A short model, a few skills, one review |
| Medium | Several weeks, or a signed agreement | A yes where a wrong step is expensive, and a reviewer that did not build |
| Large | Several tracks at once, or a failure that does serious harm | Stricter checks, and a rule for changing the agreement |

Risk counts more than the amount of code: a small job that takes payments stays small, with stronger checks. When a job grows, you add the missing parts. Work that never ends, such as an area you look after in a company, gets one model, and each request is sized by itself.

It is made for one owner who works with agents. In a programme with many teams, use it for your own part.

## What it writes

Nothing is written, installed or automated before your yes. After that, the agent keeps its files up to date in the background.

| What | Where | When |
|---|---|---|
| `OPERATING-MODEL.md` | The job's folder | Always: it is the model |
| A few lines that point to the model | The instructions file, such as `CLAUDE.md`, or a private one when that file belongs to a team | Always |
| `STATUS.md`, a request log, skills, a hook | The job's folder and its settings | Only the pieces you accept in the second stage |
| General lessons, with no names in them | `~/.operating-model/lessons.md` | After a checkpoint, when you say yes |

In a company, the files stay out of the shared repository.

## Install

```
npx skills add navidmovafeghi/operating-model-builder -g
```

Or copy `skills/operating-model-builder` to `~/.claude/skills/`.

## Use

Say what you want, such as "set up how we work on this project", or type `/operating-model-builder` with a mode:

| Mode | When |
|---|---|
| `start` | A new job |
| `adopt` | A job that is already under way |
| `change` | Something should work differently |
| `checkpoint` | A look back at the end of a step or a week |

It is written for Claude Code. The two scripts are optional and need Python 3.

## Licence

MIT: see [LICENSE](LICENSE).
