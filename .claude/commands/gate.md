---
description: Record a human gate approval (only with the signatory's name from the human)
argument-hint: <project-name> <G0-G5> <name of person signing> [registration no.]
---
Record gate `$2` for project `$1`.

Only proceed if the human has, in this conversation, told you who is signing. If `$3` is empty, ask for the name and
stop. For G3 and G5 a registration number is required. Never add `--waive` unless the human dictates the waiver reason.

Run: `python3 scripts/kbs.py gate $1 $2 --by "$3" --reg "$4" --note "<the human's words>"`

If the script refuses, report its message as is. Then run `python3 scripts/kbs.py status $1` and say what stage opens.
