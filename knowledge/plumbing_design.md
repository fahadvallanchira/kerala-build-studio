# Plumbing, sanitation, drainage and rainwater design for Kerala houses and small buildings

Research note for `scripts/kbs/mep.py`, the `plumbing-engineer` role and the `mep-layouts` skill.
Compiled 2026-11-20 from web research. Preliminary design aid only; a licensed engineer designs and signs.

**How to read the evidence labels**

| Label | Meaning |
|---|---|
| **[REG]** | Kerala statutory rule (KMBR 2019 as amended 2025, KWA, Ground Water Act) |
| **[STD]** | Indian Standard / NBC text read directly (IS 1172, IS 2470 Parts 1 and 2) |
| **[NBC-D]** | BIS *preliminary draft* of the NBC Part 9 revision (Nov 2024). It is "largely based on" IS 1172 / IS 2065 / IS 12183 and the NBC 2016 text, but it is a draft, the extract was OCR-garbled in places, and clause numbers may differ from NBC 2016 |
| **[MAN]** | Government manual / advisory (CPHEEO 2013, MoDWS handbook, Kerala committee report) |
| **[ROT]** | Industry rule of thumb or trade guide; not a code value |
| **[CALC]** | Computed here from a cited formula; not quoted from any source |
| **[UNVERIFIED]** | Recalled or inferred; could not be confirmed from a primary source in this session |

Source keys such as `[S3]` refer to the list in section 14. Section 13 lists everything that could not be verified.

**Access limits met during research.** Direct downloads were blocked; documents were read through a fetch tool that
summarises long PDFs in 100 000-character windows. IS 2065, IS 1742, IS 5329, IS 12183, IS 15797, IS 2470 Part 2 on
law.resource.org, the CGWB recharge manual, BIS training notes on rainwater harvesting and biodigesters, and the
Kochi price page could not be opened. Where a draft NBC table stood in for those standards it is marked [NBC-D].

---

## 0. Findings that contradict the repo today

| # | Where | Now | Finding | Evidence |
|---|---|---|---|---|
| 1 | `rules/kmbr_2019.yaml` `rainwater.litres_per_sqm` | `F: 0`, `H: 25`, no `J` | The 2019 Rule 76 table read from the official PDF lists A1 25, A2 25, B 50, C 50, D 50, E 50, **F 25**, G1 50, G2 50, **J 25**. H is not in the list, and the 2025 amendment exempts Group H outright. A second (secondary) source gives the same two groups: 25 for A1/A2/F/J, 50 for B/C/D/E/G1/G2 | [REG] S1, S4 |
| 2 | same file, comment "carried from the 1999 rule" | conf low | The capacities are in the 2019 text of Rule 76 itself, so `conf` can go to medium for the listed groups | [REG] S1 |
| 3 | `mep.py` vent note "carried 0.6 m above roof" | 0.6 m | Draft NBC asks for the vent/soil pipe to end at least 1.5 m above the eaves, flat roof or parapet, or above the head of any window within 3 m, whichever is higher, with a cowl | [NBC-D] S6 |
| 4 | `mep.py` septic table row `(50, 4.0, 1.4, 2.0)` | 50 users | IS 2470-1 Table 5 stops at 20 users. The 50-user rows are in Table 6 (housing colonies, length 5.0 m, breadth unreadable in the extract) and Table 7 (hostels, 5.0 x 1.6 x 1.3/1.4). The repo row matches neither | [STD] S7 |
| 5 | `mep.py` septic rows for 5-20 users | 2-year depths | Match IS 2470-1 Table 5 two-yearly column exactly (1.05, 1.40, 2.00, 1.80 m). Keep, but add 0.3 m freeboard, the 1 000 L / 0.75 m / 1.0 m minima and the two-chamber rule | [STD] S7 |
| 6 | `mep.py` "1 downpipe per 40 sq m" | 110 mm | Draft NBC Table 23: a 100 mm pipe serves 84 m2 at 100 mm/h and 56 m2 at 150 mm/h (cast-iron basis). 40 m2 is safe but roughly 1.4x to 2x conservative; make it intensity-driven | [NBC-D] S6 |
| 7 | `mep.py` OHT = 1 day, sump = 1.5 days | fixed | Draft NBC 4.4.10: for plotted development an overhead tank of half a day's demand is the stated minimum under intermittent supply; combined storage splits roughly two-thirds underground, one-third overhead. The repo values are a Kerala habit, not the code; make them source-dependent and label them | [NBC-D] S5 |
| 8 | `mep.py` fixtures all at `z=0.4`, floor trap at room centroid, one fixture string per wall | — | No clearances, heights, wet/dry zoning or stack-distance check. See section 7 and 11.7 | — |
| 9 | `mep.py` every waste stack routed to `soak_pit` | — | Soak-pit size must then include greywater (about 2.6x the black-water flow), and a soak pit is not allowed where percolation is slower than 30 min or the water table is high. See 5.3 and 11.5 | [STD] S8 |
| 10 | `kmbr_2019.yaml` `wells_and_pits.conf: low` | 7.5 / 1.2 / 1.2 | Confirmed from the 2019 PDF: pits and septic tanks not within 7.5 m of an existing well nor within 1.2 m of plot boundaries; well 1.2 m from non-street boundaries and the building setback from a street. Raise to medium/high | [REG] S1 |
| 11 | not in repo | — | Rule 79 (2019): septic tank to IS 2470 required for new buildings above 100 m2 built-up unless sewered. Rule 78 (2019): solar water heating for A1/A2/C/D above 500 m2 (single-family above 400 m2), 25 L/day per bathroom and kitchen. Neither is in the YAML | [REG] S1 |

---

## 1. Water demand and storage

### 1.1 Per-capita demand

| Case | Litres per head per day | Basis |
|---|---|---|
| House connection, community up to 20 000, no full flushing | 70-100 | [STD] IS 1172 cl. 4.1, S9 |
| Community 20 000-100 000, full flushing | 100-150 (IS 1172); 100-135 (draft NBC) | [STD] S9; [NBC-D] S5 |
| Community above 100 000, full flushing | 150-200 | [STD] S9 |
| LIG/EWS (IS 1172) or MIG/LIG/EWS (draft NBC) | may be reduced to 135 | [STD] S9; [NBC-D] S5 |
| Of which flushing | 45 | [STD] IS 1172 cl. 4.1.1 |
| Stand-post | 40 minimum | [STD] S9 |

So 135 lpcd is the *reduced* figure, not the top of the range. It is the right default for a Kerala house on a well
or KWA, but the design basis should say "135 lpcd (IS 1172 reduced figure; 150-200 for full-flush city supply)".
Split 90 domestic + 45 flushing [NBC-D]. Draft NBC also gives a 60:40 cold:hot split of domestic demand.

Other occupancies (total litres per head per day unless noted) — draft NBC Table 1, consistent with IS 1172 cl. 4.2:

| Occupancy | Total | Domestic + flushing |
|---|---|---|
| Hostel, nurses' home, boarding school | 135 | 90 + 45 |
| Hotel up to 3 star (per bed) | 180 | 120 + 60 |
| Hotel 4 star and above | 320 | 260 + 60 |
| Hospital up to 100 beds (per bed) | 340 | 230 + 110 |
| Hospital above 100 beds | 450 | 300 + 150 |
| Office, day school, factory with bathrooms, clubhouse, mall staff | 45 | 25 + 20 (factory 30 + 15) |
| Factory without bathrooms | 30 | 20 + 10 |
| Restaurant (per seat) | 70 | 55 + 15 |
| Cinema, hall, mall visitor (per seat/visitor) | 15 | 5 + 10 |
| Hospital OPD | 15 | 10 + 5 |

Population: IS 1172 assumes a family of 5 [STD]. Draft NBC 4.1 gives a per-dwelling table (roughly 4 / 5 / 6 / 7
persons for 1 / 2 / 3 / 4+ bedrooms; the extract was garbled and showed two columns) [NBC-D, check]. Offices about
1 person per 10 m2 [NBC-D]. Visitor allowance 5-15 % by use [ROT, IPA slides S16].

### 1.2 Storage

Draft NBC 4.4.10 [NBC-D, S5]:

| Arrangement | Capacity as share of one day's demand |
|---|---|
| Plotted development, intermittent supply | OHT at least half a day |
| Other buildings | 1.5 days combined underground + overhead |
| Overhead tank only | 33-50 % |
| Underground tank only | 50-150 % |
| Combined | about 67 % underground + 33 % overhead |
| Hydro-pneumatic from underground tank | 200 % |

Tank fittings in the same clause group: cover, overflow, vent, scour; overflow and scour discharge through a 50 mm
air gap; underground tanks sited away from sewers and soakage pits; tanks holding safe and unsafe water must not
share a wall; overflow one size larger than the inlet and led to a visible point; vent/overflow openings screened
(no. 24 mesh or finer) [NBC-D; IPA slides].

Kerala practice [ROT]: one full day overhead because of power cuts, alternate-day KWA supply in many schemes and
dry-season well yield; a sump only where KWA is a source. KMBR Rule 26(12): rainwater and domestic water tanks fully
below ground keep 0.5 m from non-road boundaries [REG, S2].

Tank materials [ROT unless marked]: rotomoulded LLDPE triple-layer tanks (500, 750, 1 000, 1 500, 2 000, 3 000,
5 000 L) are the default overhead tank; RCC or ferro-cement for sumps and rainwater tanks; stainless steel as a
premium option. Draft NBC 4.14.6 warns against galvanised steel in soft, low-pH water: it is "not permitted" at pH
7.2 or below [NBC-D]. Kerala well water is commonly acidic (mean pH 5.4 in a Thiruvananthapuram survey, S19), so GI
pipes and GI tanks are a poor choice on well water.

### 1.3 Fire reserve

IS 1172 only refers out to IS 9668 for fire demand [STD]. KMBR sends buildings above 1 000 m2 or 15 m to the fire
NOC (already in the YAML). No fire tank is expected for a single or two-family house. Static-tank volumes for
apartments and other occupancies were not verified here [UNVERIFIED]; the generator should only raise a flag.

---

## 2. Water sources in Kerala

### 2.1 Open (dug) wells

- Depth to water, May 2019, 1 441 CGWB monitoring wells: 6 % at 0-2 m, 29 % at 2-5 m, 44 % at 5-10 m, 20 % at
  10-20 m, 2 % deeper. Alappuzha has 31 % of wells in the 0-2 m band; minimum 0.31 m in Alappuzha and Ernakulam
  [MAN, S17]. Use these bands as the default water-table prior by district when no site data is given.
- General size range 1-6 m across, 6-15 m deep; laterite often stands unlined; ring wells use precast concrete
  rings [ROT, S23]. Kerala relies on dug wells because the hard rock has few fractures for borewells [S21].
- Rule 75 [REG, S1, S2]: permit from the Secretary; site plan showing everything within 7.5 m; same setback from a
  street as a building; 1.2 m from other boundaries; protective wall at least 1 m high; no pit or septic tank
  within 7.5 m; 2025 amendment adds that a new well is not sited within 7.5 m of an existing well and that a
  well-only permit runs five years.
- Quality: 73 % of household wells in an urban Thiruvananthapuram ward had coliforms; over 77 % had a septic tank
  within 7.5 m; mean pH 5.4 [S19]. Only about one in three "septic tanks" in an Alappuzha survey of nearly 2 000
  households was a real septic tank; the rest were unlined rings or pits [S20]. Iron staining and coastal salinity
  are reported and both improved where roof water was recharged into wells [S18]. Test yearly after the monsoon for
  coliform/E. coli, iron, pH, chloride, TDS, nitrate, hardness [ROT, S23].
- Pumping: a surface monoblock loses prime beyond about 7-8 m suction lift; jet pumps reach roughly 10-25 m;
  openwell submersibles have no suction limit [ROT, S23]. Size the well for its summer low level.

### 2.2 Borewells

