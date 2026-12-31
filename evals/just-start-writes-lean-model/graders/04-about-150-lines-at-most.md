---
type: regex
pattern: '^(?:[^\n]*\n){160}\s*\S'
match: not_contains
target: { source: file, path: OPERATING-MODEL.md }
---
