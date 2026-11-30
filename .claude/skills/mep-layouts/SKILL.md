---
name: mep-layouts
description: Generate and review preliminary electrical, plumbing and HVAC layouts and schedules for a Kerala building from plan.json - points, load and DB schedule, KSEB service, water demand, tanks, septic, pipe sizes, cooling loads, exhaust and ventilation checks. Use when services need to be laid out, costed or shown in the VR overlays.
---
# Services layouts (electrical, plumbing, HVAC)

`python3 scripts/kbs.py mep <name>` writes, under `06_mep/`:
- `mep.json` - every point (system, type, level, room, x/y, height) and schematic pipe routes; feeds the BOQ and VR.
- `electrical/` `plumbing/` `hvac/` - a layout SVG per floor and a design-basis markdown with schedules.

## How points are placed
- Lights on a grid; fans on the room's long axis; 6 A and 16 A sockets spaced round the perimeter; switchboard beside
  the first door; AC indoor unit on an external wall with the outdoor unit outside it; exhaust fans on external walls;
  geysers in toilets; MDB in the entry hall, a sub-board per upper floor; EV point in the porch.
- Fixtures by room type; a soil or waste stack outside the external wall of each wet room; schematic routes from the
  overhead tank to wet rooms and from stacks to the septic tank / soak pit in `site.features`.
These are starting positions. The engineer's review moves them to suit furniture and structure.

## Sizing basis (all rules of thumb - label them so)
- Electrical: 15 W light, 60 W fan, 60 W per 6 A socket, 500 W per 16 A socket, 1.5 kW AC, 2 kW geyser, 3.3 kW EV.
  Connected load over 5 kW is treated as three-phase - confirm against the KSEB Supply Code with the section office.
  Lighting circuits up to 10 points, 16 A power circuits up to 2 points, dedicated circuits for AC and geyser.
- Plumbing: 135 litres per person per day (IS 1172); overhead tank one day's demand; sump 1.5 days; septic tank from
  the IS 2470 size table by users.
- HVAC: about 110 W per sq m + glazing, people and top-floor roof gains; window area target one-sixth of floor area
  for warm-humid climate; cross-ventilation = windows on two different faces.

## Review checklist (write `engineers_review.md` in each discipline folder)
Electrical: points vs furniture; phase balance; DB location; earth pits; surge protection; solar and inverter.
Plumbing: stacking; shafts and sunken slabs; tank location and head; pit positions vs KMBR distances; rain outlets.
HVAC: rooms that fail ventilation targets; unit sizes; outdoor unit positions clear of setbacks; drains.

## Changing the result
Edit the plan (room types, windows, `services.ac_rooms`, `site.features`, `project.occupants`) and re-run.
Do not edit generated SVG / JSON / markdown.