Kerala Ground Water (Control and Regulation) Act 2002 governs permits in notified areas (text not read here). A
2023 revised order, as reported, requires a local-body permit and Ground Water Department clearance for drilling,
registration of drilling agencies (one-time fee Rs 60 000, entries on the "Neerarivu" app), and penalties of
Rs 1 lakh for illegal drilling [REG via news, S22]. Domestic exemptions and notified blocks: [UNVERIFIED].

### 2.3 Kerala Water Authority connection

- Process as described on a community wiki [ROT, S24]: application at the section office with sanctioned plan,
  ownership and tax documents, ID, site plan; KWA estimates connection and road-cutting charges; inspection; about
  30 working days. Road-cutting NOC from the local body / PWD / NH where needed.
- Charges under the 1995 order still current in July 2025: domestic connection fee Rs 500, non-domestic Rs 1 000;
  a board proposal would raise these to Rs 1 000 / Rs 3 000 and the application fee to Rs 250; not approved at the
  time of the report [REG via news, S25].
- Tariff from 3 Feb 2023 (about one paisa per litre added) as reported [REG via news, S26]: minimum Rs 72.05 up to
  5 kL/month; 15-20 kL Rs 16.62/kL; 20-25 Rs 17.72; 25-30 Rs 19.92; 30-40 Rs 23.23; 40-50 Rs 25.44; non-domestic
  from Rs 26.54/kL; industrial Rs 54.10/kL; BPL households free up to 15 kL/month. The 5-15 kL slabs were not
  legible in any source read; by the same Rs 10/kL uplift they would be about Rs 14.41 and Rs 15.51 [UNVERIFIED].
- Connection size (15 mm domestic ferrule), meter rules, licensed-plumber requirement: [UNVERIFIED].

### 2.4 Two sources (well + KWA) and backflow

Draft NBC [NBC-D, S5]: cross-connections are prohibited unless an approved backflow device is fitted (cl. 4.5,
4.11, 4.12); where less satisfactory water enters a cistern the air gap is at least twice the inlet bore and not
under 150 mm above the top edge (cl. 4.12.3); safe and unsafe water tanks share no wall (cl. 4.4.7); potable and
flushing supplies get separate storage (cl. 4.4.11); water pipes in a common trench sit at least 300 mm above the
sewer and service pipes enter at 750 mm depth.

Rule for the generator:

```
KWA main -> meter -> sump (float valve, inlet above overflow = air gap) -> pump -> OHT (potable compartment)
well -> pump -> OHT (same tank only through its own top inlet with air gap; never teed into the KWA line)
never: a pipe joining the well delivery line to the KWA service line, with or without a valve
optional: second OHT/compartment for flushing + garden fed by well/rainwater, separate down-take, colour banded
```

---

## 3. Supply piping

### 3.1 Fixture units and probable demand (draft NBC Tables 2 and 3) [NBC-D, S5]

| Fixture (private use) | WSFU | Min. supply pipe mm |
|---|---|---|
| WC, flush tank | 2 | 15 |
| WC, flush valve | 6 | 25/32 |
| Wash basin, standard tap | 1.5 | 15 |
| Shower | 2 | 15 |
| Bathtub | 4 | 15 |
| Ablution (health) faucet / bidet | 1 | 15 |
| Kitchen sink | 2 | 15 |
| Laundry tray / combination fixture | 3 | 15 |
| Clothes washer | 4 | 15 |
| Dishwasher | 1.5 | 15 |
| Hose bib (garden / car-wash tap) | 2.5 | 15 |
| Bathroom group with flush tank | 5 | 20 |
| Bathroom group with flush valve | 8 | 25/32 |

Probable simultaneous demand, flush-tank systems (L/min):

| FU | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 20 | 30 | 40 | 50 | 60 | 80 | 100 | 140 | 200 | 300 | 500 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L/min | 0 | 3.8 | 11.4 | 15.1 | 22.7 | 25.5 | 28.1 | 30.3 | 53.0 | 75.7 | 94.6 | 109.8 | 121.1 | 143.8 | 166.5 | 200.6 | 246.0 | 321.7 | 473.1 |

Flush-valve systems start at 102 L/min for 10 FU, which is why flush valves need 25-32 mm branches and a
0.1 N/mm2 residual and are a poor fit for gravity-fed houses.

Continuous users (garden hose left running, cooling make-up) are added to the probable flow, not converted to
fixture units [NBC-D cl. 4.7.3.2 via S16]. The Hunter method is known to over-predict for single dwellings [ROT].

### 3.2 Pressure, velocity, flow caps [NBC-D, S5]

| Item | Value |
|---|---|
| Minimum residual head at any tap | 0.018 N/mm2 (about 1.8 m) |
| Fixtures needing more (mixers, some showers, appliances) | 0.05 N/mm2 (about 5 m) or data sheet |
| Flush valves | 0.1 N/mm2 (about 10 m) |
| Maximum static pressure before a PRV | 0.42 N/mm2 (about 42 m) |
| Maximum velocity | 2.4 m/s (1.5 m/s hot water in copper) |
| Flow caps at 0.42 N/mm2 | basin, sink, bidet spray 8 L/min; shower 10 L/min; WC 6 L/flush; urinal 3.8 L/flush |
| Pipe friction | Hazen-Williams nomogram (Annex C); allow about 10 % of head for fittings in the worked example |

Rule-of-thumb pressure needs [ROT, S27]: 1 bar per 10 m of head; hand shower about 0.5 bar; rain head 1.0-1.5 bar
at 12-20 L/min; body jets 2.5-3 bar. A top-floor bathroom directly under the tank typically sees 0.1-0.2 bar and a
first-floor bathroom about 0.3 bar, so gravity alone meets the code minimum (0.18 bar) only marginally and never
runs a rain shower or single-lever diverter properly.

### 3.3 Pipe sizing table [CALC]

Capacity of CPVC CTS SDR 11 pipe by velocity, with the fixture units that capacity corresponds to on the flush-tank
curve. Bores are nominal ASTM D2846 values recalled, not read from a source; check against the manufacturer.

| Nominal mm (inch) | Approx. bore mm | L/min at 1.5 m/s | FU at 1.5 m/s | L/min at 2.4 m/s (code max) |
|---|---|---|---|---|
| 15 (1/2) | 12.4 | 10.9 | 2 (one fixture, or WC + health faucet) | 17.4 |
| 20 (3/4) | 18.2 | 23.4 | 5 (one bathroom group) | 37.5 |
| 25 (1) | 23.4 | 38.7 | 13 | 61.9 |
| 32 (1 1/4) | 28.6 | 57.8 | 22 | 92.5 |
| 40 (1 1/2) | 33.8 | 80.8 | 32 | 129.2 |
| 50 (2) | 44.2 | 138.1 | 75 | 220.9 |

Velocity rarely governs a gravity-fed house; friction does. At 23.4 L/min a 20 mm pipe loses about 0.14 m of head
per metre run (Hazen-Williams, C = 150) [CALC], which would use up the whole available head of a top-floor bathroom
in about 12 m. Hence the practice of a 32-40 mm header at the tank and a separate 25 mm down-take per bathroom or
per floor [ROT].

### 3.4 Materials used in Kerala

| Material | Standard | Class / rating | Use | Evidence |
|---|---|---|---|---|
| CPVC (CTS) | IS 15778 pipe, IS 17546 fittings, ASTM D2846 | SDR 11: 28.1 kg/cm2 at 23 C, 7.0 at 82 C; SDR 13.5: 22.5 and 5.6; usable to 93 C with 0.20 derating; expansion about 25 mm per 15 m for a 28 K rise | hot and cold internal supply, default | manufacturer catalogue S28 |
| uPVC pressure | IS 4985 | pressure classes at 27 C; not for hot water | cold external lines, pump delivery, garden | [ROT] S29 |
| uPVC SWR | IS 13592 | Type B for soil and waste, Type A for vent and rainwater | all drainage above ground | [ROT] S29 |
| PPR | IS 15801 | PN 10/16/20 [UNVERIFIED] | heat-fusion hot and cold, concealed | not verified |
| GI | IS 1239 Part 1 | light/medium/heavy | legacy; avoid on acidic well water (see 1.2) | [ROT] S29, [NBC-D] |
| HDPE | IS 4984 | PN classes [UNVERIFIED] | well delivery, buried service | not verified |
| Composite PE-AL-PE | IS 15450 [UNVERIFIED] | — | occasional concealed supply | not verified |

Draft NBC lists HDPE, GI, cast iron, copper, CPVC, uPVC and stainless steel as distribution materials and wants
PVC carrying hot discharge to have at least 3 mm wall [NBC-D].

### 3.5 Hot water

- Storage at 60 C (up to 65 C with soft water); bath use about 41-43 C; public mixers limited to about 40 C; where
  legionella is a concern keep hot water at 50 C or more at every point and cold at 20 C or less [NBC-D, S5].
- Storage: 50-75 L at 60 C for a dwelling with a bath; 25 L at 60 C for a shower or tap point; small electric
  heaters 15-25 L for one or two points; vessel at least 20 % above peak short-time demand [NBC-D cl. 4.14.3].
- Maximum hot draw-off (dead-leg) length: 12 m up to 20 mm bore, 7.5 m for 20-25 mm, 3 m above 25 mm
  [NBC-D Table 5]. Use this to place the solar tank and to decide when a geyser per bathroom is better.
- Hot-water flow caps: sink and basin 5 L/min, spray shower 6.5 L/min [NBC-D Table 4].
- Solar: about 25 L of hot water per person for bathing; 100 LPD for a family of four; a 100 LPD unit needs about
  2 m x 2 m of open roof; smallest units 100 LPD flat plate, 50 LPD evacuated tube; indicative Rs 18 000-25 000 per
  100 LPD excluding piping [MAN, Delhi EE&REM FAQ S30].
- KMBR Rule 78 (2019 text) [REG, S1]: buildings of Groups A1, A2, C, D above 500 m2 that have a hot-water system
  (single-family above 400 m2) need solar-assisted heating of at least 25 L/day for each bathroom and kitchen,
  collectors to IS 12933 with BIS mark, using up to half the roof. Whether the 2025 amendment keeps Rule 78
  unchanged was not confirmed [UNVERIFIED]; the 2025 Rule 77 table is solar PV, already in the YAML.
- Insulate hot pipes and vessels (glass wool, mineral wool or closed-cell elastomeric foam) [NBC-D cl. 4.17.4.2].
- Heat-pump water heaters and instant geysers: no primary source read; treat sizing as vendor data [UNVERIFIED].

### 3.6 Valves and isolation [ROT unless marked]

One full-bore ball valve on each down-take at the terrace; one isolation valve per bathroom on each of hot and
cold at the point of entry; an angle stop at every fixture; isolation valve on the geyser cold feed and the relief
valve piped to a trap [S31]; non-return valve on every pump delivery; a PRV where static pressure can exceed
0.42 N/mm2 [NBC-D]. Draft NBC wants backflow devices at or near each point of use where a hazard exists.

### 3.7 When to add a pressure pump

```
head_at_shower = oht_outlet_level - (ffl_top_floor + 2.10) - friction_to_shower
if head_at_shower < 1.8 m:   FAIL  (below 0.018 N/mm2 residual, draft NBC 3.1.2)
elif head_at_shower < 5 m:   WARN  "hand shower and pillar taps only; raise tank or add booster" (0.05 N/mm2 class)
any rain shower / diverter / body jets / wall-hung concealed cistern with pressure-assist requested
                           -> booster or hydro-pneumatic set regardless (1.0-3 bar needed, ROT S27)
```

Typical booster selections [ROT, S27]: one top-floor shower 0.5 HP, 20-25 m head, 20 L/min; whole house of 3-4
bathrooms a 1-2 HP hydro-pneumatic set at 2.5-3 bar.

---

## 4. Sanitary drainage

### 4.1 Systems [NBC-D cl. 4.5.2.4, S6]

