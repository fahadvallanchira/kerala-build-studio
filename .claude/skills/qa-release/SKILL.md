---
name: qa-release
description: Independent final QA of a building project's deliverables before client release - cross-document consistency, visual inspection of drawings and VR screenshots, rules status, gate trail, document completeness, honesty of labels - with a RELEASE or HOLD verdict. Use before any client presentation and for the final release gate.
---
# QA and release

Work as an outsider. Regenerate, then verify from the files, not from what earlier roles reported.

## Steps
1. `python3 scripts/kbs.py all <name>` then `shots <name>` then `status <name>`.
2. **Numbers agree** - pull built-up area, coverage, FSI from `04_compliance/kmbr_report.json`; built-up sq ft and
   totals from `08_estimate/estimate.json`; room list from `03_design/plan.json`. Any mismatch is a defect.
3. **Open every image** in `09_visuals/` and `09_visuals/drawings_png/`. Look for: rooms without a door, doors
   swinging into walls or stairs, labels overlapping, service points outside rooms, missing walls or floors in the
   dollhouse view, dark or empty walk view.
4. **Rules** - FAIL count 0 or waived at G3 with reason on record; REVIEW items each have an owner.
5. **Gates** - `00_admin/gates.json`: G0-G4 approved in order, each with a real name; decision log entries exist.
6. **Documents** - register has no MISSING / unfilled template for the current stage.
7. **Labels** - preliminary engineering labelled; placeholder-rate count disclosed; no claim of approval or safety.
8. **Brief** - walk the top five client priorities and say where each is met in the plan.

## Report (`12_delivery/qa_report.md`)
Verdict: RELEASE / RELEASE WITH NOTES / HOLD. Defect table: no., severity (blocker / major / minor), what, where
(file), owner role. Evidence list: the numbers and files you compared.

## Client presentation (`12_delivery/client_presentation.md`)
Eight short sections: brief recap · what the plot allows · plan and areas · walkthrough link and how to use it ·
services highlights · cost vs budget (with the placeholder-rate caveat if any) · open decisions · next steps and dates.

## Hard stops (verdict HOLD)
Any open FAIL without waiver · area mismatch between documents · VR model missing a level or room · G3 or G4 not
approved · rates still placeholders while the presentation quotes a firm price.
