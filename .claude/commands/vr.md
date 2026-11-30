---
description: Build the 3D model and playable walkthrough, check it visually, and give the link
argument-hint: <project-name>
---
Project `$1`.

1. Run `python3 scripts/kbs.py vr $1` then `python3 scripts/kbs.py shots $1`.
2. Open the screenshots in `projects/$1/09_visuals/` and check them (missing geometry, unreachable rooms, dark views).
3. Delegate to **vr-developer** for the test checklist and, if asked, the Unity/Quest build; to
   **visualisation-artist** for the render shot list and Blender pass.
4. Tell the human how to open it: `python3 scripts/kbs.py serve $1` for a local preview; for a headset, host the
   `10_vr/` folder on HTTPS. State whether the banner is PREVIEW or APPROVED.
