---
name: landscape-design
description: Generate and develop the landscape layout for a Kerala Build Studio project - driveway, paving, lawn, planting beds, trees, bamboo screen, kitchen garden, outdoor lights, taps and yard drains - with plant schedule, permeable-area figure, BOQ quantities and Blender / VR planting. Use when landscaping, garden, courtyard planting, driveway, compound or outdoor lighting design is needed.
---
# Landscape design

## Run
```
python3 scripts/kbs.py landscape <name>     # layout, plan drawing, design basis, plant schedule
python3 scripts/kbs.py all <name>           # so the rules check, BOQ and 3D model pick it up
python3 scripts/kbs.py blender <name> --quality preview --shots ext    # see it planted
```
Outputs in `07b_landscape/`: `landscape.json`, `landscape_plan.svg`, `landscape_design_basis.md`.

## What the generator does
- **Driveway** from the gate (`site.features` type `gate`) to the car porch, 3.2 m wide, in permeable pavers.
- **Plinth apron** 0.6 m paved band round the building.
- **Planting beds** 0.6 m wide inside the side and rear boundaries, kept 1 m clear of the well, septic tank and pits.
- **Kitchen garden** bed beside the work area or kitchen when there is room.
- **Lawn** on whatever open ground remains.
- **Trees:** a feature tree and slim palms toward the front, a palm or shade tree at the rear, each checked against
  distance from the building, driveway, pits (3 m), well (2 m) and other trees. On tight plots it searches the lawn
  for the roomiest spot and may place only one tree - that is the honest answer for a 5-cent plot.
- **Bamboo screen** along the longest side boundary. **Shrubs** along the beds.
- **Lights** (driveway bollards, tree uplights), **garden taps** front and rear, **yard drains** at the front corners.
- **Areas**: lawn, beds, pavers, apron, green cover as % of plot, permeable open space % (and the figure if the
  driveway is concreted).

Options in `plan.json`: `"landscape": {"driveway_width": 3.2, "apron_width": 0.6, "bed_width": 0.6, "screen": true}`.

## Where it flows
- **Rules check:** the permeable open-space line (KMBR Rule 26, at least 50 %) uses the landscape figure.
- **BOQ:** section "G Landscape" - lawn, beds, trees, palms, bamboo, shrubs, pavers, apron, lights, taps, drains,
  topsoil. Counted inside the construction budget check.
- **3D / VR:** paving, beds and simple planting massing go into `model.glb`.
- **Blender:** trees, palms, bamboo clumps, shrubs and garden lights are built from `landscape.json`.

## The designer's review (`07b_landscape/landscape_brief.md`)
Existing trees keep / remove; arrival and gate; zone by zone intent; species changes with reasons; levels and
drainage; lighting points for the electrical engineer; maintenance; what was changed in `plan.json` and why.

## Kerala cues
Shade the west and south walls; a courtyard with planting is the most valued outdoor room; frangipani, areca,
heliconia, ixora, hibiscus, jasmine, curry leaf, banana and tulsi are familiar and hardy; laterite or stone edging;
gravel or pebble margins instead of thin lawn strips in narrow side yards (lawn fails in deep shade).

## Limits - say them
Rule-based first pass: no contours, no existing-tree survey, no irrigation design, no retaining walls. Planting in
the VR model is block massing; Blender planting is procedural. Species and spacings are typical guidance to be
confirmed with a nursery.
