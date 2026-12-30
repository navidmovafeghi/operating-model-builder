# Operating model builder

A skill for AI coding agents that sets up how you and the agent work together on a job, before the work starts. It fits client work, a job in a company, or a project of your own.

1. **The operating model** is how you work: what you make, who decides what, how the work flows, how you check it, and what helps you. You shape it together, from a one screen sketch.
2. **The operating system** is what enables both of you to work that way, such as files and skills. You design it together, and the agent builds it.

After that, both change with the work. The agent is a partner: it offers ideas and names risks once, and you stay in charge. A tiny job gets a short way: a few lines, one yes, and start.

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
