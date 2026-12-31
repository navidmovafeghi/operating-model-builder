const assert = require("node:assert");
const { withVat } = require("../src/pricing/vat");

assert.strictEqual(withVat(1000), 1200);
assert.strictEqual(withVat(1001), 1201);
