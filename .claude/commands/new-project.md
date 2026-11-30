---
description: Start a Kerala building project from a photo brief or a CAD plan
argument-hint: <project-name> [path to client files or .dxf]
---
Start project `$1`. Load the `build-workflow` skill.

1. Run `python3 scripts/kbs.py new $1`.
2. If `$2` is a `.dxf`, run `python3 scripts/kbs.py import-dxf $1 $2` and report the import warnings.
   If `$2` is a folder or images, copy them to `projects/$1/01_brief/reference/`.
3. Delegate to **brief-analyst** (use the `project-intake` skill) to write the client brief and `brief.json`.
4. Report: the brief in five lines, the open questions for the client, and stop at **G0**.
