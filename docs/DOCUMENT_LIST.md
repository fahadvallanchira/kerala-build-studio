# Every document in a project

Created by `kbs.py new`. "script" files are generated; "agent" files start as templates and are filled by the role.
`kbs.py status` reports which are complete.

| Folder | Document | Source | Role |
|---|---|---|---|
| 00_admin | Project charter | agent | coordinator |
| 00_admin | Decision log (gate approvals appended automatically) | agent + script | coordinator |
| 00_admin | Risk register | agent | coordinator |
| 00_admin | Document register, gates.json | script | - |
| 01_brief | Client brief, brief.json, reference images | agent | brief-analyst |
| 02_site | Site analysis report | agent | site-analyst |
| 02_site | NOC & clearance checklist | agent | site-analyst |
| 03_design | Rules-before-design envelope (md, json, svg) | script | kmbr-policy-reviewer |
| 03_design | plan.json, concept options | agent | architect-planner |
| 03_design | Design basis report | agent | architect-planner |
| 03_design | Area statement, room and door/window schedules | script | architect-planner |
| 03_design/drawings | Site plan, floor plans (svg), CAD drawing (dxf) | script | architect-planner |
| 04_compliance | KMBR compliance report (md, json), reviewer's note | script + agent | kmbr-policy-reviewer |
| 05_structure | Structural design basis, engineer's review | script + agent | structural-engineer |
| 06_mep/electrical | Layout per floor, load / point / DB schedules, review | script + agent | electrical-engineer |
| 06_mep/plumbing | Layout per floor, demand, tanks, septic, pipe sizes, review | script + agent | plumbing-engineer |
| 06_mep/hvac | Layout per floor, cooling loads, ventilation check, review | script + agent | hvac-fire-engineer |
| 06_mep | Fire & life-safety note | agent | hvac-fire-engineer |
| 07b_landscape | Landscape plan, design basis and plant schedule, designer's brief | script + agent | landscape-designer |
| 07_interiors | Interior design brief & material schedule, furniture layout | agent + script | interior-designer |
| 08_estimate | BOQ workbook, estimate summary, value engineering | script + agent | cost-estimator |
| 09_visuals | Render shot list, drawing PNGs, model screenshots | agent + script | visualisation-artist |
| 10_vr | Walkthrough (html, glb, json), VR test checklist | script + agent | vr-developer |
| 11_permit | K-SMART permit submission checklist, outline specification | agent | permit-documentation-officer |
| 12_delivery | QA report, client presentation | agent | presentation-qa |
| 12_delivery | Construction schedule (outline), handover checklist | agent | coordinator |
