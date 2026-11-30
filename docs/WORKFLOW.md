# Workflow

```
 CLIENT BRIEF (photos, sketches, messages)        CAD PLAN (.dxf / PDF)
              |                                         |
        brief-analyst --------------------------- import-dxf / trace
              |
   G0  client freezes brief
              |
        site-analyst  ->  kmbr-policy-reviewer:  kbs.py envelope      "RULES BEFORE DESIGN"
              |
   G1  architect accepts envelope, permit route, NOC list
              |
        architect-planner: 2-3 options (plan.json)  ->  draw + check + preview VR on each
              |
   G2  architect + client choose an option
              |
     +--------+-----------+---------------+----------------+
 structural   electrical   plumbing    hvac-fire              (parallel)   kbs.py structure, mep
     +--------+-----------+---------------+----------------+
              |
        landscape-designer: kbs.py landscape   (driveway, lawn, beds, trees, screen, lights, drains)
              |
        kmbr-policy-reviewer: kbs.py check
              |
   G3  ◆ RULES REVIEW - registered architect (no open FAIL, REVIEW items owned)
              |
        interior-designer -> cost-estimator: kbs.py interiors, estimate
              |
   G4  ◆ COST REVIEW - architect + client
              |
        visualisation-artist + vr-developer: kbs.py vr, shots  (Blender renders, Unity/Quest build)
              |
        permit-documentation-officer  ->  presentation-qa (independent)
              |
   G5  ◆ FINAL QA & RELEASE - registered architect  ->  client pack, K-SMART submission by the licensee
```

## Every stage is a loop
Each box above repeats - work, show, feedback, revise - until the user says to move on. `kbs.py iterate` records a
round, `kbs.py next --by "<user>"` advances, `kbs.py status` shows the current stage and round. Nothing advances on
its own.

## What is different from a "one prompt" workflow

1. **Rules before design is computed, not described.** The envelope step gives the designer a polygon, a maximum
   ground-floor area and a height cap before any room exists.
2. **One model, many outputs.** Plans, compliance, services, cost and VR all read the same `plan.json`, so they cannot
   drift apart. Change the plan, re-run, and every document updates.
3. **Scripts do arithmetic; roles do judgement.** Areas, yards, loads and quantities are reproducible. The roles
   review, challenge and explain.
4. **Gates are enforced.** The gate command refuses to sign G3 with open FAILs, refuses out-of-order approvals and
   refuses a blank signatory. The VR banner stays red until G5.
5. **Rule values carry provenance.** Each rule block has a confidence flag and a source list, and the report shows how
   many results rest on unconfirmed values.
6. **QA is independent.** The role that checks did not produce the work, and it looks at rendered images, not only at
   numbers.
7. **Walkthrough in minutes, polish later.** A browser/WebXR build exists as soon as there is a plan; the
   Blender -> Unity -> Quest path is for the final client session.
8. **Site and permit are part of the workflow.** Land type, CRZ, road class, NOCs and the K-SMART submission set are
   handled by named roles.

## Timings to expect
The scripted pipeline (`kbs.py all`) runs in seconds. The time goes into the brief, option design, engineer reviews
and the human gates.
