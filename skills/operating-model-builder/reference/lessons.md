# First lessons

General lessons from earlier work. Propose the ones that fit the job, and name them when you show the model. The owner's own library is `~/.operating-model/lessons.md`. When the two disagree, the owner's library wins.

## Sessions and state

- Keep the state in a file. A conversation ends, and its state ends with it.
- Update the status when work fails, not only when it finishes.
- Report another session's work only from the status file and the repository history.
- A session that was open before a rule changed does not know the rule. Tell it to read the model again.
- Start every session in the same folder, so that there is one memory.

## Agents

- Brief each agent with the exact paths it may delete.
- Tell each agent whether it may start other agents, and to wait for its own background commands.
- Commit in groups during a long fix round. A network drop can otherwise leave one large uncommitted change.
- Resume a stopped agent with its context. A new one starts from zero.
- Run one full test run at a time. Parallel runs on one machine slow each other down.

## Reviews

- Give every review the **bug hunt list**: races; a check followed by a write; data that leaves the device; backups, and where else the data lives; accounts that could mix; licences.
- A fix round that changes rules gets its own review. Fixes add bugs too.
- Make a release build after each change to the core. Release compilers catch what tests miss.
- Check every statement meant for another person against the code before it is sent.
- An agent can write a wrong check. Confirm the expected result before a person spends time on it.

## Requests and scope

- Compare every request with the agreed scope before replying.
- When the build moves away from the signed wording, go back to the wording or ask the requester.
- Record the date of each request and each reply when waiting time counts.
- Get the design direction approved in writing before the full design starts.

## Working together

- A rule that the owner keeps passing by is the wrong rule. Ask once, then change it.
- Say a risk once and clearly. Said again, it becomes noise.
- A process that the owner must feed gets dropped. Let the agents do the paperwork.

## The owner's time

- Paperwork grows. Give the owner a short digest of what needs a decision.
- "Decide alone" moves the reading to later. Agree first which decisions the owner wants to see.
- Run real world checks as soon as each one is possible. A long list at the end hides the worst surprises.

## Skills

- A skill that only the owner can start stops unattended work. Plan where it runs.
- Skills from different sets can keep the same thing in different files. Settle on one place before the work begins.
- In the owner's library, this part holds one line for each skill that was tried: the need, the skill, whether it worked, the kind of job, the date.

## How much process

- When a check finds real problems, keep it. When it finds none for several rounds, do it less often.
