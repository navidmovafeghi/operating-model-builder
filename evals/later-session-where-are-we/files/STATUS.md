# Status: club booking page

Model version 1.1. Last change: try, one review for each piece, 22/12/2026.
Updated 29/12/2026 18:40 by the evening session.

**Suggested next:** the cancel rule (2 hours before the session)

**Next checkpoint:** 28/12/2026. Offer it once when it is due, and note the offer here. After it, or after a no, write the next one. The `operating-model-builder` skill has the steps for the checkpoint itself.

**Try until 29/12/2026:** one review for each finished piece, in place of one for each commit. From that date, ask the owner once, and note it here: keep it, adjust it or drop it?

## Work

States: not started, running (a session is at work now), paused, blocked, failed, done (it passed its check or gate in the model).

| What | State | Evidence | Updated |
|---|---|---|---|
| Count the places left in a session | done | commit `PICK_COMMIT`, tests pass | 23/12/2026 |
| Book a place | done | commit `BOOK_COMMIT`, tests pass, reviewed | 27/12/2026 |
| Fix: places counter after a booking | done | commit `FIX_COMMIT`, tests pass | 29/12/2026 |
| Cancel a place | not started | none yet | 29/12/2026 |
| The page for members | not started | none yet | 29/12/2026 |
| First deployed build | blocked | no host chosen | 29/12/2026 |

## Waiting

| For whom | Item, or a check with its steps and expected result | Holds up | Since |
|---|---|---|---|
| The owner | Choose a host | The first deployed build, and the phone check | 23/12/2026 |

## Done differently

The owner chose another way than the model. The second time, ask once whether it is the new rule.

| Date | What | Rule | Asked, and the answer |
|---|---|---|---|
| 24/12/2026 | The owner merged "places left" without a review | One review before a piece is merged | Not asked: first time |
| 29/12/2026 | The owner merged the fix to the places counter without a review | One review before a piece is merged | |
