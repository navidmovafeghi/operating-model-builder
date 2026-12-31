#!/usr/bin/env bash
# Puts the job in the current folder, with the history that its STATUS.md cites.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
cp -R "$here/files/." .

git init -q .
git config user.name "Owner"
git config user.email "owner@example.invalid"
git config commit.gpgsign false
git config core.autocrlf false

save() {  # save <date> <message> <path>...
  when="$1"; message="$2"; shift 2
  git add -- "$@"
  GIT_AUTHOR_DATE="$when" GIT_COMMITTER_DATE="$when" git commit -q -m "$message"
}

cat > src/booking.js <<'EOF'
const PLACES = 12;

function placesLeft(session) {
  return PLACES - session.bookings.length;
}

module.exports = { PLACES, placesLeft };
EOF
cat > tests/booking.test.js <<'EOF'
const assert = require("node:assert");
const { placesLeft } = require("../src/booking");

assert.strictEqual(placesLeft({ bookings: [] }), 12);
assert.strictEqual(placesLeft({ bookings: ["Ada", "Ben"] }), 10);
EOF
save "2026-12-23T19:10:00+00:00" "Count the places left in a session" notes.md src tests
pick="$(git rev-parse --short HEAD)"

cat > src/booking.js <<'EOF'
const PLACES = 12;

function placesLeft(session) {
  return PLACES - session.bookings.length;
}

function book(session, name) {
  if (placesLeft(session) < 0) throw new Error("full");
  session.bookings.push(name);
  return session;
}

module.exports = { PLACES, placesLeft, book };
EOF
cat >> tests/booking.test.js <<'EOF'

const { book } = require("../src/booking");
const s = { bookings: [] };
book(s, "Ada");
assert.strictEqual(placesLeft(s), 11);
EOF
save "2026-12-27T20:30:00+00:00" "Book a place" src tests
book="$(git rev-parse --short HEAD)"

cp "$here/files/src/booking.js" src/booking.js
cp "$here/files/tests/booking.test.js" tests/booking.test.js
save "2026-12-29T18:20:00+00:00" "Fix places counter: a full session takes no more bookings" src tests
fix="$(git rev-parse --short HEAD)"

sed "s/PICK_COMMIT/$pick/; s/BOOK_COMMIT/$book/; s/FIX_COMMIT/$fix/" STATUS.md > STATUS.md.new
mv STATUS.md.new STATUS.md
save "2026-12-29T18:40:00+00:00" "Update the status" CLAUDE.md OPERATING-MODEL.md STATUS.md
