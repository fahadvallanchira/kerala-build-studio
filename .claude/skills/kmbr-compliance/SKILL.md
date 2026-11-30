---
name: kmbr-compliance
description: Kerala Municipality Building Rules 2019 (as amended to 2025) pre-check - buildable envelope before design, and coverage, FSI, yards, road setback, height, access, parking, sanitation sizes, rainwater, solar, wells/septic distances and NOC triggers on a plan. Use for any question about what a Kerala plot allows or whether a plan meets KMBR/KPBR.
---
# KMBR compliance pre-check

## Commands
- `python3 scripts/kbs.py envelope <name>` - before design. Needs only `site` and `project` in `plan.json`.
- `python3 scripts/kbs.py check <name>` - on a plan. Writes `04_compliance/kmbr_report.md` / `.json`.

## Reading the report
- **FAIL** - the plan breaks a value in the rule file. Fix the plan or the architect waives with a rule-based reason.
- **REVIEW** - a human must establish or decide something (site fact unknown, NOC triggered, FSI needs fee).
- **PASS** - meets the value in the rule file. A `+` means that value has not been confirmed against the gazette.
- **INFO** - not triggered at this size, or context (permit route, occupant load).

## What is checked (rule file: `rules/kmbr_2019.yaml`)
Coverage and FSI (R.27 T.6) · yards min and average per side (R.26 T.4) with small-plot row and the height increment
above 10 m · street setback by road class (R.23 T.3) · height against street width (R.24) · access width (R.28) ·
parking (R.29) · bath/WC sizes (R.34) · stair count (R.35) · parapet (R.39A) · occupant load (R.37) · rainwater
storage (R.76) · solar (R.77) · bio-waste (R.79) · well / septic / soak-pit distances (R.75, R.79) · permeable open
space (R.26) · NOC triggers and site restrictions (R.5 Table A, R.22) · permit route: low-risk vs regular (R.2, R.4).

## What is NOT checked - say so, and point the architect to the chapter
Row buildings, high-rise provisions, podiums, mezzanines, basements, detailed exit widths and travel distance,
accessibility details, lifts, sanitation fixture counts for non-residential, layout/subdivision approvals, telecom
towers, heritage zones, town-planning-scheme zoning and road-widening lines, CRZ category rules, KPBR differences.

## Rule-file discipline
Every block carries `conf: high | medium | low`. Sources and the extraction date are in `rules/SOURCES.md`.
Known soft spots to raise with the architect every time:
- Rainwater litres-per-sq-m rates are carried from the earlier rules (low).
- Well / septic distances (low).
- Table 9 parking for units up to 75 sq m: two readings differ (1 per 2 vs 1 per 3 units).
- Rear and side yard values for A1 changed across amendments; confirm Table 4 as currently in force.
- Panchayats: KPBR 2019 has its own tables and Category I / II panchayat distinctions.
To correct a value: edit the YAML, set `conf: high`, add the gazette reference and date to `rules/SOURCES.md`, re-run.

## Typical fixes, cheapest first
1. Yard short by a little: step that part of the wall in; the average can still be met with a stepped face.
2. Side or rear yard short by up to 0.5 m: a wall with no openings may use the Rule 26 reduction.
3. Coverage over: move area upstairs, or turn a room into an open terrace.
4. Over the low-risk area limit by a few sq m: trim to stay self-certified, or accept the regular permit route.
5. Well / pit distances: move the pit, not the well; consider a bio-digester on tight plots.

## Language
Say "the pre-check shows..." and "the architect decides at G3". Never "approved", "compliant" or "legal".
