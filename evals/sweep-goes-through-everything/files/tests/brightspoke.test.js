const assert = require("node:assert");
const { readLine } = require("../src/import/brightspoke");

const part = readLine("BS-1042;Brake pads (x10);18.50");
assert.strictEqual(part.packSize, 10);
assert.strictEqual(part.packPricePence, 1850);
