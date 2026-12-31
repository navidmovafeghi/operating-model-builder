# Stage 2: design and build the system

The model says how we work. The system **enables both the owner and the agents to work that way**. Start this stage only when the owner has accepted the model.

## 1. Design it

Read the model and [reference/system-parts.md](../reference/system-parts.md). Go through the model, and ask two questions about each thing in it:

- **What does the owner need** to work this way without effort? For example: to see where things stand, to find a decision, to change a rule by saying so.
- **What do the agents need** to work this way every time? For example: to know the state when a session opens, to know the rules, to have the right skill.

Answer each need with the lightest means that works. Often that is nothing: the model alone is enough. Otherwise it can be a file, a skill, a script, a setting, a hook, a tool that the owner already uses, such as a ticket board, or something you make for this job. **These are options, not a list to fill.** Prefer what the owner already has, and what the agent tool already does by itself, over something new.

The pointer from stage 1 is already there. Many jobs need only a status file on top of it, and the skills from stage 1. Which documents about the work this job keeps is settled with "The document map" in the reference file above. For two or more sessions at once, read [reference/several-sessions.md](../reference/several-sessions.md). When the owner says "do I need that?", the answer is often no: keep the state in the model instead.

## 2. Settle it together

Show the design on one screen: each piece, what it makes possible, for whom, and where it goes. For a document, say also when a session reads it and which event changes it. Shape it with the owner, as in stage 1: they can change, strike or add anything.

Ask separately about each piece that runs a program by itself, such as a hook, and say how to switch it off. A file that the agent tool only loads is not such a piece. When the owner refuses a piece that a rule in the model needs, change the rule with them.

## 3. Build it

Build what the owner accepted, and nothing else:

- **Files:** from [templates/](../templates/). Shape them to this job. Only the line "Model version" in `STATUS.md` keeps its form, because the hook reads it.
- **Documents:** write the ones that can be true today. A row whose moment has not come stays a row.
- **Pointer:** add what the new pieces need, such as `STATUS.md` in its first line, and the line that loads it.
- **Skills:** install the accepted online ones one at a time, at user level: `npx --yes skills add <owner/repo@skill> -g -y`. Without `-g`, a skill stays in this job's home, which suits an owner who already has many. Run `scripts/list_skills.py` again to see that each one is there. When the backbone has a setup skill, this is its moment.
- **Anything automatic:** see "Automatic help" in [reference/system-parts.md](../reference/system-parts.md).

Then fill "The system" in the model: each piece, what it makes possible, and how to switch it off, and the document map when there is one.

## 4. Try it

- No `{{` is left in any file, and the version is the same everywhere it is written.
- Run each automatic piece once, and read what it does.
- Go through the first morning in your head: the owner opens a session, and then what? Whatever stops them there is still missing.
- The team's files and the code repository are unchanged, apart from what the owner agreed to.

## 5. Start the work

As in "Start the work" at the end of [model.md](model.md): a first piece that the owner can see or try, and a closing message.
