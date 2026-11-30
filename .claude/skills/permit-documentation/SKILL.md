---
name: permit-documentation
description: Prepare the Kerala building permit submission set and project document register - K-SMART route, owner documents, drawing list, certificates, NOCs, outline specification, post-permit steps. Use when the design has passed the rules review and the permit pack or document list is needed.
---
# Permit and documentation

## Route
Read `04_compliance/kmbr_report.json` -> `ROUTE` and the NOC rows.
- **Low-risk building** (e.g. A1 under 300 sq m and up to two storeys in the rule file): self-certified application;
  the acknowledgement certificate is the deemed permit.
- **Otherwise**: regular permit application with scrutiny.
All local bodies (corporations, municipalities, panchayats) take building applications on **K-SMART**.
Verify the current process on the official K-SMART / LSGD pages before finalising and record the date checked.

## Checklist to fill (`11_permit/permit_submission_checklist.md`)
A. Owner: title deed, land tax receipt (current year), possession certificate, location sketch / FMB, ID, consent if
   co-owned, previous permit and tax details for additions.
B. Licensee: registered architect / engineer / supervisor details and category valid for this building size.
C. Drawings: site plan with yards and road width, floor plans, elevations, sections, terrace plan, service plan
   (well, septic tank, soak pit, rainwater, solar when triggered), parking, area and FSI statement.
D. Certificates and declarations required by the rules for this route (structural, self-declarations).
E. NOCs triggered: fire, airport, railway, CRZ, monument, paddy/wetland conversion order, overhead-line clearance,
   pollution control (industrial), highway / PWD access where applicable.
F. Fees: computed by K-SMART from Schedule II; additional FSI fee if the base FSI is exceeded.
Each line: required? / who provides / status (received, pending, not applicable) / file name.

## What the pipeline gives the licensee
`03_design/drawings/plan.dxf` (plans on layers), `area_statement.md`, `04_compliance/kmbr_report.md`, site plan with
measured yards, services design-basis notes. Still to be drawn by the licensee: elevations, sections, K-SMART layer
format, title block, signatures.

## After the permit
Plinth-level inspection / verification -> construction -> completion certificate by the licensee -> occupancy
certificate (Rule 20; partial occupancy conditions for small houses) -> building number and property tax assessment
-> KSEB service connection and KWA connection. Permit validity and extensions: Rule 15.

## Register
`python3 scripts/kbs.py status <name>` rewrites `00_admin/document_register.md` from the files on disk.
A template that has not been filled still counts as incomplete.
