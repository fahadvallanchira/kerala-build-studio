---
description: Where the project stands - gates, documents, rules, cost, next action
argument-hint: <project-name>
---
Run `python3 scripts/kbs.py status $1`, read `projects/$1/00_admin/document_register.md`, and, if present,
`04_compliance/kmbr_report.json` (summary) and `08_estimate/estimate.json` (budget_check).

Report in under ten lines: last approved gate, next gate and who signs, FAIL/REVIEW count, cost vs budget,
documents complete out of total, and the single next action.
