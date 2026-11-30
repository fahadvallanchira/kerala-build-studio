# Blender: interior and exterior design

`kbs_studio.py` turns the pipeline's outputs into a finished Blender scene and renders it.

```
python3 scripts/kbs.py all <name>                      # the scene is built from these outputs
python3 scripts/kbs.py blender <name>                  # draft renders, .blend, HD model for the VR viewer
python3 scripts/kbs.py blender <name> --quality final  # 2560 x 1440, 256 samples
python3 scripts/kbs.py blender <name> --quality preview --only living     # one fast shot
python3 scripts/kbs.py blender <name> --roof sloped_tile --time evening
python3 scripts/kbs.py blender <name> --engine eevee   # Blender's real-time engine (needs a GPU)
```
`kbs.py blender` uses the `blender` program if it is on PATH (or `$BLENDER`), otherwise Python with `pip install bpy`.

## What it builds
- **Shell** from `10_vr/model.glb`: walls with openings, floors, ceilings, stairs, site, road, compound wall.
- **Materials**: procedural paint, vitrified tile with grout, timber, stone, fabric, asphalt, grass, architectural
  glass that lets sunlight into rooms.
- **Exterior**: window and door frames with mullions, sunshades over openings, roof eave and parapet coping (flat) or
  a hipped clay-tile roof (`sloped_tile`), gate with piers and lamps, coconut palms, shrubs, sun and sky by time of day.
- **Interior**: beds with mattress, pillows, duvet and side tables; wardrobes with shutters and handles; sofas with
  cushions; TV wall with timber slats; coffee and dining tables with chairs; modular kitchen with counter, shutters,
  hob, sink and backsplash; desks; false ceiling with cove light; downlights and ceiling fans at the electrical
  layout's points; curtains; WC, vanity and mirror at the plumbing points; AC units at the HVAC points; plants, rug, car.
- **Cameras**: three exterior, one per main room, one dollhouse per floor.
- **Outputs** in `09_visuals/blender/`: `renders/*.png`, `<name>.blend`, `<name>.fbx` (Unity), `build_info.json`;
  and `10_vr/model_hd.glb`, which the VR walkthrough then uses instead of the plain model.

## Design is data: `07_interiors/design.json`
The interior-designer and visualisation-artist change the look by editing this file, then re-running.
Colours are linear RGB 0-1.

| Key | Effect |
|---|---|
| `exterior.roof` | `flat` (parapet, eave, coping) or `sloped_tile` (hipped clay tile, parapet removed) |
| `exterior.wall_color`, `accent_color` | facade paint; timber / fascia accent |
| `exterior.sunshades`, `sunshade_projection`, `roof_overhang` | projections - keep within what Rule 26 Table 5 allows for the yard |
| `exterior.time` | `morning`, `noon`, `evening` sun |
| `palette.*` | floors, walls, joinery, fabrics, counter stone, metal |
| `rooms.<room id>` | `{"false_ceiling": false, "accent_wall": "none", "rug": false, "curtains": false}` per room |
| `render.interior_types` | which room types get an interior camera |

## Quality and speed
| Setting | Size | Samples | Use |
|---|---|---|---|
| `preview` | 960 x 540 | 16 | checking a change |
| `draft` | 1280 x 720 | 40 | internal review |
| `final` | 2560 x 1440 | 256 | client stills |
| `print` | 3840 x 2160 | 512 | boards |

Cycles uses a GPU automatically when Blender finds one (OptiX, CUDA, Metal, HIP, oneAPI).
Measured here on 2 CPU cores with no GPU: preview about 30-60 s per shot, draft 1.5-4.5 min. A desktop GPU is
typically many times faster.

## Real-time view
Open `09_visuals/blender/<name>.blend`, set the viewport to Rendered (hold Z) and choose EEVEE as the render engine:
you can fly through the lit, furnished model live. `--engine eevee` renders stills the same way.
EEVEE needs a graphics card and was **not tested** in this repository's build environment; Cycles was.

## Driving Blender live from Claude (Blender MCP)
With Blender open and a Blender MCP server connected, Claude can run the same builder inside your session:
```python
import sys; sys.path.insert(0, "<repo>/blender"); import kbs_studio
kbs_studio.build("<repo>/projects/<name>", render=False)
```
and then adjust objects, materials and cameras with you watching the viewport. Keep lasting changes in `design.json`
(or in the `.blend` saved under a new name) - re-running the builder regenerates the scene from scratch.

## Limits
Furniture and planting are procedural: clean architectural-visualisation quality, not photographs. For photoreal
finals, swap in library assets (sofa, bed, plants, car, textures with real maps) in the `.blend` and render `final`.
Elevation design beyond frames, shades, eaves and the two roof types is modelled by hand.
The scene always shows what `plan.json` says; do not move walls in Blender.
