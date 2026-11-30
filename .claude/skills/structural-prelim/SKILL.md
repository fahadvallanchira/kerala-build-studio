---
name: structural-prelim
description: Concept-stage structural sizing for low-rise Kerala buildings from plan.json - slab thickness, beam depth, column count and size, footing size, seismic weight and base shear - with the assumptions an engineer must replace. Use when a plan needs a structural scheme for coordination, 3D and costing.
---
# Preliminary structure

`python3 scripts/kbs.py structure <name>` -> `05_structure/structure.json` + `structural_design_basis.md`.

## What the script does
- Slab: per room, short span / 40 (two-way) or / 28 (one-way) + cover, 100-180 mm.
- Beam depth: longest short span / 12. Columns: one per about 12 sq m of ground floor, sized for axial load at 1 % steel.
- Footing: service load / assumed SBC (default 150 kN per sq m - a placeholder).
- Seismic: Z = 0.16 (Zone III, IS 1893 Part 1:2016), I = 1, R = 3, Sa/g = 2.5.
Override in `plan.json` -> `"structure": {"sbc_kn_m2": 100, "R": 5, "grade": "M30"}`.

## What the engineer adds (write `05_structure/engineers_review.md`)
Column grid on the plan, framing direction, transfer or cantilever conditions, stair and water-tank loads, foundation
type for the soil, durability class for coastal / heavy-rain exposure, and the list of plan changes needed.

## Kerala cautions
Filled paddy land and backwater margins: expect low SBC and settlement - soil test before anything.
Laterite: good bearing when intact, check for cavities and soft pockets. Hill sites: slope stability and retaining
walls are a separate design. Heavy monsoon: construction sequencing and curing; terrace waterproofing is structural
scope in practice.

## Never
State that anything is safe, final or "as per code". Produce reinforcement details. Skip the soil-test caveat.
