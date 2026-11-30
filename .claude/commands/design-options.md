---
description: Produce 2-3 concept plan options inside the approved envelope, each checked and walkable
argument-hint: <project-name> [number of options]
---
Project `$1`, Stage 2. Requires G1. Options: ${2:-3}.

1. Delegate to **architect-planner** for the options as `03_design/options/option_<A..>.json`.
2. For each option: copy to `03_design/plan.json`, run `python3 scripts/kbs.py draw $1`, `check $1`, `vr $1`,
   `shots $1`; move the outputs into `03_design/options/<letter>/`.
3. Look at the plan PNGs yourself before presenting. Reject an option with a room that has no door.
4. Present a comparison table: built-up sq ft, coverage, FAIL/REVIEW, bedrooms on ground floor, ventilation result,
   rough cost direction, one-line character. Stop at **G2**. After the choice, leave the chosen option in `plan.json`.
