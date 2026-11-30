---
description: Landscape layout - driveway, lawn, beds, trees, screen, lighting - checked against rules and budget
argument-hint: <project-name>
---
Project `$1`, Stage 4 (Landscape). Requires G2 and the engineering stage (septic tank, well and rainwater positions).

1. Run `python3 scripts/kbs.py landscape $1`.
2. Delegate to **landscape-designer** (skill `landscape-design`) for the review and `07b_landscape/landscape_brief.md`.
3. Run `python3 scripts/kbs.py all $1` and `python3 scripts/kbs.py shots $1`; open `landscape_plan.png` and check it:
   driveway reaches the porch, nothing planted on the pits or in front of doors, side access left clear.
4. Present: the plan image, green cover %, permeable open space %, plant schedule, landscape cost line, and the
   designer's open questions. Ask: "Changes, or move to rules review?" - and wait.