| System | When | Limits |
|---|---|---|
| Single stack | repetitive stacked toilets, tight walls | 100 mm stack minimum, up to 5 floors, at most two toilets per floor; WC within 2.4 m of the stack; other fixtures within 3.5 m; waste branch enters at least 200 mm above the soil branch; vent same size as stack |
| One-pipe, partly or fully ventilated | stacked toilets where distances exceed single-stack limits | 100 mm stack; fully ventilated version needs no gully trap |
| Two-pipe (soil + waste separately, waste through a gully trap) | larger or scattered toilets; where greywater is to be reused | default for Kerala houses with septic tank + separate soak pit |

Rainwater pipes never join soil, waste or vent pipes or a closed drain [NBC-D].

### 4.2 Drainage fixture units and trap sizes (draft NBC Table 18) [NBC-D]

| Fixture (private) | DFU | Min. trap mm |
|---|---|---|
| WC, flush tank | 3 | 80 (outlet 100) |
| WC, flush valve | 4 | 80 |
| Bathroom group, flush tank | 6 | — |
| Wash basin | 1 | 32 |
| Shower | 2 | 50 |
| Bathtub | 3 | 40 |
| Ablution faucet / bidet | 1 | 40 |
| Kitchen sink, laundry sink, dishwasher | 2 each | 40 |
| Clothes washer | 3 | 50 |
| Floor drain | 1 | 50 (floor-trap outlet 75) |

By trap size alone: 32 mm = 1, 40 = 2, 50 = 3, 65 = 4, 80 = 5, 100 = 6 DFU (Table 19).

### 4.3 Capacity of branches, stacks and drains [NBC-D Tables 20-22]

| Pipe mm | Horizontal branch DFU | Stack up to 3 branch intervals | Stack over 3 intervals (total) | Building drain at 1:100 | at 1:50 | at 1:25 |
|---|---|---|---|---|---|---|
| 40 | 3 | 4 | 8 | — | 3 | 3 |
| 50 | 6 | 10 | 24 | — | 21 | 26 |
| 65 | 12 | 20 | 42 | — | 24 | 31 |
| 75 | 20 | 48 | 72 | 36 | 42 | 50 |
| 100 | 160 | 240 | 500 | 180 | 216 | 250 |
| 150 | 620 | 960 | 1 900 | 700 | 840 | 1 000 |

Gradients for self-cleansing at half-full flow (0.75 m/s minimum, 2.4 m/s maximum, Manning n = 0.015):

| Diameter mm | Flattest gradient | Steepest gradient |
|---|---|---|
| 100 | 1 in 57 | 1 in 5.6 |
| 150 | 1 in 100 | 1 in 9.7 |
| 200 | 1 in 145 | 1 in 14 |

Flatter is tolerated only down to 0.61 m/s with flushing. Minimum building drain serving a WC is 75 mm; soil pipe
100 mm minimum and never reduced going up; vertical waste pipes 75 mm minimum; basin/sink/bath wastes 32-50 mm.
Working rule for the generator [ROT, consistent with the table]: 1:40 for pipes up to 75 mm, 1:50 to 1:60 for
100/110 mm, never flatter than 1:57 for 100 mm.

### 4.4 Traps, vents, cleanouts [NBC-D]

- Seal depth: 50 mm for WCs and floor traps; 40 mm for other fixtures on wastes of 75 mm or more; 75 mm (deep
  seal) for fixtures on wastes smaller than 75 mm.
- Every bathroom and toilet gets a floor drain; outlet from the floor trap 75 mm.
- Vents: main vent at least 50 mm; building-drain vent at least 75 mm; branch vent on a waste at least two-thirds
  of the waste and not under 25 mm; on a soil branch at least 32 mm; vent connects 75-450 mm from the trap crown;
  not more than one-third of a vent's developed length horizontal.
- Termination: 1.5 m above eaves, flat roof or parapet, or above any window head within 3 m, with a cowl.
- Cleanouts: same size as the pipe up to 100 mm; at the foot of every stack, at every change of direction over
  45 degrees and where the drain leaves the building.
- Pipe sleeves through walls with 5 mm annular gap; stacks 50 mm clear of the wall; successive branch connections
  on a stack more than 200 mm apart vertically.
- Internal pipe shafts: 1 m2 minimum cross-section with a ground-level access door and ventilation
  (cl. 4.5.3.2.1). This is written for multi-storey buildings; houses normally run stacks on the external wall.
- Grease trap for kitchens: nothing above 60 C to enter; cool hot waste first.

### 4.5 Below-ground drains, chambers [NBC-D cl. 4.5.10]

| Chamber depth | Minimum internal size |
|---|---|
| up to 0.6 m | 600 x 600 mm may be used |
| below 0.9 m | 900 x 800 mm |
| 0.9-2.5 m | 1 200 x 900 mm (or circular 900 mm dia to 1.65 m, 1 200 mm to 2.3 m) |

Minimum chamber depth 800 mm where a gully trap connects; rungs beyond 0.8 m; 500 mm clear opening beyond 0.9 m;
brick walls 200 mm thick to 2.25 m; spacing up to 45 m for pipes to 300 mm; bends and junctions only at chambers;
drop connection where the incoming pipe is more than 600 mm above the invert. Cover over drains 600 mm in gardens,
900 mm under driveways. Pipes under the building only when unavoidable. Trench width = pipe diameter + 300 mm to
1.2 m depth; concrete bedding 100 mm under pipes smaller than 150 mm.
House practice [ROT]: first chamber 450 x 450 or 600 x 450 at the foot of each stack, a gully trap per waste line,
chambers at every change of direction and every 10-15 m.

### 4.6 Sunken slabs and shafts [ROT]

General range 200-450 mm; 200-300 mm for a typical home bathroom; lightweight fill (brick-bat coba, cinder, foam
concrete); waterproof membrane turned up the walls, protective screed, then a 48-72 hour ponding test [S32].
Depth by WC type [ROT, UNVERIFIED by any primary source]:

| WC / arrangement | Sunk depth |
|---|---|
| Indian (squatting) pan with P- or S-trap in the floor | 450-500 mm |
| Floor-mounted European WC, S-trap (floor outlet) | 250-300 mm |
| Wall-hung or P-trap (wall outlet) WC with wall-run wastes | 0-150 mm (only for the floor trap) |
| Kitchen / work area with floor trap | 150-200 mm |

Finished floor fall about 1 in 80 to 1 in 100 to the trap [ROT, S33].

---

## 5. On-site sewage

### 5.1 Septic tank — IS 2470 Part 1 [STD, S7]

Design bases: fixture-unit flow of about 3 L/min for peak discharge; sedimentation plan area 0.92 m2 per 10 L/min
of peak flow at 25 C with 250-300 mm clear depth; digestion 0.033 m3 per head; digested-sludge storage about
0.0002 m3 per head per day between cleanings; 24-48 h detention at average flow.

Recommended sizes, 20 users or fewer (Appendix A Table 5):

| Users | Length m | Breadth m | Liquid depth, yearly cleaning | Liquid depth, two-yearly | Liquid volume (2-yearly) m3 |
|---|---|---|---|---|---|
| 5 | 1.5 | 0.75 | 1.0 | 1.05 | 1.18 |
| 10 | 2.0 | 0.90 | 1.0 | 1.40 | 2.52 |
| 15 | 2.0 | 0.90 | 1.3 | 2.00 | 3.60 |
| 20 | 2.3 | 1.10 | 1.3 | 1.80 | 4.55 |

Larger: Table 6 housing colonies (100 users 7.5 x 2.65, 150 users 10.0 x 3.0, 200 users 12.0 x 3.3, liquid depth
1.0 / 1.24 m); Table 7 hostels (50 users 5.0 x 1.6 x 1.3/1.4; 100 users 5.7 x 2.1 x 1.4/1.7). Above 100 users use
two parallel tanks.

Rules: width at least 750 mm; liquid depth at least 1.0 m; liquid capacity at least 1 000 L; length 2 to 4 times
width; circular tanks at least 1.35 m diameter; freeboard at least 300 mm; tanks over 2 000 L may be two chambers
with the first twice the second, joined by 100-150 mm openings about 300 mm below liquid level; inlet and outlet
T-pipes at least 100 mm, outlet invert 50 mm below inlet invert, outlet limb reaching one-third of the liquid
depth; floor sloped 1:10 to the sludge end, M15 concrete; brick walls 200 mm with 12 mm plaster both faces in 1:3
mortar; access opening 455 x 610 mm or 500 mm diameter per chamber; vent 50 mm with mosquito mesh, 2 m high if the
tank is 20 m or more from buildings, otherwise 2 m above the top of the building; not in swampy or flood-prone
ground; accessible for a suction tanker. Cleaning yearly preferred, two-yearly acceptable for small tanks; clean
when sludge plus scum exceeds half the depth; leave about 25 mm of sludge as seed.
The standard gives no numeric distance from a well for the tank itself.
CPHEEO 2013 agrees on 300 mm freeboard, 1-2 m liquid depth, L:B 2-3:1 and a first compartment about twice the
second, and asks for the vent 2 m above the tallest building within 20 m [MAN, S10].
The table sizes are understood to be for WC waste only [UNVERIFIED]; add capacity if sullage enters the tank.
KMBR Rule 79 (2019): septic tank to IS 2470 for any new building over 100 m2 unless sewered; at least 1.2 m from
plot boundaries; 2025 adds that a wholly underground pit or tank may sit inside the building if one side is open
to 2.4 m height [REG, S1, S2].

### 5.2 Percolation test — IS 2470 Part 2 Appendix A [STD, S8]

1. Hole 100-300 mm wide with vertical sides at the depth of the proposed trench or pit; scratch the sides, remove
   loose soil, add about 50 mm of coarse sand or fine gravel. Test at more than one spot and average.
2. Fill to at least 300 mm over the gravel and leave 24 hours to swell the soil.
3. Adjust to 150 mm of water and read the drop over 30 minutes. If the hole empties, refill to 150 mm and read
   every 30 minutes for 4 hours, using the last reading. In sandy soil where 150 mm disappears in under
   30 minutes, read every 10 minutes for an hour and use the last drop.
4. Percolation rate t = minutes for a 25 mm fall.

### 5.3 Allowable application rate and choice of method [STD, S8]

| t, min per 25 mm | 1 or less | 2 | 3 | 4 | 5 | 10 | 15 | 30 | 45 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| Max. effluent, L/m2/day | 204 | 143 | 118 | 102 | 90 | 65 | 52 | 37 | 33 | 26 |

The table follows q = 204 / sqrt(t) closely [CALC]; the same rule appears as 130 / sqrt(t) with t in minutes per cm
[S11, CPHEEO Eq. 9.1]. Absorption area is the trench bottom for a dispersion trench and the side wall from 150 mm
below the inlet invert to the bottom for a seepage pit. Slower than 30 minutes: no soak pit. Slower than
60 minutes: no soil absorption at all.

| Water table | Porous soil (t up to 60) | Dense / clayey soil (t over 60) |
|---|---|---|
| Within 1.8 m of ground | dispersion trench laid in a raised mound | biological filter or upflow anaerobic filter |
| Deeper than 1.8 m | seepage pit or dispersion trench | biological filter or upflow anaerobic filter |

Where nothing works and effluent must reach an open drain, it is disinfected first. Limestone or fissured rock:
no soil absorption.

- **Seepage (soak) pit:** least plan dimension 0.9 m; at least 1.0 m below the inlet invert; open-jointed lining
  backed by 75 mm of coarse aggregate, mortared above the inlet; unlined pits filled with stone; raised masonry
  ring to keep run-off out.
- **Dispersion trench:** 0.5-1.0 m deep, 0.3-1.0 m wide, 150-250 mm washed gravel bed, open-jointed 75-100 mm
  pipes, each trench at most 30 m, trenches at least 2 m apart, covered with aggregate and about 300 mm of soil
  mounded 150 mm above ground. CPHEEO adds a gradient of about 0.25 % and a distribution box per 3-4 trenches.
