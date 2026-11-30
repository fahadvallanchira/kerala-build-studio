---
description: Priced BOQ, budget check and value-engineering options for the G4 cost review
argument-hint: <project-name>
---
Project `$1`, Stages 6-7.

1. Delegate to **interior-designer** (`python3 scripts/kbs.py interiors $1` + interior design brief).
2. Run `python3 scripts/kbs.py estimate $1`; delegate to **cost-estimator** for rate confirmation, quantity sanity
   checks and `08_estimate/value_engineering.md`.
3. Present: section totals, cost per sq ft, construction and interior budget positions, how many rate lines are still
   placeholders, top three savings options. Stop at **G4**.
