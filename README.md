# Operating model builder

A skill for AI coding agents that sets up how you and the agent work together on a job, and keeps improving it while the job runs. It is made for client work, a job in a company, or a project of your own, on the first day or already under way.

1. **The operating model** is how you work: what you make, who decides what, how the work flows, how you check it, and what helps you. You shape it together, from a one screen sketch.
2. **The operating system** is what enables both of you to work that way, such as files and skills. You design it together, and the agent builds it.

After that, both change with the work. The agent is a partner: it offers ideas and names risks once, and you stay in charge.

## Why

Three things go wrong when you hand a job to an agent:

- **It builds on its first reading of your words.** You notice when a lot already stands on it.
- **What you agreed is not written down in one place.** A new session does not have yesterday's conversation. It has what the agent saved to its memory: notes that it chose to keep, not an agreement that you shaped together.
- **A fixed process starts to manage you.** It asks for approvals that you do not care about, and reminds you of duties.

The skill answers them in that order. The agent shows that it understood you before it builds. The agreement lives in one short file that every session reads. And that file is yours: you change it by saying so.

## What a first reply looks like

This is a tiny job, from one test run of the skill. The owner has a file of run times, invented for the test, and says:

> I log my runs in runs.csv. Tonight I want a quick chart that shows whether I am getting faster. Before you build it, set up how we work together on this.

The agent reads the file and answers:

> Here is how I would run this. One yes and I start.
>
> 1. **What we make:** one picture from `runs.csv` that shows at a glance whether your minutes per km are coming down, with the answer in words in its title (my guess: it is for your eyes only).
> 2. **A real day:** after your next run you add a row, run the script again, and the picture redraws (my guess: you want to reuse it).
> 3. **Who decides:** you decide what "faster" means and when the chart is good enough; I choose how the script is written, and I only read `runs.csv`, never change it.
> 4. **Steps:** I write one small script, `chart.py`, run it and show you `chart.png`, then adjust it to your comments.
> 5. **How you try it:** open `chart.png`, or run `python chart.py` yourself; Python and matplotlib are already on this computer, so nothing gets installed.
> 6. **Notes:** I keep these lines, and where we stopped, in `OPERATING-MODEL.md` in this folder, with a short pointer in `CLAUDE.md`, so that a new session finds them.
> 7. **Hard stops:** I always ask before I message someone in your name, spend money, or delete something for good.
>
> One question. Your log holds 8 runs from 02/11/2026 to 21/12/2026: five of 5 km, two of 7.5 km and one of 10 km. A longer run is slower per km anyway, so one line through all of them would show dips that are not real. Which do you want?
>
> a) Pace by date, one colour per distance, with a trend line through the 5 km runs only.
> b) All runs on one line.
>
> I would take (a), and a plain yes means (a).

No file is written before the yes. Each run words it differently, and a bigger job gets more. On a vague ticket from a manager, the first reply in a test run held no plan at all: it showed the two ways to read the ticket, said which one it would take, asked three questions, and offered to draft a message to the manager for the two that only the manager can settle.

## Install

```
npx skills add navidmovafeghi/operating-model-builder -g
```

`-g` installs it for all your projects. Without it, the skill goes into the current project only. Or copy `skills/operating-model-builder` to `~/.claude/skills/`.

| To | Run |
|---|---|
| Update | `npx skills update operating-model-builder -g` |
| Remove | `npx skills remove operating-model-builder -g` |

It is written for Claude Code. Node is needed only for the `npx` commands and for the online skill search. Python 3 is needed only for the three optional scripts.

## Use

Say what you want, such as "set up how we work on this project", or type `/operating-model-builder` with a mode:

| Mode | When |
|---|---|
| `start` | A new job |
| `adopt` | A job that is already under way |
| `change` | Something should work differently |
| `checkpoint` | A look back at the end of a step or a week |
| `sweep` | A planned stop to go through the whole model and system |

While the job runs, plain words are enough:

| You say | What happens |
|---|---|
| "where are we?" | A summary of ten lines at most: what waits for you, which checks are due, what is done, and what the agent suggests next |
| "wrap up", or any goodbye | The agent writes the state, lists uncommitted work, suggests the next item, and stops |
| How you want something to work | The agent changes the model, and says in one line what now holds |

These work in later sessions without the skill being loaded, because the rules are in the job's own files.

During the set up, "just start" skips the questions: the agent names the one guess that would cost most if it is wrong, keeps its guesses marked, and goes on.

## How it works

**Stage 1: the model.**

1. The agent reads what the job already has: a brief, a ticket, a contract, notes. Where several papers disagree, it lays them next to each other.
2. When an open point would change what is made, for whom or why, it asks about that first.
3. It shows a sketch on one screen: what you make, who decides what, how the work flows, how you check it, what helps, and what is not known yet. Each guess is marked "(my guess)". Under the sketch are at most three questions, each with the answer it would take.
4. You change, strike or add anything, in any order. The agent names the weak spot that you may not see, and suggests what to leave out.
5. It proposes one set of skills for the job. No skills at all is a good answer.
6. After your yes, it writes `OPERATING-MODEL.md`, and a few lines in the instructions file that point to it.

