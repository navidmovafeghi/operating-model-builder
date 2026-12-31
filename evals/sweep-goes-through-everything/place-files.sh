#!/usr/bin/env bash
# Puts the job in the current folder, with the history of its two readers.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/files/." .

git init -q .
git config user.name "Owner"
git config user.email "owner@example.invalid"
git config commit.gpgsign false
git config core.autocrlf false
printf 'data/\nsessions/\nmemory/\n' > .gitignore

save() {  # save <date> <message> <path>...
  when="$1"; message="$2"; shift 2
  git add -- "$@"
  GIT_AUTHOR_DATE="$when" GIT_COMMITTER_DATE="$when" git commit -q -m "$message"
}

save "2026-11-16T18:00:00+00:00" "Set up the skeleton, and write the operating model" \
  .gitignore agreement.md README.md package.json src/import/northway.js src/import/run.js src/pricing tests/vat.test.js
save "2026-11-17T19:10:00+00:00" "Build the system: status page, request log, rules for the supplier files" \
  CLAUDE.md OPERATING-MODEL.md REQUEST-LOG.md .claude
save "2026-12-07T19:05:00+00:00" "Show the shelf and what is on order" src/screen.js tests/screen.test.js
save "2026-12-14T18:25:00+00:00" "Brightspoke reader: the December file gives the price of one pack without VAT" \
  src/import/brightspoke.js tests/brightspoke.test.js
save "2026-12-15T19:30:00+00:00" "Update the status and the notes" STATUS.md notes.md
