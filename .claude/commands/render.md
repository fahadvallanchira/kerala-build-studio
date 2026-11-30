---
description: Blender interior and exterior design pass - build the scene, render, check the images
argument-hint: <project-name> [preview|draft|final]
---
Project `$1`. Load the `blender-design` skill.

1. Make sure the pipeline outputs are current: `python3 scripts/kbs.py all $1`.
2. Delegate to **interior-designer** to set `projects/$1/07_interiors/design.json` from the client's references
   (palette, per-room options) and to **visualisation-artist** for exterior choices (roof, colours, time of day).
3. Run `python3 scripts/kbs.py blender $1 --quality ${2:-preview}`.
4. Open every PNG in `projects/$1/09_visuals/blender/renders/` and check them against the skill's list. Fix through
   `design.json` or upstream, and re-render the affected cameras with `--only`.
5. Show the human the exterior street view, one interior and the dollhouse views, say which engine and quality were
   used, and list what would need library assets for a photoreal final.
