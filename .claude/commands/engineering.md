---
description: Run structure, electrical, plumbing and HVAC/fire in parallel on the chosen plan
argument-hint: <project-name>
---
Project `$1`, Stage 3. Requires G2.

1. Run `python3 scripts/kbs.py structure $1` and `python3 scripts/kbs.py mep $1`.
2. Delegate **in parallel** to structural-engineer, electrical-engineer, plumbing-engineer and hvac-fire-engineer for
   their reviews (`engineers_review.md` in each folder, `06_mep/fire_life_safety.md`).
3. Collect requested plan changes into one list. If any are accepted by the human, send them to architect-planner,
   then run `python3 scripts/kbs.py all $1`.
4. Report clashes (stack inside a bedroom wall, column in a room, outdoor unit in a setback) and the services numbers.
