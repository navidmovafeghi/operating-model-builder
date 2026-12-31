// Reads one line of the Northway price file.
function readLine(line) {
  const [partNo, description, packSize, packPrice, inStock] = line.split(",");
  return {
    partNo,
    description,
    packSize: Number(packSize),
    packPricePence: Math.round(Number(packPrice) * 100),
    inStock: inStock.trim() === "yes",
  };
}

module.exports = { readLine };
