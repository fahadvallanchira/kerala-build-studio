---
name: project-intake
description: Convert a client's photo brief - reference house images, plot photos, hand sketches, WhatsApp messages, voice-note transcripts - into client_brief.md and brief.json for a Kerala building project. Use at the start of a project or when the client sends new reference material.
---
# Project intake from a photo brief

1. `python3 scripts/kbs.py new <name>` if the project folder does not exist. Put the client's files in
   `projects/<name>/01_brief/reference/`.
2. Read every image. Keep three lists: **stated** (client said it), **seen** (visible in a photo, unverified),
   **assumed** (your default - must be confirmed).
3. Fill `01_brief/client_brief.md`. Keep the client's own words for priorities.
4. Write `01_brief/brief.json`:
```json
{
  "client": "", "family": "", "occupants": 5,
  "plot": {"dimensions_m": [12.2, 18.3], "area_cents": 5.5, "survey_no": "", "source": "stated|seen|assumed"},
  "local_body": {"type": "municipality|corporation|panchayat", "name": "", "district": ""},
  "road": {"side": "north", "width_m": 6.0, "class": "unnotified", "source": "stated|seen|assumed"},
  "occupancy": "A1",
  "rooms": ["4 bedrooms", "home office", "pooja", "car porch for 1 car"],
  "style": "", "roof": "flat|sloped|mixed",
  "reference_images": [{"file": "reference/img1.jpg", "client_likes": "", "notes": ""}],
  "priorities": [], "vastu": "none|preference|strict",
  "budget_inr": {"construction": 0, "interior": 0},
  "target_dates": {"start": "", "housewarming": ""},
  "open_questions": []
}
```
5. Ask the client the open questions in one short message. Typical essentials: plot dimensions and which side the
   road is on, road width, local body, budget split, ground-floor bedroom needed or not.

## Reading reference images
Describe massing (boxy / pitched / mixed), storeys, roof, openings (large glazing costs more and heats up west faces),
materials, colour, landscape. Say what suits Kerala rain and sun and what will need adaptation (flat roofs need
serious waterproofing and overhangs; large west glazing needs shading). Do not copy a reference building; extract
intent.

## Units
Clients speak in cents and square feet. 1 cent = 40.47 sq m = 435.6 sq ft. Store metres; show both.
