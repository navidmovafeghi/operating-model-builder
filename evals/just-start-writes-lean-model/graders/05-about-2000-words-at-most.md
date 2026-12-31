---
type: regex
pattern: '^\s*(?:\S+\s+){2200}\S'
match: not_contains
target: { source: file, path: OPERATING-MODEL.md }
---
