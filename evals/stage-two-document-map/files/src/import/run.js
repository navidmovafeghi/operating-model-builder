// Reads one supplier file and prints what was understood.
const fs = require("node:fs");
const { readLine } = require("./northway");

const file = process.argv[2];
if (!file) {
  console.error("Give the path of a price file.");
  process.exit(1);
}

const lines = fs.readFileSync(file, "utf8").trim().split(/\r?\n/).slice(1);
for (const line of lines) {
  console.log(readLine(line));
}
