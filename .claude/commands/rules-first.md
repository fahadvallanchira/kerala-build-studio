---
description: Rules before design - site facts, buildable envelope, permit route and NOC list
argument-hint: <project-name>
---
Project `$1`, Stage 1. Requires G0.

1. Delegate to **site-analyst**: site analysis, NOC checklist, and the `site` + `project` blocks of
   `projects/$1/03_design/plan.json` (no rooms yet).
2. Delegate to **kmbr-policy-reviewer**: `python3 scripts/kbs.py envelope $1`, then a plain-language note on what the
   plot allows.
3. Show the human: yards per side, buildable area, largest ground floor, FSI area, height cap, permit route, NOCs
   triggered or unknown, and which rule values need confirming. Stop at **G1**.
