# One coordinator, 15 specialist roles

| Lane | Role | Owns | Gate |
|---|---|---|---|
| Brief | brief-analyst | client brief, brief.json | G0 |
| Brief | site-analyst | site analysis, NOC checklist, `site` data | G1 |
| Brief | **kmbr-policy-reviewer** ◆ | envelope, compliance report, reviewer's note | G1, G3 |
| Design | architect-planner | plan.json, options, design basis, drawings | G2 |
| Design | structural-engineer | preliminary structure, engineer's review | G3 |
| Services | electrical-engineer | electrical layout and schedules | G3 |
| Services | plumbing-engineer | water, drainage, septic, rainwater | G3 |
| Services | hvac-fire-engineer | cooling, ventilation, fire and life-safety note | G3 |
| Site | landscape-designer | landscape layout, plant schedule, outdoor lighting and drainage | G3, G4 |
| Interiors | interior-designer | furniture layout, materials, lighting concept | G4 |
| Cost | **cost-estimator** ◆ | BOQ, estimate, value engineering | G4 |
| Visuals & VR | visualisation-artist | 3D model, Blender renders, shot list | G5 |
| Visuals & VR | vr-developer | WebXR build, Unity/Quest build, VR tests | G5 |
| Delivery | permit-documentation-officer | K-SMART permit set, specification, register | G5 |
| Delivery | **presentation-qa** ◆ | independent QA, client presentation | G5 |

The **Coordinator** is the main Claude session (instructions in `CLAUDE.md`): it sequences the roles, runs the
pipeline, tracks gates and reports to the humans. ◆ marks the three review checkpoints.

Humans in the loop: the **client** (G0, G2, G4), the **architect** (G1, G2, G4) and a **registered architect or
licensed engineer** (G3, G5). Licensed structural, electrical, plumbing and fire professionals design and sign their
disciplines; the AI roles prepare, pre-check and coordinate.