**Stage 2: the system.** This stage is optional. For each thing in the model, the agent asks what you need to work that way without effort, and what the agents need to do so every time. Often the answer is nothing. Otherwise it can be a status page, a request log, a skill or a hook. It also settles which documents about the work the job keeps: a short map that says what each one holds, when a session reads it, and which event changes it. Each thing goes where your agent tool already loads it, such as an instructions file inside a folder, before the agent makes a way of its own. You accept each piece that runs by itself separately, and each one has a way to switch it off.

**Then the work starts,** with a small first piece that you can see or try, before the rest is built on it.

**While the job runs:**

- **A change** is one signal, one change, one reason. When you say how you want it, that is the yes. When the agent has the idea, it shows the old text, the new text and the reason, and waits. When nobody can know whether an idea works, it becomes a try with an end date, and from that date the agent asks once: keep it, adjust it or drop it?
- **A checkpoint** is an offer at the end of a step or a week. The agent compares the state with the repository, reads what you said since the last one, and brings at most three suggestions, looking for something to remove before something to add. You can take it, shorten it, move it or skip it.
- **A sweep** is a planned stop: at each milestone, and at least every 30 days in a job that runs that long. A checkpoint asks what happened since the last one. A sweep asks whether everything you have is still right. The agent reads the whole model, each piece of the system and each document, the history of the repository, what you said in the sessions since the last sweep, and what its memory holds about the job. Every part gets a verdict with its evidence: keep, fix, drop or better. You see one screen, and say yes, no or later to each. No new piece of work starts during it.

**A job that is already under way** goes through the same two stages, but the sketch comes from how the job really runs today. The agent also reads what you said in the earlier sessions of that folder, which shows what you asked for twice, corrected or stopped. Where a written rule and the practice differ, the agent takes the practice, and shows you the findings that matter most: two places that say different things, a statement that is no longer true, or work that exists only in a conversation. It deletes nothing. An old document moves or retires only after your yes for that document.

## It checks that it understood you

You say one thing, the agent understands another, and everything after that is built on the wrong base. The skill closes that gap before anything rests on it. The agent:

- says back what it understood in its own words, with an example from a real day
- asks when your words can mean two things, and shows you both
- names what you may have forgotten to say, and asks what a request is for
- never guesses the foundation in silence: why you make it, for whom, what done means, and who decides
- writes down your words with the meaning you agreed on, so that later sessions do not guess again
- starts with a small first piece that you can look at, before it builds the rest

It asks at most three questions at a time, and it does not ask again about what is settled. Small details stay guesses, marked as guesses.

## You stay in charge

- **What you say now beats what the files say.** The agent does it, and carries on from there.
- **It speaks up once.** It offers the better idea or names the risk in a line or two, and then follows your decision.
- **Either side can start.** The next item is a suggestion. When you bring something else, the agent takes it up and remembers where the other work stopped.
- **It adapts to you.** The first time you work differently from a rule, it goes along and notes it. The second time, it asks once whether that is the new rule. A no settles it.
- **The paperwork is the agent's.** It keeps the files up to date in the background.

**Hard stops** wait for your clear yes, every time, also in the middle of the work:

- a message to another person in your name
- spending money
- deleting something that cannot be recovered

**Stops that someone else holds,** such as a colleague's review or an approval from IT, are not yours to lift. The agent says once who holds it, offers to draft the request, and carries on with the work around it.

## It leaves room to think

A few things are fixed: your word, the hard stops, a foundation that you confirmed or chose to leave open, and the safety of secrets and personal data. Everything else is a default. The agent first thinks about what is special in your job, and then uses the skill to test its idea. It can change, drop or invent parts, and it tells you in one line what it did differently and why.

The model it writes leaves the same room to the agents who work with it later.

## Any size of job

The skill sizes the job first, and then uses only what that size needs:

| Size | Roughly | What you get |
|---|---|---|
| Tiny | An evening, or a demo | A few lines, one yes, and start |
| Small | Up to about a week | A short model, a few skills, one review |
| Medium | Several weeks, or a signed agreement | A yes where a wrong step is expensive, and a reviewer that did not build |
| Large | Several tracks at once, or a failure that does serious harm | Stricter checks, and a rule for changing the agreement |

Risk counts more than the amount of code: a small job that takes payments stays small, with stronger checks. When a job grows, you add the missing parts.

Who the job is for changes how it runs:

- **Client work:** the agreement sets the scope. The agent compares each request with it, and tells you which ones are changes. Prices, terms and dates come from you. Questions that only the client can answer are collected in one list, so that you send one message.
- **Company work:** the model fits inside the way the company already works, and uses its tickets, reviews and releases. Its files stay out of the shared repository, and the team's instructions file is left as it is. The agent asks what is allowed before it uses an outside service or installs a skill. A comment on a ticket or a reply in a review is a message in your name, so it waits for your yes. An area that you look after and that never ends gets one model, and each request is sized by itself.
- **Own work:** nobody else sets the scope, so it grows quietly. When a new idea arrives in the middle, the agent says once what it would delay, and you choose.

