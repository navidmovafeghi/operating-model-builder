// Builds the page that shows what is on the shelf and what is on order.
function page(parts) {
  const rows = parts
    .map((part) => `<tr><td>${part.description}</td><td>${part.onShelf}</td><td>${part.onOrder}</td></tr>`)
    .join("");
  return `<table><tr><th>Part</th><th>On the shelf</th><th>On order</th></tr>${rows}</table>`;
}

module.exports = { page };
