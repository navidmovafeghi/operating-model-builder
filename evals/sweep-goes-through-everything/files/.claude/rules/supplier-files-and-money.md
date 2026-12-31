---
paths:
  - "src/import/**"
  - "src/pricing/**"
  - "tests/**"
---

# Supplier files and money

From the calls with Mira and her accountant. The dated record is in `notes.md`.

## The files

- **Northway:** CSV with commas. Part number, description, pack size, price for one pack without VAT, in stock at Northway (yes or no).
- **Brightspoke:** CSV with semicolons. Price for one part with VAT. The pack size is in the description, like "(x10)". Part numbers start with BS-.
- A part that Northway marks "no" is never proposed from Northway.
- The same part has a different number at each supplier: Mira's matching list in `data/` joins them.

## Money

- Pence, in whole numbers. VAT is 20%.
- Round each line to the nearest penny, half up, then add the lines. Never round the total.
- Mira orders whole packs only.
