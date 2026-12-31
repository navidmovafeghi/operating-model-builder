# Kettle Lane stock tool

Reads the weekly price files of the two suppliers and proposes the Monday order for the workshop.

## Run

```
npm test                               # all tests
npm run import -- data/northway.csv    # read one file and print what was understood
```

Node 22 or later. There is nothing to install yet.

## Layout

```
src/import/     one reader for each supplier
src/pricing/    VAT and pack prices
tests/
```
