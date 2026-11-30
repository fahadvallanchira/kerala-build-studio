---
name: vr-walkthrough
description: Build the 3D model and playable walkthrough from plan.json - glTF model, browser/WebXR viewer for desktop, phone and Meta Quest, dollhouse view with services overlays - and take it on to Blender renders and a Unity Quest build. Use when a model, render, walkthrough or VR build is needed.
---
# 3D model and VR walkthrough

## One command
`python3 scripts/kbs.py vr <name>` -> `10_vr/`:
`model.glb` (walls with door and window openings, floors, ceilings, stairs, furniture blocks, site, road, compound
wall), `scene.json` (levels, rooms, services points, status), `index.html` + `viewer.js` + `vendor/` (three.js, MIT).

Preview: `python3 scripts/kbs.py serve <name>` -> http://localhost:8080.
Screenshots for checking and presentations: `python3 scripts/kbs.py shots <name>` (needs playwright + Chrome).

## Controls
Desktop: click to look, WASD, Shift to run, F dollhouse, PageUp/PageDown floors.
Phone: left half of the screen walks, right half looks. Buttons: Dollhouse, Floor +/-, Electrical, Plumbing, HVAC, Furniture.
Headset (Meta Quest browser): Enter VR; trigger teleports to any floor or stair you point at; left stick walks;
right stick snap-turns.

## Headset delivery
WebXR only runs on HTTPS (or localhost). Upload the whole `10_vr/` folder to a static HTTPS host and open the URL in
the Quest browser. The folder is self-contained - no external downloads at run time.

## Model conventions
- glTF is Y-up; plan (x, y) maps to world (x, height, -y); units metres.
- Node names: `<level>_<part>__<material>`; parts: walls, floor, ceiling, glass, doors, stairs, furniture;
  plus `site_*`. The viewer and the Unity importer group by the level prefix.
- Flat roofs and parapets are generated. Sloped tile roofs, sunshades, elevation features and real furniture are
  added in Blender.

## Blender (interior + exterior design, renders, HD model)
`python3 scripts/kbs.py blender <name>` - see the `blender-design` skill and `blender/README.md`. It writes
`10_vr/model_hd.glb`; the walkthrough then loads the furnished model automatically for as long as it is newer than
`plan.json`.

## Unity + Meta Quest 3 / 3S
`unity/README.md`: glTFast import, XR Interaction Toolkit rig, teleport areas on `*_floor`, light baking, Android build.

## Quality bar before a client sees it
Doors read as 2.1 m at 1.6 m eye height; every room reachable; no missing walls; floors do not flicker;
banner shows PREVIEW until G5; services overlays line up with the layout drawings.
