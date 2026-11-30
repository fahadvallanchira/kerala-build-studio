---
description: Permit pack, independent QA and client presentation for the G5 release
argument-hint: <project-name>
---
Project `$1`, Stage 9. Requires G4.

1. Delegate to **permit-documentation-officer**: permit submission checklist, outline specification, register.
2. Delegate to **presentation-qa** - a role that did not produce the work: full QA and the client presentation.
3. If the verdict is HOLD, route each defect to its owner role, fix, and repeat QA.
4. Present the verdict, the defect list and the client pack. Stop at **G5** - only a registered architect signs.
   After G5, run `python3 scripts/kbs.py vr $1` so the walkthrough banner turns to APPROVED.
