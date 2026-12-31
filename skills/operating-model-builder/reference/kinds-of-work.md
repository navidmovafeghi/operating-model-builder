# Kinds of work

Who the job is for shows the kind, and the kind is a first guess at how the job runs. When a job mixes two or fits none, keep every promise to other people, and shape the rest to the job.

| | Client work | Company work | Own work |
|---|---|---|---|
| **Requester** | The client | A manager, a product owner or another team | Nobody |
| **Source of truth** | The agreement and the brief | The ticket or the brief, and the company's rules | The owner's brief |
| **Who decides** | The client decides the scope and approves the look. The owner decides everything else | The manager or product owner decides the scope and the dates. The team decides the coding rules. The owner decides how the work is done: the design, the tests, what the user sees | The owner |
| **Gates** | The client's approvals and the payment points | The company's own reviews, tests and release steps | The owner's own checks |
| **Delivery** | Handover and a fix period | A merge or a release, and a note for whoever looks after it next | A release |
| **Repository** | Often seen by the client | Shared with colleagues | The owner's |

## Company work

The model fits **inside** the way the company already works.

- **Company rules come first.** Read the contributing guide, the team's instructions file, the review and release rules, and the security rules. Point to them in the source of truth. Where the company has a step (tickets, reviews, releases), use that step in the build flow and do not build a second one.
- **The model belongs to the owner, not to the team.** Keep its files out of the shared repository, and leave the team's `CLAUDE.md` or `AGENTS.md` as it is. The pointer goes in a private instructions file. The team can adopt the model later, when the owner and the team want that.
- **Ask what is allowed** before you use an outside service or install a skill: some companies permit only approved tools. This includes the online skill search. When the owner does not know, use the installed skills, and note the question.
- **Company information stays inside.** Search words, lessons and examples hold no company name, no internal project name and no internal detail.
- **Other people are reached by the owner.** A comment on a ticket, a review reply or a chat message is a message in the owner's name, so it is a hard stop.
- **Status for others.** A manager or a team often wants a regular update. When the owner wants help with it, draft it from `STATUS.md` in the form the company uses.

**An area instead of a project.** An employee often looks after something that does not end, with many small requests. Ask about this with the first sketch. When tickets come regularly, recommend **one model for the area**, set up once, instead of one for each ticket. Then the build flow is a loop: take a request, agree what done means, do it, check it, deliver it. Size each request by itself: most stay light. There is no last step, so offer a checkpoint each week or two.

## Client work

- The agreement sets the scope. Compare each request with it, and tell the owner which ones are changes.
- The owner speaks for the job. Prices, terms and dates come from the owner.
- In a signed job, find these in the agreement, and name each one that is missing: what the client must provide and by when, what happens when the client causes a delay, who can approve on the client's side, which dates carry a penalty, and how a change is agreed.
- Collect the questions that only the client can answer in one list, so that the owner sends one message and not nine.
- Client data goes to no outside service that the agreement does not allow.

## Own work

- Nobody else sets the scope, so it grows quietly. When a new idea arrives in the middle, say once what it would delay, and let the owner choose.
- Leave out what only serves other people: requests, handover and the gates of others.
