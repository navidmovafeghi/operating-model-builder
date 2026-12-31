// Reads one line of the Brightspoke price file.
// Since the file of December 2026 the price is for one pack, without VAT, as at Northway.
function readLine(line) {
  const [partNo, description, packPrice] = line.split(";");
  const pack = /\(x(\d+)\)/.exec(description);
  return {
    partNo,
    description,
    packSize: pack ? Number(pack[1]) : 1,
    packPricePence: Math.round(Number(packPrice) * 100),
  };
}

module.exports = { readLine };
