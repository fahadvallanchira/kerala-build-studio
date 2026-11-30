# Rule sources

Extraction date: **2026-11-18**. Re-check for later amendments before relying on any value.

| Source | What was read |
|---|---|
| Kerala Municipality Building (Amendment) Rules 2025, S.R.O. 1240/2025, Gazette Extraordinary No. 3808 dated 29-Oct-2025 (G.O.(P) No.53/2025/LSGD) - LSGD building-permit site, `Content/Rules/KBR2025.pdf` | Rules 2, 4, 5, 9, 15, 19-31, 33-37, 39, 39A, 42, 74-79; Tables 2-11, 17, 19 as amended |
| Kerala Municipality Building (Amendment) Rules 2020 (LSGD and Fire & Rescue hosted copies) | Table 4 structure, Table 7 access, Table 9 parking as first substituted |
| Kerala Municipality Building Rules 1999 (LSGD site) | Rainwater storage litres per sq m; well / pit distances - **carried forward, low confidence** |
| IKM / K-SMART and LSGD pages, 2025-2026 press | Permit filing on K-SMART for urban (from Jan 2024) and rural (from Apr 2025) local bodies |

## How the extraction was done
The gazette PDF was read in three passes by an automated reader and the numeric provisions transcribed into
`kmbr_2019.yaml`. Where two passes agreed the value is `medium`; where only one pass covered it, or passes differed,
that is noted in the YAML. **No value has been proof-read by a human against the gazette yet - nothing is `high`.**

## Open queries for the architect
1. Table 4, Group A1: rear yard (average 1.5 / minimum 1.0) and side yards (1.0 / 1.0) - confirm as in force.
2. Table 9: units up to 75 sq m - 1 space per 2 units (2025 reading) or per 3 units (2020 text).
3. Rule 76(3): rainwater storage litres per sq m by occupancy.
4. Rule 75 / 79: well-to-pit and pit-to-boundary distances.
5. Rule 24: exemption for single / dual unit houses up to 8 m.
6. Category I / II distinctions (coverage 65 / 60 %, FSI) seen in the Panchayat amendment - not modelled.

## Updating
Edit the YAML block, set `conf: high`, record the rule, gazette reference, reader's name and date here. Re-run
`kbs.py check` on live projects.