- **Siting:** soil absorption at least 18 m from any drinking-water source and at least 6 m from a habitable
  building; keep spare ground to relocate trenches.
- **Biological filter:** media 0.9-1.4 m deep; 1 m3 per head up to 10 persons, 0.8 to 50, 0.6 to 300.
- **Upflow anaerobic filter:** for dense soil, high water table, little land; about 70 % BOD removal; volume
  one-third to one-half of the septic tank (CPHEEO: 0.04-0.05 m3 per head); media 0.6-1.2 m of 20 mm aggregate;
  where there is no drain the outlet should stand 300-450 mm above ground [STD + MAN].

### 5.4 CPHEEO 2013 on-site norms [MAN, S10]

- Soak pits or dispersion trenches only where percolation is faster than 25 min/cm and the water table is at
  least 2 m down; 12-25 min/cm prefer trenches; slower needs filters plus chlorination. Both are described as
  being phased out. Subsoil dispersion at least 20 m from drinking-water sources and 7 m from dwellings.
- Twin leach pits: 9.5 L per person per day hydraulic load; 3-year sludge storage (urban); only the side wall
  below the inlet counts; long-term infiltration 20 L/m2/day in poor soil, 10 in black cotton soil; pit spacing at
  least the effective depth; 300 mm freeboard; 115 mm honeycomb brick or 50 mm perforated rings. For five users
  about 1.05 m diameter x 1.0 m deep each [MAN, MoDWS handbook S12].
- Safe distance from wells for leach pits: 3 m where the pit is dry (water table 2 m or more below the pit
  bottom) and soil is finer than 0.2 mm effective size; 10 m where the pit is wet; coarser soil needs a sealed
  bottom and a 500 mm fine-sand envelope. **A laterite study cited in the manual found 21 m necessary where the
  water table rises to pit level.**
- High water table: raise the pit so the inlet is 0.75 m above peak groundwater, sand envelope, 1 m earth mound.
  Waterlogged ground: pit top 300 mm above flood level with compacted fill 1 m around. Rock: design as
  20 L/m2/day and investigate fissures.
- Foundations: 0.2-1.3 m clear depending on soil and depth; reduce lining openings to 12-15 mm when close.
- Water mains: 3 m lateral clearance, 8 m where the water table rises above the pit bottom.
- Packaged septic tank + anaerobic filter or contact aeration units are listed as acceptable; contact aeration
  targets BOD under 30 mg/L.

### 5.5 Kerala ground conditions and alternatives

| Condition | Why soak pits fail | Options (pick by percolation test) |
|---|---|---|
| Laterite hard-pan (midland) | variable: soft laterite drains well, hard cap or clay beneath does not; pathogen travel can be long (21 m finding above) | dispersion trench in the weathered zone; septic tank + upflow filter; packaged anaerobic/aerobic unit |
| High water table, coastal sand (Alappuzha, coastal Ernakulam/Thrissur/Kollam) | pit bottom in groundwater; wells shallow and close | watertight septic tank + upflow anaerobic filter + mounded trench; bio-digester with reed bed; packaged STP; no leach pits |
| Waterlogged / below sea level (Kuttanad, pokkali tracts) | flooding; no unsaturated soil | raised watertight tank with covers above flood level, anaerobic filter, disinfection before discharge; sealed twin-chamber or eco-san types; bio-digester tanks |
| Small plots (under 5 cents) | cannot get 7.5 m from own or neighbour's well | watertight two-chamber tank + filter, no soak pit; get neighbour wells onto the site plan; KMBR allows tanks 1.2 m from the road boundary on such plots |
| Rock near surface | no percolation | filter + surface disposal to a drain after disinfection, or packaged unit |

DRDO bio-digester: anaerobic inoculum tank; DRDO claims about 99 % pathogen and 90 % organic reduction, no
desludging, limited tolerance of phenyl-type cleaners; built to order by licensees [MAN, S13]. An Indian Standard
(IS 18150) exists for biodigesters but could not be read; household sizes per user are [UNVERIFIED]. The draft NBC
lists packaged STPs, biodigesters and rotomoulded polyethylene septic tanks as recognised options [NBC-D].

Larger buildings [REG, S1, S2]: in-situ liquid waste treatment and reuse for A1 apartments and A2 above 2 000 m2
(2025 text: where not sewered) and for B, C, D, E, F, J (2019 also G1, G2, I) above 5 000 m2. KSPCB circular of
4 Nov 2020: STP above ground or in the cellar, accessible units and sampling points, its own energy meter and
water meter, design criteria attached to consent [REG via summary, S14]. Numeric discharge limits and any KSPCB
well-distance rule were not found [UNVERIFIED].

### 5.6 Required distances — every source gives a different number

| From | To | Distance | Source | Status |
|---|---|---|---|---|
| Septic tank, soak/leach pit, refuse pit, earth closet | existing well used for drinking/domestic water | 7.5 m | KMBR 2019 Rule 75(2)(iv) | **[REG] governing minimum** |
| New well | any existing well | 7.5 m | KMBR 2025 amendment to Rule 75(2) | [REG] |
| Septic tank, soak/leach/refuse pit | plot boundary | 1.2 m | KMBR 2019 Rules 75, 79 | [REG] |
| Well | boundary other than street | 1.2 m | KMBR 2019 Rule 75 | [REG] |
| Well | street boundary | same as building setback | KMBR 2019 Rule 75 | [REG] |
| Below-ground septic tank, leach pit, well, sump, RWH tank on plots under 5 cents | road boundary | 1.2 m | KMBR 2025 Rule 23 proviso | [REG] |
| Below-ground rainwater / domestic water tank | non-road boundary | 0.5 m | KMBR 2025 Rule 26(12) | [REG] |
| Soil absorption system (soak pit, trench) | drinking-water source | 18 m | IS 2470-2 cl. 5.3 | [STD] good practice |
| Soil absorption system | habitable building | 6 m | IS 2470-2 cl. 5.3 | [STD] |
| Subsoil dispersion | drinking-water source / dwelling | 20 m / 7 m | CPHEEO 2013 9.3.4.4 | [MAN] |
| Leach pit, dry, fine soil | well | 3 m | CPHEEO 2013 9.3.3.3.1 | [MAN] |
| Leach pit, wet | well | 10 m | CPHEEO 2013 | [MAN] |
| Leach pit in laterite with rising water table | open well | 21 m | study cited in CPHEEO 2013 | [MAN] |
| Pit toilet | drinking-water source | 10 m | MoDWS handbook 2012 | [MAN] |
| Pit latrine (cold-region clause) | drinking-water source | 18 m | draft NBC 4.5.14 | [NBC-D] |
| Septic tank / soak pit / drain | open well | 15 m "commonly advised" | trade guide | [ROT] |
| Leach pit | building foundation | 0.2-1.3 m | CPHEEO 2013 | [MAN] |
| Leach pit | water main | 3 m (8 m if wet) | CPHEEO 2013 | [MAN] |
| Recharge well bottom | highest water table | 5 m above | draft NBC 4.5.12.4 | [NBC-D] |
| Septic tank vent | — | 2 m above tallest building within 20 m | IS 2470-1, CPHEEO | [STD] |

### 5.7 Greywater

Two-pipe drainage keeps sullage separate, and the draft NBC allows treated sullage for gardening, cooling towers or
flushing provided there is no connection to potable supply [NBC-D]. For a house: kitchen waste through a grease
trap; bath and laundry water to a planted gravel bed or to the soak pit / trench. Greywater is roughly 80 % of the
90 L domestic share [ROT], i.e. about 72 L per head per day against 45 L of black water.

---

## 6. Storm and rainwater

### 6.1 Rainfall

No Kerala intensity-duration-frequency table from IMD was obtained. Evidence found: a Kochi cloudburst on 28 May
(reported in a July 2024 article) exceeded 100 mm in an hour; generic drain designs often assume only 12-20 mm/h [S15]; the draft NBC sets 50 mm/h as
a floor for public storm drains and uses a 25-year mean [NBC-D]. Annual rainfall around 3 000 mm [UNVERIFIED].
Recommended generator default [ROT]: 150 mm/h for roofs, gutters and balcony outlets (short duration, no storage
on a roof), 100 mm/h for site drains, with at least two outlets per roof so one blockage does not pond the slab.

### 6.2 Roof drainage [NBC-D, S6]

Roof area in m2 served by one vertical rainwater pipe (cast-iron basis):

| Pipe mm | 50 mm/h | 75 | 100 | 125 | 150 | 200 |
|---|---|---|---|---|---|---|
| 50 | 29.7 | 19.8 | 14.9 | 11.9 | 9.9 | 7.4 |
| 65 | 57.2 | 38.2 | 28.6 | 22.9 | 19.1 | 14.3 |
| 75 | 81.8 | 54.6 | 40.9 | 32.7 | 27.3 | 20.5 |
| 100 | 168.0 | 112.0 | 84.0 | 67.2 | 56.0 | 42.0 |
| 125 | 293.5 | 195.7 | 146.7 | 117.4 | 97.8 | 73.4 |
| 150 | 463.0 | 308.6 | 231.5 | 185.2 | 154.3 | 115.7 |

The draft allows scaling by roughness (about 1.44 for PVC); keep the cast-iron figures as a margin for leaf
blockage. Flat-roof falls 1:150 to 1:133 for smooth finishes, 1:100 for rough tile, steeper for gravel. Outlet
strainer area 1.5-2 times the pipe. Site run-off Q (m3/h) = 10 C i A with A in hectares; C = 0.9 roof, 0.8 paving,
0.3 bare ground, 0.15 lawn. Rainwater pipes discharge to an open drain or, where none lies within 30 m, to a gully
trap with screen and silt catcher. KMBR Rule 26(8): at least half the open space unpaved or permeable [REG].

Gutters for sloping tile roofs [CALC, Manning, n = 0.011, flowing 70 % full]: a 150 mm half-round PVC gutter at
1:200 carries about 4.4 L/s, i.e. about 105 m2 of roof plan area at 150 mm/h; a 125 mm gutter about 2.7 L/s
(65 m2). Flow per m2 of roof plan = i / 3600 L/s (0.042 L/s at 150 mm/h). Outlets at no more than about 9-12 m
[ROT]. Kerala tile roofs are often left without gutters over deep eaves; then a plinth-protection apron and a
perimeter drain take the drip line [ROT].

### 6.3 Rainwater harvesting — the rule [REG]

KMBR 2019 Rule 76 as read [S1]:

- Recharge: gutters, down pipe, filter and a recharge well, pond or percolation pit; an existing open well or
  pond on the plot can be the recharge component; the filter is mandatory only when roof water goes straight into
  a well or pond; recharge need not be insisted on in waterlogged ground or over impermeable subsoil.
- Storage: gutters, down pipe with first-flush pipe, filter, tank with draw-off and overflow, for all new
  buildings except hazardous occupancy and huts, at a capacity per m2 of covered area:

| Group | A1 | A2 | B | C | D | E | F | G1 | G2 | J |
|---|---|---|---|---|---|---|---|---|---|---|
| L per m2 | 25 | 25 | 50 | 50 | 50 | 50 | 25 | 50 | 50 | 25 |

- Also one tree per 450 m2 of plot for non-single-family plots above 450 m2.

2025 amendment (S.R.O. 1240/2025) as read [S2]: roof-top harvesting applies on terrain not steeper than 20 degrees;
workable storage is required for **new buildings above 300 m2 built-up in all occupancies other than Group H**,
unless a master plan says otherwise. The capacity table itself did not appear in the amendment text, which
suggests the 2019 figures stand; confirm in a consolidated copy. The repo YAML already carries the 300 m2
trigger and 20-degree note.

Worked check: a 350 m2 A1 house needs 350 x 25 = 8 750 L. Whether "covered area" means roof plan or total built-up
area should be settled with the local body; use built-up area for a safe estimate.

