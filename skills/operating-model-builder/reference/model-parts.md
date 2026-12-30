# The parts of the model

Defaults to sketch with. The owner can change any of them.

## Size

| Size | Fits when |
|---|---|
| **Tiny** | A toy, a demo or an evening of work. Take the short way in [model.md](../modes/model.md): the owner tries it out, and that is the check |
| **Small** | About a week of work or less, one session at a time, nothing signed |
| **Medium** | A signed agreement, or several weeks of work, or other people plan their own work around the result |
| **Large** | Several tracks at once under a firm commitment, or a failure could harm people, break the law or lose a lot of money |

Between two sizes, take the smaller one and raise single parts. Risk raises a part; the amount of code does not. A small job with payments or personal data stays small, with stronger checks. Rules and reviews that a company already has fit any size: point to them.

| Part | Small | Medium adds | Large adds |
|---|---|---|---|
| **1. What we make** | A paragraph, or a ticket | Which document wins on what | How a change to the agreement is made |
| **2. Who decides what** | The owner and one agent; either can build | A reviewer that did not build | What each role never does |
| **3. How the work flows** | Agree, build, deliver | A gate for each step | Payments, and what others must provide for each step |
| **4. How we check** | Tests, one review, real world checks | A review at each milestone; statements to other people checked | A second review of each round of fixes |
| **5. What helps us** | A few skills | One backbone | Skills checked again before a release |

## 2. Who decides what

- The owner decides the hard stops, and everything that the "Who decides" line in [kinds-of-work.md](kinds-of-work.md) gives them. Agents decide the small choices inside that, and log each one that a later session could question. The owner can step into any decision, and can take any of them back.
- Settle when agents may interrupt: at each decision, at each step, or only at a milestone.
- **Summary for the owner:** ten lines at most: decisions needed, checks due, done, next. When agents work alone for a while, list only the decisions that the owner may want to reverse.

## 3. How the work flows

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

**Safety:**

- Each agent knows which paths it may change, and which it may delete.
- Agents start other agents only when their brief says so.
- Secrets and personal data stay out of files, logs, commits and briefs.
- Agents do not quote prices, accept terms, promise dates, or send messages to other people.
- The hard stops, and the stops that someone else holds, are in every agent's brief.
- A new dependency has its licence checked first.

## Extras

An extra is **off** while nothing points to its need, **not yet** while it may be needed but its start has not come, and **on** from its start. Write an extra that is on as a line or two under the part it belongs to.

| Extra | Needed when | On from | Settle |
|---|---|---|---|
| **Milestones** | More than about a week of building | The spec is agreed | What ends a milestone; the loop: plan, build, check, commit, review, fix, release build |
| **Tracks** | Two or more sessions at once | The second session opens | Each track, and the paths only it may change |
| **Requests** | Someone other than the owner asks for things | The first request | Where requests are kept, how each is sorted (in scope, a change, excluded), who replies |
| **Working alone** | Agents work while the owner is away | The owner says when | What agents may do alone, and what makes them stop |
| **Design** | The look matters and someone must approve it | Someone gives, or is asked for, a direction | The stages, who approves, where the approval is written down |
| **Infrastructure** | The job needs hosting | The hosting or its access is known | What the host can run, who holds each account, how to deploy and undo |
| **Release** | The product goes to a store or to users | Access arrives, or a date is set | Accounts, listing, test period, how to roll back |
| **Handover** | Someone else takes over, or there is a fix period | The release date is set | Who receives what, and how a later report is sorted |
| **Map** | The owner wants a picture | The owner asks | One HTML page drawn from the model, with its version |
