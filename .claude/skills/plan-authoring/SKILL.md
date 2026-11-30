---
name: plan-authoring
description: Author or edit plan.json - the single source of truth for a building's plot, levels, rooms, openings, stairs and site features - and import plans from DXF, PDF or images. Use when creating concept options, revising a layout, or bringing in a CAD plan.
---
# plan.json authoring

Units metres. Origin at the plot's south-west corner, +x east, +y north. Room outlines are **wall centrelines**.
Full schema: `docs/PLAN_SCHEMA.md`. Worked example: `examples/sample-villa/plan.json` (written by `make_sample.py`).

## Skeleton
```json
{
  "schema": "kbs-plan/1",
  "project": {"name": "", "occupancy": "A1", "dwelling_units": 1, "occupants": 5,
              "location": {"lsg_type": "municipality", "lsg_name": "", "district": ""},
              "budget_inr": {"construction": 0, "interior": 0}},
  "site": {"plot": [[0,0],[12.2,0],[12.2,18.3],[0,18.3]],
           "edges": [{"i":0,"kind":"rear"},{"i":1,"kind":"side"},
                     {"i":2,"kind":"front","road":{"name":"","width":6.0,"class":"unnotified"}},{"i":3,"kind":"side"}],
           "flags": {"crz": false, "paddy_wetland": false, "airport_km": null, "railway_m": null,
                     "monument_m": null, "overhead_line_kv": null, "eco_sensitive": false, "slope_deg": 0},
           "features": [{"type":"well","at":[10.9,16.9]},{"type":"septic_tank","at":[3.2,16.8],"size":[2.0,0.9]}],
           "paved_area": 0, "rwh_tank_litres": 0, "solar_kw": 0},
  "levels": [{"id":"GF","name":"Ground Floor","elevation":0.45,"height":3.15}],
  "rooms": [{"id":"GF-LIV","name":"Living","type":"living","level":"GF","rect":[6.8,10.4,4.2,4.6]}],
  "openings": [{"type":"door","level":"GF","at":[6.8,13.9],"width":1.1}],
  "stairs": [{"level":"GF","rect":[1.2,7.2,3.2,3.2]}],
  "roof": {"type":"flat","parapet":1.2},
  "services": {"ac_rooms": ["GF-LIV"]}
}
```
- Edge `i` runs from `plot[i]` to `plot[i+1]`. `kind`: front / rear / side. Any edge on a road carries `road`.
  Road `class`: NH, SH, district, notified, unnotified, cul_de_sac, lane.
- Room `type` drives everything downstream: living, dining, kitchen, work_area, bedroom, master_bedroom, toilet, bath,
  office, pooja, hall, lobby, family, stair, store, dressing, utility, laundry, sitout, porch, balcony, verandah, terrace.
  porch/sitout/balcony/verandah are roofed and open-sided; terrace is open (not built-up, gets a parapet).
- `rect` is `[x, y, width, depth]`; use `polygon` for L-shapes.
- Openings: give the centre point `at` on the wall line; the script snaps it to the nearest wall. `type`: door,
  window, ventilator, opening (no leaf). Defaults: door 2.1 high; window 1.35 high at 0.9 sill.
- A stair room appears on every level it passes through; the `stairs` entry goes on the lower level only.

## Method that keeps the geometry clean
1. Work in local coordinates from the building's corner on a 0.2 m grid; add the yard offsets last
   (see `make_sample.py`).
2. Tile each floor completely: every square metre inside the outline belongs to exactly one room. Shared edges must
   coincide exactly or the wall is drawn twice as external.
3. Check adjacency before placing a door: the two rooms must share that edge.
4. Run `python3 scripts/kbs.py draw <name>` and open `03_design/drawings/*_plan.svg` (or `kbs.py shots` for PNGs) and
   look: every room has a way in, no door opens onto a stair flight, windows are on external walls.
5. Run `kbs.py check`. Fix FAILs in the plan, not in the report.

## Importing
- **DXF**: layer convention in `docs/CAD_LAYER_CONVENTION.md`; `python3 scripts/kbs.py import-dxf <name> file.dxf`.
  Then add `site.edges` and `project` data, which a drawing does not carry.
- **PDF / image of a plan**: read dimensions from the drawing text, never by scaling pixels. Build the plan on the
  written dimensions, list anything inferred, and have the list confirmed.

## Concept options
Save each as `03_design/options/option_<A|B|C>.json`. To evaluate one, copy it to `03_design/plan.json` and run
`kbs.py draw` + `check` + `vr`; keep the outputs under `03_design/options/<A>/` for the G2 comparison.