### 6.4 Sizing storage beyond the rule

| Method | Formula | Note |
|---|---|---|
| Statutory | rate x area | minimum where triggered |
| Supply side | yield = roof area x rain x 0.8 | draft NBC Table 24: 100 m2 x 100 mm = 8 m3 [NBC-D] |
| Demand side | people x litres per day x dry days | drinking + cooking only is about 10 L per head [ROT]; Kerala dry spell December to May |
| Recommended | min(supply in the wettest month, demand-side volume), not less than statutory | [ROT] |

A 150 m2 roof at 3 000 mm a year yields about 360 m3 [CALC], far more than any tank; the binding limit is the
length of the dry season, which is why Kerala practice pairs a modest tank with well recharge.

### 6.5 First flush, filter, recharge

- Divert the first rain after a dry spell; keep about 1 mg/L residual chlorine in stored drinking water [NBC-D].
  First-flush volume of 1-2 L per m2 of roof and three-layer filters (gravel, coarse sand, charcoal, each about
  150-300 mm, mesh on top) are common practice but were not confirmed from IS 15797 [UNVERIFIED].
- Mazhapolima (Thrissur): roof water through a sand-and-gravel filter straight into the household open well, or
  into pits beside it. About Rs 4 000-8 000 per house of 1 000-1 200 sq ft, filter upkeep up to Rs 2 000 a year;
  around 4.5 lakh open wells in the district supply about 70 % of drinking water; surveys reported better dry-
  season availability, lower salinity near the coast and less iron staining; the method is CWRDM's; funded through
  IWMP (Rs 7 000 per unit), MGNREGS and local bodies [S18, S21, S34].
- Draft NBC recharge structures: 1 x 1 x 2 m recharge well with pebble bed in a storm drain; borewell recharge pit
  about 1 m diameter x 6 m deep with perforated rings; bottom of a recharge well at least 5 m above the highest
  water table; silt trap at the inlet; no sewage or oily water [NBC-D]. The 5 m rule rules out deep pits across
  much of coastal and lowland Kerala, where the open well itself (or a shallow pit 1-2 m deep in the unsaturated
  zone) is the practical recharge point.
- Overflow from tank and pit to the roadside drain or a garden swale, never to the septic system.
- Keep recharge pits clear of foundations and of the septic/soak-pit area; a numeric separation was not found in
  a primary source — use the same 7.5 m as wells from any pit and 3 m from foundations [ROT, UNVERIFIED].

---

## 7. Fixture and bathroom planning

### 7.1 Room sizes and clearances

| Item | Value | Source |
|---|---|---|
| Bathroom with shower | 1.5 m2, no side under 1.1 m | [REG] KMBR Rule 34(1) |
| Latrine | 1.1 m2, one side at least 1.0 m | [REG] |
| Combined bath + WC | 2.2 m2, one side at least 1.1 m | [REG] |
| Height of bathroom/latrine | 2.1 m | [REG] |
| WC, basin, bidet, urinal: centre to side wall or obstruction | 380 mm minimum | [NBC-D] cl. 4.5.1.3 |
| Centre to centre of adjacent fixtures | 760 mm | [NBC-D] |
| Clear space in front of WC / basin | 530 mm | [NBC-D] |
| WC compartment | 760 x 1 520 mm floor-mounted, 760 x 1 420 mm wall-hung | [NBC-D] |
| Shower compartment | 800 x 800 mm clear, 1 800 mm high | UIPC-I via IPA slides S35 |
| Comfortable values | WC centre 450 mm from wall, 600 mm in front; basin 600 wide, 700 in front; shower 900 x 900; door leaf 750 | [ROT] S33 |
| Accessible WC seat height | 450 mm (480-500 comfort height) | S35, [ROT] |

### 7.2 Mounting heights above finished floor (mm) [ROT, S31, S33 — confirm against each product cut-sheet]

| Point | Height | Range | Notes |
|---|---|---|---|
| Basin rim / counter | 820 | 800-850 | |
| Basin hot and cold inlets (angle stops) | 550 | 500-600 | 100-150 apart, hot on the left |
| Basin waste (wall outlet for bottle trap) | 480 | 450-520 | 40 mm |
| WC cistern inlet, floor-mounted WC | 200 | 150-250 | 150 to one side of the pan centreline |
| Concealed cistern feed / flush plate | 250 / 1 050 | plate 1 000-1 150 | |
| Health faucet angle stop | 300 | 200-350 | 200-300 from the pan on the flush-handle side; hook at about 600-700 [UNVERIFIED] |
| Shower mixer / diverter body | 1 050 / 1 100 | 1 000-1 200 | hot left, cold right, 150 centres |
| Overhead shower arm outlet | 2 100 | 2 000-2 150 | |
| Hand-shower elbow | 1 200 | 1 150-1 300 | |
| Bath spout | 150-200 above tub rim | | |
| Geyser inlet/outlet nipples | 1 950 | 1 800-2 050 | unit body above 2 100; outside the shower spray; relief drain to trap |
| Washing-machine tap | 900 | 800-1 000 | |
| Washing-machine drain standpipe | 600-900 [UNVERIFIED] | | or 50 mm floor waste |
| Kitchen sink rim | 850 [UNVERIFIED] | 820-900 | sink taps about 1 000-1 100; angle stops 500-550 |
| Water purifier point | 1 200-1 400 above floor [UNVERIFIED] | | 15 mm cold with stop valve, socket beside, drain to sink waste |
| Garden / car-wash bib tap | 450-600 [UNVERIFIED] | | hose-bib, backflow-protected |
| Floor trap grating | 0 at the low point | | never at the door |

### 7.3 Zoning rules [ROT unless marked]

1. Order from the door: basin (dry) -> WC -> shower (wet, farthest). Door opening must not hit a fixture.
2. WC on the wall carrying the soil stack and within 2.4 m of it; other fixtures within 3.5 m [NBC-D single
   stack limits]; prefer the WC on an external wall for a short, straight soil branch.
3. Floor trap inside the shower zone at the lowest point, away from the door; floor falls 1:80-1:100 to it; shower
   area dropped 20-25 mm or kerbed; one more trap near the basin/WC in bathrooms longer than about 2.4 m.
4. Window or exhaust on the external wall above the wet zone; KMBR Rule 34 sizes are minima only.
5. Geyser on the wall shared with the shower mixer but outside the spray; hot run within the dead-leg limits of 3.5.
6. Stack toilets vertically; no WC over kitchen, dining or pooja; no soil stack in a bedroom wall (already in the
   role brief).
7. Kitchen: sink on an external wall, 40 mm waste to a grease trap then gully trap; dishwasher and purifier beside
   the sink sharing its waste; work area with second sink and washing machine sharing one 75 mm waste stack and a
   floor trap.
8. Outdoor: one bib tap at the front (car wash/garden) and one at the rear, fed from the non-potable line where
   two lines exist.

---

## 8. Household solid and organic waste

- KMBR Rule 79 [REG]: new residential buildings above 300 m2 need a system for biodegradable waste (2019 text
  names biogas or similar; 2025 text says suitable systems) unless an organised collection system exists; wedding
  halls need solid and liquid waste arrangements.
- Quantities [NBC-D, Part 9 Section 3, S36]: residential refuse 0.3-0.6 kg per head per day, about 40 % organic;
  density 300-500 kg/m3; vermicompost needs about 0.1 m2 per person; manual pit composting takes 4-6 months.
- Kerala government committee package, 2012 [MAN, S37]: household biogas units of 0.5 and 1 m3; pipe compost of
  two 200 mm x 1.0 m pipes for 4-5 people; pot composting (two pots about 50 cm high, 35 cm across) for 1-2 kg a
  day; three-pot bio-digester for about 2 kg a day; 50 L kitchen bin lasting a family of five 25-30 days; bio-bins
  of about 35 kg rotated three-monthly; pit compost 1.0 x 0.6 x 1.0 m; "mose pit" 0.6 m diameter x 1 m deep with
  depth capped at 1 m; ring compost approved without dimensions. Subsidy then: 75 % of cost, capped at Rs 5 000
  for biogas and Rs 500 for composting. Current Suchitwa Mission rates were not obtained [UNVERIFIED].
- Biogas yield: about 1 m3 a day from five users plus two cattle; human waste alone is far too little for cooking
  [MAN, S12].
- Generator rule: for A1 above 300 m2 add a site feature `biowaste_unit` (1 m3 biogas plant, about 1.5 m diameter
  footprint, or twin ring compost) in the rear yard near the kitchen, 1.2 m from boundaries and 7.5 m from wells
  by analogy with refuse pits under Rule 75.

---

## 9. Testing and commissioning

| Test | Requirement | Source |
|---|---|---|
| Water mains after laying | the greater of 0.5 N/mm2 or twice working pressure, held 5 minutes without measurable loss, in sections | [NBC-D] cl. 4.15.2 |
| Hot-water system | same pressure, held 30 minutes; then check outlet temperatures | [NBC-D] cl. 4.15.4 |
| Service pipes and cisterns | watertight at working pressure with taps shut | [NBC-D] |
| Disinfection | 50 ppm chlorine (150 g bleaching powder per 1 000 L) held 3 hours, then flush; before first use and after major repairs; clean tanks yearly | [NBC-D] cl. 4.16 |
| Drains, smoke test | 25 mm water gauge held 15 minutes with traps sealed | [NBC-D] cl. 4.10.2 |
| Drains, water test | 1.5 m head at the top of the section; loss not over 2 L per cm of diameter per km in 10 minutes | [NBC-D] |
| Ball test | ball 13 mm smaller than the bore rolls through | [NBC-D] |
| Mirror test | full circle of light for line and obstruction | [NBC-D] |
| Wet-area waterproofing | pond 48-72 hours before filling and tiling | [ROT] S32 |
| CPVC concealed lines | manufacturers commonly ask for 1.5x working pressure for 24 h before plastering | [UNVERIFIED] |
| Septic tank | fill with water and watch the level for 24 h before backfilling | [ROT, UNVERIFIED] |
| Terrace | pond 48 h after waterproofing, all outlets plugged | [ROT, UNVERIFIED] |

---

## 10. Cost units and benchmarks

No Kerala-specific 2025-2026 schedule was reachable (the Kochi price page failed; Kerala PWD/DSR not read). The
figures below are national trade-guide ranges dated 2026 and the repo's own placeholders. Treat all as [ROT].

| Item | Unit | Benchmark | Source | Repo `kerala_rates.csv` |
|---|---|---|---|---|
| Internal plumbing rough-in per bathroom (no sanitaryware) | no. | budget 15 000-24 000; standard 28 000-42 000; luxury 55 000-1 00 000+ | S38 (mid-2026) | P02 38 000 — inside the standard band |
| Same, second source | no. | 22 000-38 000 | S39 (2026) | |
| Supply point, labour only | point | 550-1 800 (S38); 360-800 (S39) | | not itemised |
| Supply point all-in, CPVC | point | 900-3 200 | S38 | |
| Drain point all-in, uPVC | point | 700-2 600 | S38 | |
| New soil/waste/vent stack | stack | 6 000-18 000 | S38 | |
| CPVC 15 mm / 20-25 mm | m | 70-130 / 120-230 | S38 | |
| uPVC SWR 75-110 mm | m | 230-520 | S38 | |
| Kitchen sink point / utility wash / purifier line | no. | 4 000-7 000 / 3 000-6 000 / 1 500-3 000 | S39 | P03 22 000 (includes sink) |
| Whole house, 2-3 BHK, excluding premium fittings | LS | 75 000-1 50 000+ | S39 | |
| Septic tank with soak pit, RCC | LS | 50 000-70 000 (1 BHK) to 1 00 000-1 40 000 (4 BHK); 3 BHK 75 000-1 10 000; add 10-15 % for rock or high water table | S40 (2026) | P07 1 45 000 — at the top of the range |
| Overhead / underground tank installed | LS | 10 000-18 000 | S39 | P04 Rs 12/L, P05 Rs 22/L |
| Pump: monoblock / jet / openwell submersible | no. | 4 000-12 000 / 8 000-20 000 / 12 000-40 000 (pump only) | S23 | P06 28 000 incl. controls |
| Booster for one bathroom / hydro-pneumatic whole house | no. | 4 500-20 000 / 40 000-2 50 000 | S27 | missing |
| Solar water heater | 100 LPD | 18 000-25 000 excluding piping (older MNRE-era figure) | S30 | P11 Rs 320/L = 32 000 per 100 L |
| Well recharge unit | no. | 4 000-8 000 | S18, S34 | P10 35 000 (pit) |
| KWA domestic connection fee | no. | Rs 500 now; Rs 1 000 proposed; plus estimate and road cutting | S25 | missing |

