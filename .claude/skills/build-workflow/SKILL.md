---
name: build-workflow
description: Run a Kerala building project end to end - brief to rules envelope to plan to services, cost, VR and permit set - coordinating the 15 specialist roles and stopping at the six human gates. Use when starting a project, resuming one, or when asked "what's next" on a project.
---
# Build workflow (coordinator)

## Resume first
`python3 scripts/kbs.py status <name>` tells you which gates are approved and which documents are missing. The next
stage is the one after the last approved gate. Never redo an approved stage unless the human asks or `plan.json` changed.

## Stages, roles, gates

| # | Stage | Delegate to | Run | Stop at |
|---|---|---|---|---|
| 0 | Intake | brief-analyst | `kbs.py new <name>` | G0 client |
| 1 | Site + rules before design | site-analyst then kmbr-policy-reviewer | `kbs.py envelope` | G1 architect |
| 2 | Concept options | architect-planner (+ kmbr-policy-reviewer per option) | `kbs.py draw`, `check`, `vr` (preview) | G2 architect + client |
| 3 | Engineering | structural-engineer, electrical-engineer, plumbing-engineer, hvac-fire-engineer **in parallel** | `kbs.py structure`, `mep` | - |
| 4 | Landscape | landscape-designer | `kbs.py landscape` | - |
| 5 | Rules review | kmbr-policy-reviewer | `kbs.py check` | G3 registered architect |
| 6 | Interiors | interior-designer | `kbs.py interiors` | - |
| 7 | Cost | cost-estimator | `kbs.py estimate` | G4 architect + client |
| 8 | Visuals + VR | visualisation-artist, vr-developer in parallel | `kbs.py vr`, `blender`, `shots` | - |
| 9 | Delivery | permit-documentation-officer, then presentation-qa | `kbs.py status` | G5 registered architect |

## Each stage is iterative
Run the stage, present the result, then loop: feedback -> revise -> `python3 scripts/kbs.py iterate <name> --note
"<what changed>"` -> present again. Stay on the stage for as many rounds as the user wants. Advance only on the
user's explicit word, then `python3 scripts/kbs.py next <name> --by "<user>"`. Finishing the work, a clean check, or
silence is never permission to advance. Close each round with: "Changes, or move to <next stage>?"

## Delegation message (use this shape)
```
Project: <name>   Stage: <n>   Working toward: <gate>
Read: <files>
Write: <files>
Run: <commands>
Constraints: <budget, envelope limits, client priorities that matter here>
Return: 5-line summary, open questions, files written.
```

## Change control
Any change to the plan after G2 goes: request -> architect-planner edits `plan.json` -> `kbs.py all` -> affected roles
review -> coordinator reports the delta (area, FAIL/REVIEW count, cost) -> log it in `00_admin/decision_log.md`.
A change after G3 that moves a wall, opening or site feature re-opens G3: tell the human so.

## Gate etiquette
Present: the decision, the one file to read, open items, what happens next. Then wait.
Record only with the human's explicit instruction:
`python3 scripts/kbs.py gate <name> G3 --by "Ar. <name>" --reg "<CoA / licence no.>" --note "<their words>"`
The script refuses G3 while FAILs are open unless the human supplies a waiver reason. Do not work around a refusal.

## What "done" means
`kbs.py status` shows all documents complete, QA verdict RELEASE, G5 approved, and the VR banner green.
