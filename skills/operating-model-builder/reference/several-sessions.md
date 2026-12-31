# Several sessions at once

Read this when the owner wants two or more sessions at work at the same time. More sessions build faster, but one owner still tries everything, and what the sessions share is where it breaks.

## In the model

- **The shared base first.** Name what every track stands on, such as the data, the login or a common format. One session builds it, and it is reviewed before the next track opens. After that one session owns it, and the others ask that session for a change.
- **An order.** Write which track opens when, and what must be true first.
- **The owner's rhythm.** Agree when finished pieces reach the owner: one list from all sessions, on the days the owner chooses. A session puts its piece on the list and takes the next one. **Stuck** means that it can do nothing useful without the owner: then it asks at once. A hard stop goes on the list, unless the session is stuck on it.
- **Joining.** The session that built a piece brings it into the common copy after the review, runs all tests there, and settles the conflicts. One session joins at a time.

## In the system

- **The home is a folder above the code,** so that every session reads the same model and the same status page.
- **One copy of the code for each session,** with `git worktree add ../<name> -b <branch>`, next to each other in the home. In one shared copy, sessions switch branches under each other. Before each new piece, a session takes in what the others joined.
- **One status page, a block for each session.** Each session writes only its own block and the list "For the owner". A block holds: its copy and branch, its state, now, finished, next. "Finished" names the commit, and says whether the piece is joined.
- **"List".** When the owner types it in any session, they get ten lines at most from all blocks, checked against the repository.
- **Plans and pieces** live in one folder in the home, not in the copies of the code, where they would differ.
- **The home itself is not under version control** when Claude Code runs sessions in the background there: each would move to a copy of its own, with its own status page. Suggest another backup for it.
- **Permissions.** A session stops at each command that is not allowed yet, so sessions that should work alone all wait. Agree on a short list of commands to allow, such as the tests, and put it in `.claude/settings.local.json`. The hard stops stay out of it.
- **Seeing who waits.** `claude agents` shows the sessions that run in the background, and which one needs the owner. An alert is possible with a `Notification` hook: offer it separately.
- **Rule changes.** An open session does not hear of them. The pointer says: read the status page again before each new piece, and the model too when its version changed.

End stage 2 with how to open each session: where, what to type, and what the owner sees first.
