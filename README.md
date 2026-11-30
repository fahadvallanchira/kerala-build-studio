# Kerala Build Studio

A Claude Code project that takes a building project in Kerala from a **photo brief or a CAD plan** to a **walkable VR
model** with the full document set: rules envelope, plans, KMBR pre-check, structure, electrical, plumbing and HVAC
layouts, landscape plan, priced BOQ, permit checklist and client pack. One coordinator directs **15 specialist roles**; **six gates**
keep the decisions with the architect and the client.

> **Draft outputs only.** Rule values are unverified against the gazette, cost rates are placeholders and the
> engineering is preliminary. A registered architect and licensed engineers must check and sign everything.

## User guide (start here)

New to this? Read the step-by-step guide. It assumes no prior knowledge.

- **[docs/USER_GUIDE.html](docs/USER_GUIDE.html)** - download the repo, then open this file in your browser.

It covers: what the project is, installing Python and Claude Code on Windows, Mac and Linux, a first run with the
sample house, the visual cockpit, working with Claude, the ten stages, the six gates, starting your own project,
the 15 roles, 12 skills, every command, where files go, limits, common problems and a word list.

### Install in short

1. Install [Python 3.10+](https://www.python.org/downloads/) and [Claude Code](https://code.claude.com/docs/en/quickstart).
2. Download this repo (green **Code** button, then **Download ZIP**) and unzip it, or `git clone` it.
3. In a terminal, inside the folder: `python3 -m pip install -r requirements.txt` (on Windows use `python`).
4. `python3 scripts/kbs.py ui` and open http://localhost:8090 - the finished `demo` project is already there.
5. In a second terminal, in the same folder, run `claude` and type `/status demo`.

### The ten stages

| # | Stage | What happens | Gate |
|---|---|---|---|
| 0 | Intake | Photos, sketches or a CAD plan become a brief and budget | G0 client |
| 1 | Site and rules | Site facts, then what the plot allows, before any design | G1 architect |
| 2 | Concept plan | Two or three plan options; one is chosen | G2 architect + client |
| 3 | Engineering | Preliminary structure, electrical, plumbing, HVAC | |
| 4 | Landscape | Driveway, lawn, planting, trees, outdoor lights, drainage | |
| 5 | Rules review | Full KMBR pre-check of the chosen plan | G3 registered architect |
| 6 | Interiors | Furniture, materials, lighting | |
| 7 | Cost | Priced BOQ, cost per sq ft, budget check | G4 architect + client |
| 8 | Visuals and VR | Blender renders and a walkthrough | |
| 9 | Delivery | Permit set, independent QA, client presentation | G5 registered architect |

Every stage repeats until you say it is right. Gates need a real person's name; Claude never signs.

## Quick start

```bash
pip install -r requirements.txt
python3 scripts/kbs.py new demo --sample     # scaffold a project with the sample 4-bedroom house
python3 scripts/kbs.py all demo              # envelope, drawings, KMBR check, structure, MEP, interiors, BOQ, VR
python3 scripts/kbs.py blender demo --quality preview   # Blender interior + exterior renders (needs Blender or `pip install bpy`)
python3 scripts/kbs.py serve demo            # open http://localhost:8080 and walk through it
python3 scripts/kbs.py status demo           # gates and document register
```

With Claude Code, open this folder and use the slash commands:

| Command | Does |
|---|---|
| `/new-project <name> [files or .dxf]` | intake from a photo brief or CAD plan -> G0 |
| `/rules-first <name>` | site facts + buildable envelope before design -> G1 |
| `/design-options <name>` | 2-3 checked, walkable plan options -> G2 |
| `/engineering <name>` | structure, electrical, plumbing, HVAC/fire in parallel |
| `/landscape <name>` | driveway, lawn, beds, trees, screen, outdoor lighting |
| `/compliance <name>` | KMBR rules review -> G3 |
| `/estimate <name>` | interiors, BOQ, budget check -> G4 |
| `/vr <name>` | 3D model + walkthrough |
| `/render <name> [preview/draft/final]` | Blender interior + exterior design, renders, HD model |
| `/deliver <name>` | permit pack, independent QA, client presentation -> G5 |
| `/gate <name> <G0-G5> <signatory>` | record a human approval |
| `/status <name>` | where things stand |

## Visual cockpit

```
python3 scripts/kbs.py ui        # then open http://localhost:8090
```

A local web page (this computer only) showing the ten stages, the current stage and round, drawings, the KMBR pre-check table, cost, documents and gate sign-off. Buttons run the scripted steps, record a feedback round, move to the next stage and sign a gate. The design and review judgement still happens in Claude Code: each stage shows the command to paste there. Tested in headless Chrome at desktop and phone widths.

## What is in the box

- `CLAUDE.md` - coordinator instructions (rules of engagement, stages, gates)
- `.claude/agents/` - the 15 roles · `.claude/skills/` - 12 skills · `.claude/commands/` - 12 commands
- `scripts/kbs.py` - the pipeline (Python; shapely, ezdxf, openpyxl, pyyaml)
- `rules/kmbr_2019.yaml` - KMBR 2019 values as amended to October 2025, with confidence flags; `rules/SOURCES.md`
- `rates/kerala_rates.csv` - rate file (**placeholders** - replace before quoting)
- `templates/project/` - every document a project needs · `docs/` - workflow, roles, schema, CAD layers, document list
- `vr/viewer/` - browser / WebXR walkthrough (three.js vendored, MIT)
- `blender/kbs_studio.py` - interior + exterior design in Blender (furnished, lit scene; Cycles / EEVEE renders) · `unity/` - Quest build notes
- `examples/sample-villa/` - sample plan and brief

## Tested and not tested

Tested here on the sample house: the whole pipeline, DXF export and re-import, gate enforcement, the BOQ workbook, and
the walkthrough in headless desktop Chrome (loads, renders, no console errors), and the Blender pass in Blender 5.3
with Cycles on CPU (scene build, renders, .blend, FBX and HD model export).

Not tested here: the walkthrough on a physical headset or phone, Blender's EEVEE real-time engine and GPU rendering
(no graphics card in the build environment), the Unity steps.

## Read before using on a live project

1. **The rule file has not been proof-read by a person.** It was transcribed from the 2025 amendment gazette by an
   automated reader. Every value is flagged; `rules/SOURCES.md` lists the open queries. The architect confirms at G1/G3.
2. **Panchayat sites need KPBR 2019.** The pre-check runs KMBR values and says so.
3. **Rates are placeholders.** Good for comparing options; not for a client quotation.
4. **Engineering outputs are concept-stage.** Licensed engineers design and sign structure and services.
5. **The pre-check is not an approval.** K-SMART scrutiny and the signing licensee are final.
6. **Areas are on wall centrelines** - a few per cent under gazette measurement. Near a limit, measure on CAD.

## Known limits of the generators

- Plans are rectilinear rooms on wall centrelines; curved walls, split levels and sloped roofs are added in CAD / Blender.
- Service points are placed by rule and need the engineer's review; sockets in open-sided rooms (porch, sit-out) can
  land on an open edge.
- Furniture is block massing in the plain model; the Blender pass replaces it with procedural furniture -
  clean visualisation quality, not photographs. Library assets are swapped in by hand for photoreal finals.
- The walkthrough has no wall collision; floors are changed with the buttons or by teleporting onto the stair.

## Licence

MIT - see `LICENSE`. The walkthrough viewer includes three.js (MIT) in `vr/viewer/vendor/`.
