const assert = require("node:assert");
const { placesLeft } = require("../src/booking");

assert.strictEqual(placesLeft({ bookings: [] }), 12);
assert.strictEqual(placesLeft({ bookings: ["Ada", "Ben"] }), 10);

const { book } = require("../src/booking");
const s = { bookings: [] };
book(s, "Ada");
assert.strictEqual(placesLeft(s), 11);

const full = { bookings: Array.from({ length: 12 }, (_, i) => "m" + i) };
assert.throws(() => book(full, "late"));
