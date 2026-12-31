# First lessons

General lessons from earlier work. Propose the ones that fit the job, and name them when you show the model. The owner's own library is `~/.operating-model/lessons.md`. When the two disagree, the owner's library wins.

## Agents

- Tell each agent to wait for its own background commands.
- Commit in groups during a long fix round. A network drop can otherwise leave one large uncommitted change.
- Resume a stopped agent with its context. A new one starts from zero.
- Run one full test run at a time. Parallel runs on one machine slow each other down.

## Reviews

- Give every review the **bug hunt list**: races; a check followed by a write; data that leaves the device; backups, and where else the data lives; accounts that could mix; licences.
- A fix round that changes rules gets its own review. Fixes add bugs too.
- Make a release build after each change to the core. Release compilers catch what tests miss.
- An agent can write a wrong check. Confirm the expected result before a person spends time on it.

## Requests and scope

- When the build moves away from the signed wording, go back to the wording or ask the requester.
- Record the date of each request and each reply when waiting time counts.

## The owner's time

- Paperwork grows. Give the owner a short digest of what needs a decision.
- "Decide alone" moves the reading to later. Agree first which decisions the owner wants to see.

## Skills

- In the owner's library: one line for each skill that was tried.

## How much process

- When a check finds real problems, keep it. When it finds none for several rounds, do it less often.