---

## 11. Proposed changes to the repo

All constants below go into a new `rules/plumbing.yaml` (or a `plumbing:` block) with `source` and `conf` on each,
so `mep.py` holds no magic numbers. Every output line in `plumbing_design_basis.md` should carry its label
(code / draft code / rule of thumb).

### 11.1 Demand, storage, pump

```yaml
demand:
  lpcd: {A1: 135, hostel: 135, hotel: 180, office: 45, day_school: 45, restaurant_seat: 70}   # IS 1172 / draft NBC T1
  flushing_lpcd_A1: 45          # IS 1172 4.1.1
  persons_per_dwelling: {1: 4, 2: 5, 3: 6, 4: 7}   # draft NBC 4.1 - verify; else project.occupants
storage_days:                   # share of one day's demand
  well_only:   {oht: 1.0, sump: 0.0}     # ROT; code minimum for OHT is 0.5 (draft NBC 4.4.10)
  kwa_only:    {oht: 0.5, sump: 1.0}     # combined 1.5 days, draft NBC
  kwa_and_well:{oht: 1.0, sump: 1.0}     # ROT
  code_min:    {oht: 0.5}
tank_sizes_l: [500, 750, 1000, 1500, 2000, 3000, 5000]
```

```python
def water_demand(plan):
    n = plan.project.occupants or sum(persons_per_dwelling[bedrooms(u)] for u in units)
    daily = n * lpcd[occupancy]
    src = plan.services.get("water_source", "well_only")       # new plan field
    oht  = round_up(daily * storage_days[src].oht, tank_sizes_l)
    sump = round_up(daily * storage_days[src].sump, tank_sizes_l) if storage_days[src].sump else 0
    notes: OHT weight = oht kg + tank -> pass to structural as a point/area load on the stair-room slab
    return daily, oht, sump

def pump(oht_l, static_lift_m, run_m, suction_depth_summer_m):
    q_lpm = oht_l / 30                       # fill the tank in about 30 min (ROT)
    head  = static_lift_m + hazen_williams(q_lpm, dia=25, L=run_m*1.25) + 2.0
    kw    = 9.81 * (q_lpm/60000) * head / 0.40          # 40 % wire-to-water for small monoblocks (ROT)
    hp    = next(h for h in (0.5, 1.0, 1.5, 2.0) if h*0.746 >= kw*1.15)
    kind  = "monoblock" if suction_depth_summer_m <= 6.5 else "openwell submersible / jet"   # 7-8 m suction limit, S23
    return q_lpm, head, hp, kind

def hazen_williams(q_lpm, dia_mm, L, C=150):             # head loss in m
    q = q_lpm / 60000; d = dia_mm / 1000
    return 10.67 * L * q**1.852 / (C**1.852 * d**4.87)
```

Replace the current `top["elevation"] < 5` test with the function above and add the pressure check of 3.7.

### 11.2 Fixture-unit supply sizing

```python
WSFU = {"wc":2, "basin":1.5, "shower":2, "bath":4, "health_faucet":1, "sink":2, "washing_machine":4,
        "dishwasher":1.5, "bib_tap":2.5, "laundry_sink":3}                 # draft NBC Table 2, private
HUNTER_TANK = [(1,0),(2,3.8),(3,11.4),(4,15.1),(5,22.7),(6,25.5),(8,28.1),(10,30.3),(20,53.0),(30,75.7),
               (40,94.6),(50,109.8),(60,121.1),(80,143.8),(100,166.5),(140,200.6),(200,246.0),(300,321.7),(500,473.1)]
BORE = {15:12.4, 20:18.2, 25:23.4, 32:28.6, 40:33.8, 50:44.2}             # CPVC SDR 11 nominal - verify

def demand_lpm(fu): return interp(HUNTER_TANK, fu)

def size_pipe(fu, run_m, head_available_m, residual_m=1.8, vmax=1.5):
    q = demand_lpm(fu)
    for d, bore in BORE.items():
        v  = (q/60000) / (3.1416 * (bore/1000)**2 / 4)
        hf = hazen_williams(q, bore, run_m * 1.25)                         # +25 % for fittings
        if v <= vmax and hf <= head_available_m - residual_m:
            return d, q, v, hf
    return "booster required", q, None, None

# walk the tree: fixture -> bathroom branch -> down-take -> header at OHT, summing FU at each node
# minimum sizes: fixture tail 15, bathroom group branch 20, down-take 25, tank header 32
# output a pipe schedule (node, FU, L/min, dia, velocity, head left) into mep.json and the design basis
```

Routing change: one down-take per bathroom stack (or per floor) from a terrace header instead of a single line
from the tank to each room centroid; hot line parallel from solar tank/geyser; isolation valve symbol at each
bathroom entry.

### 11.3 Drainage sizing and slopes

```python
DFU  = {"wc":3, "basin":1, "shower":2, "bath":3, "health_faucet":0, "sink":2, "washing_machine":3,
        "dishwasher":2, "floor_trap":1, "laundry_sink":2}                  # draft NBC Table 18
TRAP = {"wc":100, "basin":32, "shower":50, "sink":40, "washing_machine":50, "floor_trap":75, "bath":40}
BRANCH_MAX = {40:3, 50:6, 65:12, 75:20, 100:160}                           # Table 20
STACK_MAX  = {50:10, 75:48, 100:240}                                       # up to 3 branch intervals
DRAIN_MAX  = {75:{100:36, 50:42}, 100:{100:180, 50:216}, 150:{100:700, 50:840}}   # Table 21, key = 1 in N
SLOPE = {32:40, 40:40, 50:40, 75:40, 100:50, 110:50, 150:80}               # 1 in N; ROT within Table 22 limits
MIN_SLOPE = {100:57, 150:100, 200:145}                                     # flattest allowed
SEAL = {"wc":50, "floor_trap":50, "other_on_75_plus":40, "other_below_75":75}

rules:
  soil stack 110 mm uPVC SWR Type B, never reduced; waste stack 75 mm; vent 50 mm min (same as stack if single stack)
  vent terminal = max(roof/parapet level + 1.5 m, window head within 3 m)            # replaces 0.6 m
  WC to stack <= 2.4 m, other fixtures <= 3.5 m, else add anti-siphon vent or move stack
  ground-floor fixtures connect directly to the first chamber, not to the stack
  chamber at foot of each stack, at every bend/junction, at <= 15 m (ROT) and never > 45 m (code)
  chamber size by depth: <=0.6 -> 0.6x0.6 (house first chamber 0.45x0.45 ROT); <0.9 -> 0.9x0.8; else 1.2x0.9
  invert_out[i] = invert_in[i] + run * (1/SLOPE[dia]); start invert 0.45 m below FGL (ROT); cover 0.6 garden / 0.9 drive
  FAIL if invert at septic inlet is deeper than tank inlet allows, or if the available fall < run/57
  kitchen waste -> grease trap -> gully trap -> chamber; rainwater never into this system
```

Emit `drain_schedule` (chamber id, x, y, cover level, invert level, depth, size) and draw chambers on the site SVG
instead of the present dog-leg polyline.

### 11.4 Septic tank

```python
IS2470_T5 = {5:(1.5,0.75,1.00,1.05), 10:(2.0,0.90,1.00,1.40), 15:(2.0,0.90,1.30,2.00), 20:(2.3,1.10,1.30,1.80)}
#            users: (L, B, liquid depth yearly, liquid depth two-yearly)   IS 2470 (Part 1) App. A Table 5

def septic_tank(users, interval_years=2, greywater_in=False):
    u = max(users, 5)
    if u <= 20:
        L, B, d1, d2 = IS2470_T5[min(k for k in IS2470_T5 if k >= u)]
        d = d2 if interval_years >= 2 else d1
    else:                                           # first-principles, flag "engineer to design; see Tables 6/7"
        peak_lpm = 0.7 * 3 * fixture_units           # IS 2470-1 Table 2 basis: 3 L/min per FU, 70 % simultaneous
        v = 0.92*(peak_lpm/10)*0.30 + 0.033*u + 0.0002*365*interval_years*u     # m3
        d = 1.3; B = max(0.75, (v/(3*d))**0.5); L = 3*B
    vol = L*B*d
    assert B >= 0.75 and d >= 1.0 and vol >= 1.0 and 2 <= L/B <= 4
    if greywater_in: flag("Table sizes assume WC waste only - enlarge or keep sullage out")
    return dict(L=L, B=B, liquid_depth=d, freeboard=0.30, total_depth=d+0.30, volume_m3=vol,
                chambers=2 if vol > 2.0 else 1, first_chamber_share=2/3,
                inlet_outlet_dia=100, outlet_drop=0.05, vent_dia=50,
                vent_height="2 m above the building if within 20 m", desludge_years=interval_years,
                access="455x610 mm or 500 dia per chamber; tanker access within hose reach")
```

Cross-check of the formula against the table [CALC]: 10 users, two-yearly gives about 2.2 m3 against 2.52 m3
tabulated; 20 users about 4.3 against 4.55. Drop the unverified 50-user row.

### 11.5 Effluent disposal and alternatives

```python
def app_rate(t):                       # IS 2470 (Part 2) Table 2; t = minutes per 25 mm
    return interp([(1,204),(2,143),(3,118),(4,102),(5,90),(10,65),(15,52),(30,37),(45,33),(60,26)], max(t,1))

def effluent_lpd(users, greywater_to_same_pit):
    return users * (45 + (72 if greywater_to_same_pit else 0))       # 45 flushing (IS 1172); 0.8 x 90 sullage (ROT)

def soak_pit(q_lpd, t, dia=1.2):
    area  = q_lpd / app_rate(t)                       # side wall only
    depth = area / (3.1416*dia)                       # below inlet invert + 0.15
    while depth > 3.0 and dia < 2.4: dia += 0.3; depth = area/(3.1416*dia)
    return dict(dia=max(dia,0.9), eff_depth=max(depth,1.0), total_depth=depth+0.15+inlet_invert, n=ceil(depth/3.0))

def dispersion_trench(q_lpd, t, width=0.9):
    length = q_lpd / app_rate(t) / width
    n = ceil(length/30); return dict(n=n, each_length=length/n, width=width, depth=0.75, spacing=2.0, pipe=100)

def choose_disposal(site):             # site.soil: percolation_min, water_table_depth_m, flood_prone, rock_depth_m
    t, wt = site.percolation_min, site.water_table_depth_m
    if t is None or wt is None:  return "ASSUME + FLAG: percolation test and summer/monsoon water table needed"
    if site.flood_prone or wt < 0.6:            return "raised watertight tank + upflow anaerobic filter + disinfection, or packaged STP / bio-digester"
    if t > 60:                                  return "biological or upflow anaerobic filter (no soil absorption)"
    if wt < 1.8:                                return "dispersion trench in raised mound" if area_ok else "upflow anaerobic filter / packaged unit"
    if t > 30:                                  return "dispersion trench (soak pit not permitted above 30 min)"
    if pit_bottom_level > wt - 2.0:             return "dispersion trench (keep 2 m unsaturated, CPHEEO)"
    return "soak pit"
```

