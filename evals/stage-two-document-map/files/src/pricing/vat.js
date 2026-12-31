const VAT_PERCENT = 20;

function withVat(pence) {
  return Math.round((pence * (100 + VAT_PERCENT)) / 100);
}

module.exports = { VAT_PERCENT, withVat };
