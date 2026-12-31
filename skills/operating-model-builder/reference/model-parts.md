# The parts of the model

Defaults to test your own sketch against, not a form to fill. The safety list is the exception: only the owner can loosen a line of it, and only where no agreement, company rule or law forbids it.

## Size

| Size | Fits when |
|---|---|
| **Tiny** | A toy, a demo or an evening of work. Take the short way in [model.md](../modes/model.md): the owner tries it out, and that is the check |
| **Small** | About a week of work or less, one session at a time, nothing signed |
| **Medium** | A signed agreement, or several weeks of work, or other people plan their own work around the result |
| **Large** | Several tracks at once under a firm commitment, or a failure could harm people, break the law or lose a lot of money |

Between two sizes, take the smaller one and raise single parts. Risk raises a part; the amount of code does not.

| Part | Small | Medium adds | Large adds |
|---|---|---|---|
| **1. What we make** | A paragraph, or a ticket | Which document wins on what | How a change to the agreement is made |
| **2. Who decides what** | The owner and one agent; either can build | A reviewer that did not build | What each role never does |
| **3. How the work flows** | Agree, build, deliver | A gate where a wrong step is expensive | Payments, and what others must provide for each step |
| **4. How we check** | Tests, one review, real world checks | A review at each milestone; statements to other people checked | A list of the risky parts, agreed with the owner |
| **5. What helps us** | A few skills | One backbone | Skills checked again before a release |

## 2. Who decides what

- The owner decides the hard stops, and everything that the "Who decides" line in [kinds-of-work.md](kinds-of-work.md) gives them. Agents decide the small choices inside that, and log each one that a later session could question. The owner can take any of them back.
- Settle when agents may interrupt. Without a wish from the owner, take this and mark it as a guess: when a piece is ready to try, and at once when nothing useful can go on without them.
- **Summary for the owner:** ten lines at most: decisions needed, checks due, done, next. When agents work alone for a while, list only the decisions that the owner may want to reverse.

## 3. How the work flows

The flow follows the job: a repair, a piece of research and a new product each move in their own way. The riskiest unknown comes first. When nobody has built a thing before, start with a small trial of just that, in real conditions, with a clear pass or fail.

A **gate** is a point where someone says yes before the work goes on. A gate that the owner holds is a check that the model offers: the owner can pass it by saying so, and the model notes what was left unchecked. A gate that someone else holds is a promise to that person.

## 4. How we check

| Claim | Evidence |
|---|---|
| "The tests pass" | The command and its output, from this version of the code |
| "The bug is fixed" | A test that failed before the fix and passes now |
| "It is reviewed" | A review by an agent or a person that did not write it |
| "Another session has finished" | The state and the commits |
| A statement for another person | The code or the document it describes, compared before it is sent |
| "It works on a real device, server or store" | A real world check, with a date and a result |

**Real world checks** cover what tests cannot reach. List them at the start. Run each one at the first build that makes it possible, and again before release. When nobody on the job can run one, say so on the first day.

**Risky parts get a second review,** by an agent that looks only for harm, after the fixes of the first one. Size does not decide this. Suggest a list, and let the owner strike from it: money, logins and who can see what, personal data, moving or deleting data, and what other parts are built on. For the rest, one review is usually enough.

**Safety:**

- Each agent knows which paths it may change, and which it may delete.
- Agents start other agents only when their brief says so.
- Secrets and personal data stay out of files, logs, commits and briefs.
- **Agents do not open real personal data about other people.** What an agent reads goes to the company that runs the AI model. Work with invented records, and give the owner a script to run on the real ones. When the owner wants it otherwise, first ask whether the agreement, the company or the law allows it.
- **When someone's personal story is the work itself,** such as an interview or a biography, the person it is about agrees first, through the owner: that an agent reads it, what it becomes, and that they can take any of it back. Until then, work without it.
- Agents do not quote prices, accept terms, promise dates, or send messages to other people.
- The hard stops, and the stops that someone else holds, are in every agent's brief.
- A new dependency has its licence checked first.

## Extras

An extra is **off** while nothing points to its need, **not yet** while it may be needed but its start has not come, and **on** from its start. Write an extra that is on as a line or two under the part it belongs to. The list is open: add one of your own when the job has a need that is not here.

| Extra | Needed when | On from | Settle |
|---|---|---|---|
| **Milestones** | More than about a week of building | The spec is agreed | What ends a milestone; the loop, such as plan, build, check, commit, review, fix, release build |
| **Tracks** | Two or more sessions at once | The second session opens | See [several-sessions.md](several-sessions.md) |
| **Requests** | Someone other than the owner asks for things | The first request | Where requests are kept, how each is sorted (in scope, a change, excluded), who replies |
| **Working alone** | Agents work while the owner is away | The owner says when | What agents may do alone, and what makes them stop |
| **Design** | The look matters and someone must approve it | Someone gives, or is asked for, a direction | The stages, who approves, where the approval is written down |
| **Infrastructure** | The job needs hosting | The hosting or its access is known | What the host can run, who holds each account, how to deploy and undo |
| **Release** | The product goes to a store or to users | Access arrives, or a date is set | Accounts, listing, test period, how to roll back |
| **Handover** | Someone else takes over, or there is a fix period | The release date is set | Who receives what, and how a later report is sorted |
| **Map** | The owner wants a picture | The owner asks | One HTML page drawn from the model, with its version |
