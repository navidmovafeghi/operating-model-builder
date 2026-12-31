const assert = require("node:assert");
const { page } = require("../src/screen");

const html = page([{ description: "Brake pads", onShelf: 4, onOrder: 20 }]);
assert.ok(html.includes("<td>Brake pads</td><td>4</td><td>20</td>"));
