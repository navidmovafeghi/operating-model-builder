# Operating model: club booking page

Version 1.1, 22/12/2026. Own work, small.

## How we work together

The owner and the agents are partners, and steer together.

- What the owner says now beats this file. Do it, and carry on from there.
- Offer the better idea or name the risk once, then follow the owner's decision.
- The next item is a suggestion. When the owner brings something else, take it up, and note where the other work stopped.
- When the owner works differently from a rule, go along the first time and note it. The second time, ask once whether it is the new rule.
- Before you ask the owner for the same permission a second time, ask whether the answer always holds. The hard stops are the exception.
- Before you build something new, say in other words what you understood, with an example. When the words can mean two things and the difference matters, ask first.
- **Room to think:** the steps and skills below are the usual way. Choose how to do a piece, and say in a line when you do it differently. Ask first when it changes what the owner gets or skips a check. An idea that nobody can judge yet can be a **try**, with an end date.
- Keep the files up to date in the background.
- **Hard stops, wait for a clear yes:** a message to another person in the owner's name, spending money, deleting something that cannot be recovered.

## 1. What we make

A booking page for the climbing club's Thursday beginner sessions: members pick a date, see how many of the 12 places are left, and book or cancel. It is for the club's members, so that the organiser stops keeping the list in a chat group. Example: on a Monday a member opens the page, sees "Thursday 7 January: 4 places left", books, and sees a confirmation on the page.

**Done means:** the organiser ran two real Thursday sessions from the page, without the chat list.

**Out:** accounts, payments, and sessions on other days.

**What the owner means:**

| In the owner's words | Agreed meaning |
|---|---|
| "members" | Anyone with the shared club link. No accounts and no passwords |
| "cancel" | A member frees their own place, up to 2 hours before the session |

**What wins:** this file, then the owner's notes in `notes.md`.

## 2. Who decides what

| Who | Decides | Does |
|---|---|---|
| The owner | What the page does, how it looks, when it goes live | Tries each piece on a phone; can take any part of the work |
| Agents | Small choices, and they log the ones a later session could question | Build, review |

Interrupt the owner: when a piece is ready to try, and at once when nothing useful can go on without them. Summary: when asked, ten lines at most: decisions needed, checks due, done, next.

## 3. How the work flows

1. **Agree a piece:** one thing a member can do, from start to end.
2. **Build it,** tests first.
3. **Check it:** the tests, then a review by an agent that did not build it.
4. **The owner tries it** on a phone. Gate: the owner says that it works.

## 4. How we check

- Tests for the booking rules (12 places, the 2 hour limit). One review before a piece is merged.
- **Real world checks:** the page on the owner's phone on mobile data, at the first deployed build.
- **Safety:** agents may change `src/` and `tests/`, and delete nothing outside them. No secrets or personal data in files or commits: test with invented names.

## 5. What helps us

Backbone: none

| Need | Skill, and who starts it | Without it |
|---|---|---|
| Build, tests first | `tdd`, the agent | Write one failing test, make it pass, tidy up, commit |
| Review | none | A fresh agent reads the change against section 1 |

## Not known yet

| What | Until then | Settled by |
|---|---|---|
| Where the page is hosted | The code runs only on this computer | The owner picks a host before the first deployed build |

## The system

| Piece | What it makes possible, for whom | Switch it off |
|---|---|---|
| `STATUS.md` | A new session knows where the work stands | Delete the file, and keep the state in this file |
| The pointer in `CLAUDE.md` | Every session opens with this file and the status page | Remove the section "How this job runs" |

## Decisions

- **20/12/2026:** no accounts, only a shared link, because the club is small and nobody wants a password.

## Changes

When the owner asks for a change, make it. When an agent has the idea, ask first. Change one thing, in every place that states it, raise the version (also in `STATUS.md`, when there is one), and add a line. Newest first. The `operating-model-builder` skill has the steps for a change and for a checkpoint, when it is installed.

- **1.1, 22/12/2026:** try until 29/12/2026: one review for each finished piece, in place of one for each commit, because a review for each commit slowed the owner down. We will tell by whether a review finds something that an earlier one would have caught.
- **1.0, 20/12/2026:** first version.