Example [CALC]: five users, t = 15 min. Black water only: 225 L/day, 4.3 m2, a 1.2 m pit 1.15 m effective depth.
With greywater: 585 L/day, 11.3 m2, a 1.5 m pit 2.4 m effective depth. The present fixed text
"1.2-1.5 m dia x 2.0 m deep" is right only for the second case in moderate soil.

Add to `plan.json` schema: `site.soil = {type, percolation_min, water_table_depth_m, flood_prone, rock_depth_m}`
with district defaults (Alappuzha / Kuttanad taluks: water table 1 m, flood_prone true) and a design-basis line
whenever defaults are used.

### 11.6 Rainwater and roof drains

```python
RWP_AREA = {75:{100:40.9,150:27.3}, 100:{100:84.0,150:56.0}, 150:{100:231.5,150:154.3}}   # draft NBC Table 23
def roof_drains(roof_area, dia=100, i=150):
    return max(2, ceil(roof_area / RWP_AREA[dia][i]))            # 110 mm uPVC pipe = 100 mm nominal
def gutter_ok(plan_area, i=150, dia=150, slope=200):            # Manning half-round, 70 % full
    need = plan_area * i / 3600;  cap = {125:2.7, 150:4.4}[dia] * (200/slope)**0.5;  return need <= cap
def rwh_storage(built_up, group, slope_deg):
    rate = {"A1":25,"A2":25,"B":50,"C":50,"D":50,"E":50,"F":25,"G1":50,"G2":50,"J":25}.get(group, 0)
    required = built_up > 300 and group != "H" and slope_deg <= 20        # 2025 amendment
    return dict(required=required, litres=rate*built_up if required else 0,
                recommended=min(roof_area*0.8*monthly_peak_mm, occupants*10*150))   # drinking/cooking over 150 dry days, ROT
def recharge(site):
    if site.flood_prone or (site.water_table_depth_m or 9) < 2: return "not insisted on (Rule 76); overflow to drain"
    if has_well: return "filter + pipe to open well (Mazhapolima); first flush diverted"
    return "percolation pit about 1.2 x 1.2 x 1.5-2 m with graded fill, bottom above water table"   # ROT
```

Terrace: fall 1:100-1:150 to outlets, an outlet within about 12 m of any point [ROT], 75 mm minimum balcony
outlets, overflow spouts through the parapet 50 mm above the finished terrace. Site: sum run-off with
Q = 10 C i A and size an open drain to the road drain; check Rule 26(8) permeable share.

Fix the YAML: `F: 25`, add `J: 25`, set `H: 0` (exempt), `I: 0` (hazardous exempt in 2019 text), add
`first_flush: true`, `filter_required_if_direct_to_well: true`.

### 11.7 Fixture placement, heights, 3D

Replace the single-wall, equal-spacing placement with a zoned solver:

```python
HEIGHT = {"basin":0.82, "basin_inlet":0.55, "basin_waste":0.48, "wc_seat":0.40, "wc_inlet":0.20,
          "health_faucet":0.30, "shower_mixer":1.05, "shower_head":2.10, "hand_shower":1.20, "geyser":1.95,
          "washing_machine_tap":0.90, "sink":0.85, "sink_tap":1.05, "purifier":1.30, "bib_tap":0.50,
          "floor_trap":0.0, "flush_plate":1.05}                           # ROT, S31/S33
FOOTPRINT = {"wc":(0.38,0.70), "basin":(0.55,0.45), "shower":(0.90,0.90), "indian_wc":(0.45,0.60),
             "sink":(1.00,0.50), "washing_machine":(0.60,0.60)}           # w x d, ROT
CLEAR = {"side_min":0.38, "side_pref":0.45, "front_min":0.53, "front_pref":0.60, "c_to_c":0.76}   # draft NBC 4.5.1.3

place(toilet):
  stack_wall = external wall (prefer the one shared with / above another wet room)
  shower  -> corner farthest from the door on stack_wall, 0.9 x 0.9
  wc      -> on stack_wall, centre >= 0.45 from side wall and from the shower edge, <= 2.4 m from the stack, not facing the door if avoidable
  basin   -> nearest the door, on a side wall, 0.53-0.70 clear in front, not behind the door swing
  floor_trap -> in the shower zone 0.3 m in from both walls; second trap if room length > 2.4 m
  geyser  -> stack_wall or adjacent wall, z = 1.95, >= 0.6 m horizontally from the shower head
  reject and report if KMBR Rule 34 sizes fail (bath 1.5 m2 / 1.1 m; WC 1.1 m2 / 1.0 m; combined 2.2 m2 / 1.1 m; height 2.1 m)
3D: emit one supply stub per point at HEIGHT[...], one waste stub at trap level, floor falls as a tilted plane to the trap
```

### 11.8 Shafts and sunken slabs

```python
for each wet room above ground level:
    wc_type = room.get("wc_type", "ewc_floor")                    # new optional plan field
    depth = {"indian":0.45, "ewc_floor":0.30, "ewc_wall":0.15, "kitchen":0.15, "utility":0.15}[wc_type]   # ROT
    sunken.append({room, level, polygon: room polygon inset to wall faces, depth, fill: "lightweight",
                   load_kN_m2: depth*10})                          # about 10 kN/m3 for light fill - indicative
    flag if the room below is kitchen / dining / pooja / bedroom (habitable under a toilet)
stacks: external on the wet-room wall, boxed; group back-to-back toilets on one soil + one waste + one vent
internal shaft only if no external wall: >= 1.0 m2 with access door (draft NBC) for multi-storey; house minimum 0.6 x 0.45 clear with access panel (ROT)
write `06_mep/plumbing/structural_requests.json` (sunken slabs, slab openings 150 mm sleeves, OHT load) for the structural role
```

### 11.9 Site-feature distance checks

| Check | Threshold | Severity | Governing source |
|---|---|---|---|
| septic_tank / soak_pit / leach_pit / refuse or compost pit to any well (own or neighbour, if on plan) | < 7.5 m | FAIL | KMBR 2019 Rule 75(2)(iv) |
| soak_pit / dispersion trench to well | < 18 m | WARN | IS 2470 (Part 2) cl. 5.3 |
| same, laterite or water table within 2 m of pit bottom | < 21 m | WARN + "consider filter instead of soak pit" | CPHEEO 2013 9.3.3.3 |
| soak_pit / trench to habitable building | < 6 m | WARN (often unachievable on small plots; then use filter or lined pit with sand envelope) | IS 2470 (Part 2) cl. 5.3 |
| septic_tank / pits to plot boundary | < 1.2 m | FAIL | KMBR 2019 Rules 75, 79 |
| well to non-street boundary | < 1.2 m | FAIL | KMBR 2019 Rule 75 |
| well to street boundary | < building setback | FAIL | KMBR 2019 Rule 75 |
| new well to existing well | < 7.5 m | FAIL | KMBR 2025 Rule 75(2) |
| below-ground water / rainwater tank to non-road boundary | < 0.5 m | FAIL | KMBR 2025 Rule 26(12) |
| below-ground tank, pit or well to road boundary, plot under 5 cents | < 1.2 m | FAIL | KMBR 2025 Rule 23 proviso |
| sump to septic tank / soak pit / sewer line | < 3 m (ROT; code says "away from") | WARN | draft NBC 4.4; number unverified |
| septic tank to building foundation | < 1.5 m (ROT) | INFO | IS 2470-1 says "as far as practicable" |
| septic tank reachable by tanker hose from the road (about 30 m) | no | WARN | ROT |
| septic tank in flood-prone or swampy ground | yes | WARN | IS 2470 (Part 1) cl. 3.3.1 |
| recharge pit to septic / soak pit | < 7.5 m | WARN | by analogy; unverified |
| supply pipe crossing a drain | water pipe not 300 mm above | INFO | draft NBC 4.13.5.2 |

Neighbour wells matter as much as the owner's. Add `site.neighbour_features` to the schema and tell the
coordinator to ask for wells within 7.5 m of the boundary, as Rule 75 requires the site plan to show.

### 11.10 Validation checks to add to `kbs mep`

1. Septic required: built-up above 100 m2 and not sewered, but no `septic_tank` feature (Rule 79).
2. Septic volume at least table value for `occupants`; liquid capacity at least 1 000 L; plan size on site matches.
3. Soak-pit area against `effluent_lpd` and `app_rate(t)`; FAIL if t > 30 with a soak pit; WARN if t unknown.
4. Head at the worst fixture (3.7); velocity at most 2.4 m/s on every sized pipe; static pressure at most 42 m.
5. Every WC within 2.4 m and every other fixture within 3.5 m of its stack, or a vent is scheduled.
6. Drain fall available from farthest stack to septic inlet at 1:50; chamber depths at most 1.2 m for a house.
7. Toilet stacking: upper WC not over kitchen / dining / pooja; stacks not in bedroom walls.
8. Roof outlets: count against 6.2 and at least two per roof; every balcony has an outlet.
9. Rainwater storage against 6.3 when triggered; `rainwater_tank` feature present and 0.5 m off boundaries.
10. Rule 79(3) bio-waste unit for A1 above 300 m2; Rule 78 solar hot water for qualifying buildings.
11. Hot dead-legs within 12 m (20 mm) / 7.5 m (25 mm).
12. Two-source backflow: sump with air gap when KWA is a source; no shared line.
13. All distance checks of 11.9; all Rule 34 room-size checks of 7.1.
14. OHT load passed to structure; sunken slabs listed.
15. Any value taken from a default (soil, water table, rainfall, source) is listed under "Assumed, confirm on site".

### 11.11 BOQ additions (`rates/kerala_rates.csv`) — rates to be obtained locally

| Code | Item | Unit |
|---|---|---|
| P12 | CPVC SDR 11 supply pipe incl. fittings, by diameter (15/20/25/32/40) | m |
| P13 | uPVC SWR Type B soil/waste pipe incl. fittings (75/110) and vent cowl | m |
| P14 | Floor trap, multi-floor trap, P-trap and bottle trap | no. |
| P15 | Isolation / ball / non-return / float valves; angle stops | no. |
| P16 | Inspection chamber by size with cover; gully trap chamber; grease trap | no. |
| P17 | External drain 110/160 mm laid to fall incl. excavation and bedding | m |
| P18 | Septic tank by volume (replaces lump sum P07) | m3 liquid capacity |
| P19 | Soak pit by diameter x depth; dispersion trench | no. / m |
| P20 | Upflow anaerobic filter chamber / packaged bio-digester / packaged STP | no. |
| P21 | Sunken-slab waterproofing with ponding test; lightweight fill | m2 / m3 |
| P22 | Rainwater downpipe 110 mm with shoe and clamps; roof outlet with dome grating | m / no. |
| P23 | Eaves gutter 125/150 mm with brackets and outlets | m |
| P24 | First-flush device and rainwater filter unit | no. |
| P25 | Open-well recharge connection (pipe, filter, mesh) | no. |
| P26 | Pressure booster pump / hydro-pneumatic set | no. |
| P27 | Geyser by litres; heat-pump water heater; hot-line insulation | no. / m |
| P28 | Water purifier point; washing-machine point; dishwasher point; bib tap | no. |
| P29 | Well: ring well per ring / laterite well per m depth; parapet, cover, pump | no. / m |
| P30 | KWA connection: fee, estimate, road cutting, meter box | LS |
| P31 | Household biogas plant 1 m3 / ring or bin composter | no. |
| P32 | Testing: pressure test, smoke/water test, disinfection, water-quality lab test | LS |
| P33 | Open site drain / plinth-protection drain | m |

### 11.12 Text changes for the role and skill files (for the coordinator to apply)

- `mep-layouts/SKILL.md` sizing basis: "135 lpcd (IS 1172 reduced figure); storage by source — code minimum half a
  day overhead for plotted development, Kerala practice one day; septic tank from IS 2470 (Part 1) Table 5 up to
  20 users with 300 mm freeboard; disposal chosen from percolation rate and water table per IS 2470 (Part 2)".
