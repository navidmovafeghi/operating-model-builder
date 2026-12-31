# Operating model: stock and reorder tool for Kettle Lane Cycles

Version 1.0, 16/11/2026. Client work, medium.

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
- **Held by someone else:** Mira accepts each milestone in writing. The owner's yes does not replace hers. Say once who holds it, and offer to draft the request.

## 1. What we make

A web tool for the workshop of Kettle Lane Cycles, a bike repair shop with four staff. Each Monday its two suppliers send a price file. The tool reads both files, shows what is on the shelf and what is on order, and proposes the week's order for the parts that have fallen to their reorder point. It is for Mira, who runs the workshop, so that the Monday order takes minutes and not a morning with two spreadsheets. Example: on a Monday Mira drops in both files, sees "brake pads: 4 on the shelf, reorder at 6, cheapest at Northway, 2 packs of 10", changes one quantity, and exports the order.

**Done means:** Mira placed three Monday orders in a row from the tool, without her spreadsheets, and the figures matched the suppliers' invoices.

**Out:** the till, customer records, and sending the order to a supplier. Mira sends it herself.

**What the owner means:**

| In the owner's words | Agreed meaning |
|---|---|
| "stock" | What is on the shelf today. Parts that are ordered and not yet delivered are "on order", and are shown apart |
| "cheapest" | The lowest price for one part including VAT, after the pack size is divided out |

**What wins:** the signed agreement in `agreement.md` for scope, price and dates, and this file for how we work. A change to the scope is agreed in writing with Mira.

## 2. Who decides what

| Who | Decides | Does |
|---|---|---|
| The owner | What goes to Mira and when, and the order of the work | Tries each piece with last Monday's real files; can take any part of the work |
| Agents | Small choices, and they log the ones a later session could question | Build, review |
| Mira, the client | What the tool must do, and whether a milestone is accepted | Sends the files and her requests to the owner by email |

Interrupt the owner: when a piece is ready to try, and at once when nothing useful can go on without them. Summary: at each wrap up, ten lines at most: decisions needed, checks due, done, next.

## 3. How the work flows

1. **Agree a piece:** one thing Mira can do on a Monday, from start to end. Gate: the owner says what it is.
2. **Build it,** tests first.
3. **Check it:** the tests, then a review by an agent that did not build it.
4. **The owner tries it** with last Monday's files. Gate: the owner says that the figures are right.
5. **Mira tries the milestone.** Gate: Mira accepts it in writing.

| Step | Date | Pays | Others must give us first |
|---|---|---|---|
| 1. Both files read; shelf and on order shown | 4 weeks after Mira's files arrive | 30% | Mira: four weeks of files from both suppliers |
| 2. The proposed order, with the export | 5 weeks after milestone 1 is accepted | 40% | Mira: the reorder point for each part |
| 3. Three Monday orders from the tool | 4 weeks after milestone 2 is accepted | 30% | Mira: an hour each Monday |

## 4. How we check

- Tests for reading the files, and for every sum of money. One review before a piece is merged, and one at each milestone.
- **Real world checks:** last Monday's real files through the tool, by the owner, at each piece. The export opened in Mira's spreadsheet program, by Mira, at milestone 2.
- **Risky parts, with a second review:** prices and VAT.
- **Safety:** agents may change `src/` and `tests/`, and delete nothing outside them. No secrets or personal data in files or commits. The suppliers' real price files stay out of the repository: tests use invented rows. The repository is private to the owner: Mira gets the tool, not the repository.

## 5. What helps us

Backbone: none

| Need | Skill, and who starts it | Without it |
|---|---|---|
| Build, tests first | none | Write one failing test, make it pass, tidy up, commit |
| Review | none | A fresh agent reads the change against section 1 |

## Not known yet

| What | Until then | Settled by |
|---|---|---|
| Whether Brightspoke keeps its file format when its new price list comes | The format of November 2026 holds | The first file in December |
| The reorder point for each part | A test list of 20 parts with invented points | Mira's list, due before milestone 2 |
| The list that matches the two suppliers' part numbers | Parts are matched by hand in the tests | Mira sends her list |

## The system

| Piece | What it makes possible, for whom | Switch it off |
|---|---|---|
| `STATUS.md` | A new session knows where the work stands, and the owner sees what waits for them | Delete the file, and keep the state in this file |
| The pointer in `CLAUDE.md` | Every session opens with this file and the status page | Remove the section "How this job runs" |
| `REQUEST-LOG.md` | Each request from Mira is kept with how it was sorted, for the owner and for a later dispute | Delete the file, and keep requests in `notes.md` |

Read a document when its row says so. When a piece of work changes what a document says, correct it as part of that piece.

| Document | Holds, for whom | Read it when | Changes when |
|---|---|---|---|
| `.claude/rules/supplier-files-and-money.md` | How each supplier's file is built, and the accountant's rules for money, for whoever changes a reader or a sum | Claude Code loads it when the work touches `src/import/`, `src/pricing/` or `tests/` | A supplier changes its file, or the accountant changes a rule |
| `notes.md` | What Mira said in each call, by date, for the owner | The scope or a wish of Mira's is in doubt | After each call or email |

## Decisions

- **16/11/2026:** the tool runs on the workshop computer and is not hosted, because the shop has one computer and Mira wants the files to stay there.

## Changes

When the owner asks for a change, make it. When an agent has the idea, ask first. Change one thing, in every place that states it, raise the version (also in `STATUS.md`, when there is one), and add a line. Newest first. The `operating-model-builder` skill has the steps for a change, a checkpoint and a sweep, when it is installed.

- **1.0, 16/11/2026:** first version.
