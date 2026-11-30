# CAD layer convention (DXF in / out)

Draw in **metres**. One block of geometry per floor, all at the same origin or offset in x (declare the offset).

| Layer | Entity | Meaning |
|---|---|---|
| `SITE-PLOT` | closed LWPOLYLINE | plot boundary |
| `KBS-LEVELS` | TEXT `LEVEL|GF|Ground Floor|0.45|3.15|0` | id, name, floor elevation, floor-to-floor height, x offset of this floor's drawing |
| `GF-ROOM` | closed LWPOLYLINE | one per room, on wall centrelines, edges shared exactly with neighbours |
| `GF-TAG` | TEXT `Living|living` | room name and type, insertion point inside the room |
| `GF-DOOR` | LINE | along the wall across the door; length = door width |
| `GF-WIN` | LINE | along the wall across the window; length = window width |

Repeat with `FF-`, `SF-`... for other floors. Room types are listed in `docs/PLAN_SCHEMA.md`.

`python3 scripts/kbs.py import-dxf <name> <file.dxf>` writes `03_design/plan.json` and prints warnings
(untagged rooms, missing plot). A drawing does not carry road data, occupancy or budget - add `site.edges` and
`project` afterwards.

`python3 scripts/kbs.py draw <name>` exports `03_design/drawings/plan.dxf` on the same layers plus `*-WALL`
(double lines) and `*-E`, `*-P`, `*-H` (service points) for reference. It opens in AutoCAD, BricsCAD, ZWCAD, LibreCAD.

Existing office drawings with double-line walls: add the `*-ROOM` centreline polylines and tags on top (ten minutes
for a house) rather than trying to convert wall lines.