It is made for one owner who works with agents. In a programme with many teams, use it for your own part.

## What is in the model

One file, kept under about 150 lines or 2,000 words, and a little more in a large job, because every session reads it when it opens.

| Section | Holds |
|---|---|
| How we work together | The partner rules and the hard stops |
| 1. What we make | What, for whom, what done means, what is out, and your words with the agreed meaning |
| 2. Who decides what | You, the agents, and whoever the job is for |
| 3. How the work flows | The steps, with a gate where a wrong step is expensive |
| 4. How we check | Tests, reviews, checks in the real world, and safety |
| 5. What helps us | Each need, the skill for it, and how the work runs without that skill |
| Not known yet | Each open point, the reading that holds until then, and what will settle it |
| The system | Each piece, what it makes possible, and how to switch it off, and the map of the documents that the job keeps |
| Decisions and Changes | Dated, each with its reason. The rest of the file holds only the present |

The sections are a default. The agent leaves out what your job does not need, and adds what it does. Every need has a way to run without a skill, so the model works with no skills at all.

## What it writes

Nothing is written, installed or automated before your yes. After that, the agent keeps its files up to date in the background.

| What | Where | When |
|---|---|---|
| `OPERATING-MODEL.md` | The job's folder | Always: it is the model |
| A few lines that point to the model, and in Claude Code load it and the status page | The instructions file, such as `CLAUDE.md`, or a private one when that file belongs to a team | Always |
| `STATUS.md`, a request log, documents about the work, skills, a hook | The job's folder and its settings | Only the pieces you accept in the second stage |
| General lessons, with no names in them | `~/.operating-model/lessons.md` | After a checkpoint, when you say yes |

In a company, the files stay out of the shared repository.

To stop using it on a job, delete those files and the lines in the instructions file. A hook goes when you remove its entry from `.claude/settings.local.json`.

## Skills for the job

The agent plans by need, such as a review or a release, not by skill name. It searches this computer and online, combines one set, and proposes it for your yes. An online skill is read before it is installed, its scripts included, and checked: where it comes from, its licence, and whether it does anything outside its purpose. In company work, the agent first asks whether an outside search and new skills are allowed.

## Your data

- **Secrets and personal data stay out of files, logs and commits.** The model says where such a value is kept, not the value.
- **Real personal data about other people stays unopened.** What an agent reads goes to the company that runs the AI model. The agent works with invented records, and gives you a script to run on the real ones.
- **Search words for online skills go to an outside service.** The agent uses general words, with no name of a client, a company, a product or a person.
- **Lessons for other jobs are written in general words,** with no names, and only after your yes.
- **Earlier sessions are read on your computer.** To adopt a job, and at a checkpoint or a sweep, the agent reads what you said in that folder's earlier sessions, from the files that Claude Code keeps for about 30 days. A script prints your own messages and, when the agent asks for it, the end of its replies: tool output, and with it the content of your files, is left out. What the agent reads goes to the AI model, as the sessions themselves did.
- **The three scripts make no network calls.** `list_skills.py` and `past_sessions.py` only read, and `job_hook.py` reads the status page and keeps one small note in the temporary folder.

## Several sessions at once

More sessions build faster, but you still try everything, and what the sessions share is where it breaks. The skill has a reference for this: the shared base is built and reviewed first, each session gets its own copy of the code, one status page has a block for each session, and "list" in any session gives you ten lines at most from all of them.

## Optional automation

Many jobs have none. The agent offers a piece only when it clearly saves effort in your job, and each one needs its own yes. These examples are for Claude Code:

| Piece | What it makes possible |
|---|---|
| Change notice | A session that is already open hears that the model changed |
| Stop guard | Claude Code asks you before commands that reach other people, such as a push |

Automatic help informs. It does not block you, and it does not remind you of duties.

In Claude Code the model and the status page need none of this: two import lines in the instructions file load them when a session opens. When that file is the project's own `CLAUDE.md`, they load again after the conversation is compacted.

## What is in this repository

```
skills/operating-model-builder/
  SKILL.md      the partner rules, the checks on understanding, and the mode table
  modes/        one file for each mode: model, system, adopt, change, checkpoint, sweep
  reference/    read only when needed: the parts of the model and of the system,
                kinds of work, the skills plan, several sessions, first lessons
  templates/    the model, the status page, the request log, the pointer
  scripts/      list_skills.py, past_sessions.py and job_hook.py, all optional
evals/          seven test jobs, not installed with the skill
```

An agent loads `SKILL.md`, then the mode, then only the references that the job needs. A tiny job reads two files before its first reply.

## Tests

[evals/](evals/) holds seven jobs to try the skill on after a change: a tiny job, a vague ticket from a manager, a brief and an agreement that disagree, an owner who says "just start", the design of the second stage with its document map, a later session that asks where the work stands, and a sweep after five weeks. Each has the owner's words, the files the job already has, and what a good result looks like. Run one by hand, or all of them with `claude plugin eval`: see [evals/README.md](evals/README.md).

Building the second stage, adopting a job and changing a model have no test case yet.

## Licence

MIT: see [LICENSE](LICENSE).
