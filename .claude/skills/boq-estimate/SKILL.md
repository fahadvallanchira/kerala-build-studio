---
name: boq-estimate
description: Quantity take-off and priced BOQ workbook for a Kerala building from plan.json - civil, electrical, plumbing, HVAC, external works, interiors - with contingency, GST, cess, fees, cost per sq ft and budget check. Use when a cost estimate, BOQ, or budget comparison is needed.
---
# BOQ and estimate

`python3 scripts/kbs.py estimate <name>` -> `08_estimate/boq.xlsx` (BOQ, Summary, Quantities basis),
`estimate_summary.md`, `estimate.json`. It runs the structure, services and interiors steps first if needed.

## Rates
`rates/kerala_rates.csv`: `code, section, description, unit, rate, basis`. Shipped rates are **unverified
placeholders** in the range of current Kerala market contracts - useful for comparing options, not for quoting.
For a live project replace them and record the source in `basis` (e.g. `quote: ABC Builders 2026-11`,
`PRICE/DSR + cost index, Ernakulam`). Government work in Kerala is estimated through the PRICE software on DSR with a
district cost index; private houses are usually on market rates.

## Quantities (see `scripts/kbs/estimate.py`)
Masonry, plaster, paint, flooring, dado, doors and windows are measured from walls, rooms and openings.
RCC, steel, formwork, foundations use the preliminary structure sizes and stated factors (Quantities basis sheet).
Electrical points, plumbing fixtures, tanks, AC tonnage come from `mep.json`. Interiors from `furniture_layout.json`.
Parameters in `plan.json` -> `"estimate": {"contingency_pct": 5, "gst_pct": 18, "include_ac": true, "include_interiors": true, "include_external": true}`.

## Checks the estimator makes
- RCC about 0.25-0.35 cu m and steel about 30-45 kg per sq m of built-up for a framed house; investigate outliers.
- Cost per sq ft against recent local contracts for the same specification.
- Count of lines still on placeholder rates - always disclosed.
- Budget check lines in the summary: construction (civil + services + external) and interiors, each against the brief.

## Workbook rules
Amounts are formulas (`=ROUND(Qty*Rate,0)`), section totals are `SUMIF`, assumptions are yellow input cells on the
Summary sheet. Re-generate rather than hand-edit; hand edits are lost on the next run.

## Value engineering order of effect
1. Built-up area. 2. Structural simplicity (spans, cantilevers, sloped vs flat roof). 3. Finishes specification
(flooring, joinery, sanitary ware). 4. Windows and doors. 5. External works phasing. State the consequence of each.
