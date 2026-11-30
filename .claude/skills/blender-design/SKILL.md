---
name: blender-design
description: Interior and exterior design in Blender for a Kerala Build Studio project - build the furnished, lit, material-finished scene from the pipeline outputs, render exterior, interior and dollhouse views, change the look through design.json, and export the HD model for VR and Unity. Use when asked for renders, interior or exterior design, elevation look, materials, lighting, or a Blender scene.
---
# Blender interior + exterior design

## Run
```
python3 scripts/kbs.py all <name>            # prerequisites: model, walls, furniture, services
python3 scripts/kbs.py blender <name> --quality preview            # fast check, all cameras
python3 scripts/kbs.py blender <name> --quality preview --only living
python3 scripts/kbs.py blender <name> --quality final              # client stills
```
Flags: `--quality preview|draft|final|print`, `--engine cycles|eevee`, `--device auto|cpu|gpu`,
`--shots ext,int,doll`, `--only <part of camera name>`, `--roof flat|sloped_tile`, `--time morning|noon|evening`,
`--no-render` (scene, .blend and HD model only).

Outputs: `09_visuals/blender/renders/*.png`, `<name>.blend`, `<name>.fbx`, `build_info.json`, and
`10_vr/model_hd.glb` (the walkthrough switches to it automatically; `kbs.py blender` refreshes the viewer).

## The loop
1. Render `preview`. **Open the PNGs and look** - every time. Check: black or missing surfaces, blown-out or dark
   rooms, furniture through walls or across doors, slats or curtains over an opening, camera inside furniture.
2. Change the design in `projects/<name>/07_interiors/design.json` (palette, roof, time of day, per-room options) or
   the plan / furniture upstream. Never hand-edit generated geometry.
3. Re-render only what changed with `--only`.
4. When the look is agreed, render `final` and list the images in `09_visuals/render_shot_list.md`.

## Design levers (see `blender/README.md` for the full table)
- Exterior character: `exterior.roof`, `wall_color`, `accent_color`, `sunshades`, `roof_overhang`, `time`.
- Interior character: `palette.floor_tile / floor_wood / joinery / fabric / fabric_accent / stone`.
- Per room: `rooms.<id>.false_ceiling`, `accent_wall` (`wood_slats` or `none`), `rug`, `curtains`.
- Furniture positions come from `kbs.py interiors`; services fittings from `kbs.py mep`.

Kerala cues worth using: warm off-white lime-plaster tones, laterite red or timber accents, clay-tile roof for a
traditional reading, deep eaves and shades (they are also climate devices), teak-tone joinery, cool stone floors,
morning light from the east.

## Rules
- Projections (sunshades, eaves) sit in the yards: keep them within Rule 26 Table 5 for the yard width and tell the
  kmbr-policy-reviewer if you increase them.
- The render shows the approved plan. If the design needs a wall, window or room to change, send it to
  architect-planner; do not fix it in Blender.
- Say what the images are: procedural visualisation. For photoreal finals, library assets are swapped in by hand in
  the `.blend`.
- No real people, no brand logos. Preview stamp stays in the presentation until G5.
- Report honestly which engine and quality you rendered with (`build_info.json`). EEVEE is untested in this repo.

## Real-time and live work
Open the `.blend`, viewport Rendered + EEVEE for a live fly-through. With a Blender MCP connection, call
`kbs_studio.build(project, render=False)` inside the open session and work on the scene with the user watching.
