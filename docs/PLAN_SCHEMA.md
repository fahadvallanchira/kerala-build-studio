# plan.json schema (kbs-plan/1)

Units metres. Origin at the plot's south-west corner; +x east, +y north. Room outlines are wall centrelines.

| Key | Type | Notes |
|---|---|---|
| `project.name` | string | |
| `project.occupancy` | A1, A2, B, C, D, D1, E, F, G1, G2, G3, H, I, J | KMBR occupancy group |
| `project.dwelling_units` | int | 1 for a single house |
| `project.occupants` | int | water demand, septic size |
| `project.location.lsg_type` | corporation / municipality / panchayat | panchayat -> KPBR warning |
| `project.budget_inr.construction`, `.interior` | number | budget checks |
| `site.plot` | [[x,y]...] | polygon, any orientation |
| `site.edges[]` | `{i, kind, road?}` | `i` = edge from `plot[i]` to `plot[i+1]`; kind front/rear/side; road `{name, width, class}` |
| `site.flags` | object | `crz, paddy_wetland, airport_km, railway_m, monument_m, overhead_line_kv, eco_sensitive, slope_deg`; `null` = unknown -> REVIEW |
| `site.features[]` | `{type, at, size?}` | well, septic_tank, soak_pit, leach_pit, rwh_tank, oht, gate |
| `site.paved_area`, `rwh_tank_litres`, `solar_kw`, `biowaste_system`, `access_width`, `parking.cars` | | compliance inputs |
| `levels[]` | `{id, name, elevation, height}` | elevation of finished floor above ground; height floor-to-floor |
| `rooms[]` | `{id, name, type, level, rect | polygon, enclosure?}` | `rect` = [x, y, w, d]; enclosure walled/semi/open defaults from type |
| `openings[]` | `{type, level, at, width, height?, sill?, tag?}` | door / window / ventilator / opening; snapped to nearest wall |
| `stairs[]` | `{level, rect}` | dog-leg stair inside the rect, on the lower level |
| `roof` | `{type, parapet}` | parapet height in metres |
| `services.ac_rooms` | [room id] | rooms that get AC; omit for defaults |
| `landscape` | object | overrides: `driveway_width, apron_width, bed_width, screen` |
| `structure` | object | overrides: `sbc_kn_m2, R, zone_factor, grade` |
| `estimate` | object | overrides: `contingency_pct, gst_pct, cess_pct, professional_fee_pct, include_ac, include_interiors, include_external` |

## Derived automatically
Walls (shared room edge = 115 internal, single edge = 230 external, terrace edge = parapet), opening positions,
areas (built-up, FSI floor area with parking excluded and sit-out/balcony at 50 %, coverage), height, storeys.

## Area conventions - confirm with the architect
Built-up = roofed rooms on wall centrelines. The gazette measures to the outer face of walls; on a typical house the
centreline figure is about 2-4 % lower. If a limit is within that margin, measure on the CAD drawing.