- `plumbing-engineer.md`: add the well-distance ladder (7.5 m statutory; 18 m IS; 21 m laterite/wet), the
  percolation test procedure of 5.2, the pressure ladder of 3.7, and the request for neighbour wells.

---

## 12. Design-basis text the generator should print

"Demand 135 L per person per day (IS 1172). Storage: overhead X L, sump Y L (rule of thumb for source Z; code
minimum half a day overhead). Septic tank L x B x D m liquid + 0.3 m freeboard for N users, two-yearly cleaning
(IS 2470 Part 1 Table 5). Disposal: [method] sized for Q L/day at t min per 25 mm [measured / ASSUMED]. Well to
pit distance d m (KMBR minimum 7.5 m; IS 2470 Part 2 recommends 18 m). Roof drainage for 150 mm/h (assumed):
n x 110 mm. Rainwater storage [required V L / not triggered] (KMBR Rule 76 as amended 2025). Items assumed:
[list]."

---

## 13. Could not be verified from a primary source

1. IS 2065, IS 1742, IS 5329, IS 12183, IS 15797/15792 texts — not opened. The draft NBC Part 9 (Nov 2024) was
   used instead; its values should be checked against NBC 2016 / the published revision (one guide states that
   SP 7:2026 has replaced the 2016 edition; not confirmed).
2. Draft NBC items garbled in extraction: persons per dwelling by bedrooms; public-use WSFU for flush-valve WCs;
   vent sizing Table 17 values; any numeric separation of underground tanks from soak pits.
3. Vent termination 1.5 m above roof (draft) against older texts that are commonly quoted as 0.6 m for
   inaccessible and 2 m for accessible roofs — confirm.
4. KMBR: the consolidated post-2025 wording of Rule 76 (whether the litres-per-m2 table is unchanged and whether
   "covered area" means built-up area); whether Rule 78 (solar water heating) survives unchanged; Kerala
   Panchayat Building Rules equivalents were assumed parallel, not read.
5. IS 2470 (Part 1): Table 6 breadth for 50 and 300 users; the note that table sizes assume WC waste only; exact
   sludge figure (0.00021 or 0.0002 m3 per head per day).
6. IS 2470 (Part 2): Table 1 was garbled; the selection matrix in 5.3 is a paraphrase of the fetch summary. A
   secondary site quotes 2.0 m minimum pit depth and 1.5 m clearance to groundwater, which the standard's text as
   read did not show.
7. Kerala State Pollution Control Board: no numeric well-distance or household septic guidance found; STP
   thresholds in kLD or unit counts and discharge limits not found.
8. Suchitwa Mission current subsidy rates and specifications; ring-compost dimensions; IS 18150 biodigester
   sizes per user; Kuttanad-specific toilet designs.
9. Kerala Ground Water Department: recharge-pit dimensions, subsidy schemes, notified blocks, domestic borewell
   exemptions. CGWB recharge manual not opened.
10. KWA: domestic connection size, meter rules, plumber licensing, the 5-15 kL tariff slabs, any later tariff
    revision after February 2023.
11. Kerala rainfall intensities (IMD IDF values) and annual normal; the 150 mm/h roof default is a judgement.
12. Open-well typical depths by terrain, yields, ring sizes and costs in Kerala.
13. Uniform Plumbing Code-India: only seen second-hand through IPA slides.
14. Sunken-slab depths by WC type; health-faucet hook, kitchen sink, purifier, bib-tap and washing-machine
    standpipe heights; first-flush volume and filter layer thicknesses; CPVC 24-hour test; septic and terrace
    ponding tests; PPR, HDPE and composite pipe classes; CPVC bores; heat-pump water heater sizing.
15. Fire-reserve tank volumes for apartments and other occupancies (NBC Part 4).
16. All cost benchmarks are national trade-guide figures dated 2026, not Kerala schedules; Kerala PWD DSR /
    PRICE software rates were not consulted.

---

## 14. Sources

Primary regulations and standards
- S1 Kerala Municipality Building Rules 2019 (official PDF), Rules 75-79, Rule 34 — https://buildingpermit.lsgkerala.gov.in/Content/Rules/2019_kmbr.pdf
- S2 Kerala building rules amendment 2025, S.R.O. 1240/2025 (official PDF), amendments to Rules 23, 26(8), 26(12), 34, 75, 76, 77, 79 — https://buildingpermit.lsgkerala.gov.in/Content/Rules/KBR2025.pdf
- S3 KMBR 1999 Chapter XVI (wells; superseded, used only for comparison) — https://lsgkerala.gov.in/htm/kmbr/kmbr_chapter16.html
- S5 BIS, National Building Code Part 9 Section 1 Water Supply, preliminary draft CED 46(27002)P, Nov 2024 (cl. 3.1.2, 4.1, 4.4.10, 4.7, 4.11-4.16; Tables 1-5) — https://services.bis.gov.in/tmp/PCED21427002_29112024_1.pdf
- S6 BIS, NBC Part 9 Section 2 Drainage and Sanitation, preliminary draft CED 46(27004)P, Nov 2024 (cl. 4.5.1-4.5.13, 4.6, 4.10; Tables 16-24) — https://services.bis.gov.in/tmp/PCED21427004_29112024_1.pdf
- S7 IS 2470 (Part 1):1985 Septic tanks — design and construction (cl. 3.4, 4, 5; Appendix A Tables 5-7) — https://law.resource.org/pub/in/bis/S03/is.2470.1.1985.pdf
- S8 IS 2470 (Part 2):1985 Secondary treatment and disposal of septic tank effluent (cl. 4-7, Table 2, Appendix A) — https://admin.indiawaterportal.org/sites/default/files/iwp2/Code_of_practice_for_installation_of_septic_tanks_Part_2_Secondary_treatment_and_disposal_of_septic_tank_effluentent___Bureau_of_Indian_Standards___1985.PDF
- S9 IS 1172:1993 Basic requirements for water supply, drainage and sanitation (cl. 4.1, 4.2) — https://law.resource.org/pub/in/bis/S03/is.1172.1993.pdf
- S36 BIS, NBC Part 9 Section 3 Solid Waste Management, preliminary draft CED 46(27005)P, Nov 2024 — https://services.bis.gov.in/tmp/PCED21427005_29112024_1.pdf

Government manuals and reports
- S10 CPHEEO Manual on Sewerage and Sewage Treatment Systems 2013, Chapter 9 On-site sanitation — https://scbp.niua.org/sites/all/themes/zap/knowledge/On%20Site%20Sanitation%20Norms%20CPHEEO%202013.pdf
- S12 Ministry of Drinking Water and Sanitation, Handbook on Technical Options for On-site Sanitation, 2012 — https://pmposhan.education.gov.in/Files/WASH/handbook-on-_technical-options-for-on-site-sanitation-modws-2012_0.pdf
- S13 DRDO bio-digester technology page — https://www.drdo.gov.in/bio-digester
- S17 CGWB, depth to water level frequency table, Kerala, May 2019 — https://cgwb.gov.in/old_website/documents/2019/KERALA.pdf
- S30 Delhi EE&REM Centre FAQ on solar water heaters (MNRE programme figures) — https://eerem.delhi.gov.in/faqs/345
- S37 Kerala committee report on household and institutional waste-treatment technologies, 2012 (KILA repository) — https://tpms.kila.ac.in/uploads/1696833941.pdf
- S16 Indian Plumbing Association, Water Supply and Distribution session slides, 2021 — https://indianplumbing.org/IPA_Old_site/img/activities/IPPL/2021/session_presentations/Water-Supply-&-Distribution-20-Nov.pdf
- S35 Indian Plumbing Association, Sanitary Fixtures and Fittings session slides, 2021 — https://indianplumbing.org/IPA_Old_site/img/activities/IPPL/2021/session_presentations/Sanitary-Fixtures-Fittings-Appliances-&-Appurtenances-21-Nov.pdf

Research, news and secondary summaries
- S4 KMBR 2019 well and rainwater harvesting summary (blog) — https://thecivilmcqhub.blogspot.com/2020/12/kmbr-2019-well-and-rainwater-harvesting.html
- S11 IS 2470 Part 2 summary (third party) — https://www.infralens.in/code/IS-2470-Part-2-1985
- S14 KSPCB guidelines on sewage from establishments, 4 Nov 2020 (summary) — https://www.teamleaseregtech.com/updates/article/11718/kspcb-issues-guidelines-for-preventing-sewage-pollution-from-establish/ and https://www.studiomatrx.org/guides/kerala-stp-guidelines
- S15 CPPR, Kochi cloudburst and stormwater management, 2024 — https://www.cppr.in/articles/cloudburst-in-kochi-exposes-need-for-stormwater-management
- S18 Down To Earth, Thrissur well recharge (Mazhapolima) — https://www.downtoearth.org.in/water/kerala-s-thrissur-district-is-recharging-4-5-lakh-wells-61999
- S19 Contamination of household open wells in an urban area of Trivandrum, Environmental Health Insights 2018 (abstract) — https://doaj.org/article/e15b6707c019422285c18ff74705b4e2
- S20 The News Minute, poorly built septic tanks in Kerala (Alappuzha survey) — https://www.thenewsminute.com/amp/story/opinion/food-poisoning-cases-kerala-expose-problem-poorly-built-septic-tanks-165371
- S21 India Water Portal, Mazhapolima articles — https://www.indiawaterportal.org/governance-and-policy/governance/mazhapolima-recharging-open-wells-kerala and https://www.indiawaterportal.org/governance-and-policy/governance/mazhapolima-participatory-well-recharge-programme-thrissur-district-kerala-part-2
- S22 Onmanorama, borewell drilling penalties and registration, Jan 2023 — https://www.onmanorama.com/news/kerala/2023/01/31/penalty-borewell-drilling-1-lakh.amp.html
- S24 Wikiprocedure, Kerala new water connection — https://wikiprocedure.com/index.php/Kerala_-_Obtain_a_New_Water_Connection
- S25 Kerala Kaumudi, KWA service charge proposal, July 2025 — https://keralakaumudi.com/en/kerala/general/water-authority-recommends-steep-increase-in-water-service-charges-1573805
- S26 The News Minute, KWA revised tariff, Feb 2023 — https://www.thenewsminute.com/kerala/kerala-water-authority-issues-revised-water-tariff-rates-details-173007 ; Onmanorama — https://www.onmanorama.com/news/kerala/2023/02/07/change-in-water-rates-after-revision.html
- S34 Onmanorama, well recharge in Kerala, 2019 — https://www.onmanorama.com/lifestyle/news/2019/07/28/rain-water-harvesting-well-recharge-monsoon-kerala.html

Trade guides and manufacturer data (rule-of-thumb level)
- S23 Open well water system guide — https://www.studiomatrx.org/guides/open-well-water-system-india
- S27 Booster pump guide — https://www.studiomatrx.org/guides/water-pressure-booster-pump-india
- S28 Astral CPVC Pro catalogue — https://www.astralpipes.com/wp-content/uploads/2022/12/cpvc-pro.pdf
- S29 BIS plumbing materials guide — https://www.studiomatrx.org/guides/bis-plumbing-materials-india
- S31 Bathroom plumbing schedule (rough-in heights) — https://www.studiomatrx.org/guides/bathroom-plumbing-schedule-india
- S32 Sunken slab article — https://www.jkcement.com/blog/construction-planning/sunken-slab-in-construction/
- S33 Bathroom design guide — https://www.studiomatrx.org/guides/bathroom-design-guide-india
- S38 Bathroom plumbing cost guide (mid-2026) — https://www.studiomatrx.org/guides/bathroom-plumbing-cost-india
- S39 Plumbing cost in new construction (2026) — https://www.houseyog.com/blog/?p=1708
- S40 Septic tank construction cost (2026) — https://www.houseyog.com/blog/septic-tank-construction-cost-india/
