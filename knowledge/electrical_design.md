# Electrical design knowledge base - Kerala houses and small buildings

Research compiled 20 Nov 2026 for `scripts/kbs/mep.py`, the `electrical-engineer` agent and the `mep-layouts` skill.
Scope: residential and small commercial LT installations in Kerala (KSEB Ltd supply area).

**Status: preliminary design aid.** Nothing here replaces the licensed electrical contractor / supervisor who
designs, tests and signs the installation, nor the KSEB section office and the Electrical Inspectorate.

## 0. How to read this file

Every figure carries an evidence tag:

| Tag | Meaning |
|---|---|
| **[P]** | Read from a primary regulation, standard, government order or the utility's own page during this research (source id in brackets, see section 15). |
| **[P-draft]** | Read from an official draft (BIS draft standard / CEA draft regulation). Clause numbers may differ in the final text. |
| **[P-old]** | Primary text, but a superseded edition (e.g. Supply Code 2005, IS 3043:1987, NEC 2011, CPWD 2013). Value probably still current; confirm. |
| **[S]** | Secondary summary of a standard (training text, blog, code digest). Not checked against the standard itself. |
| **[R]** | Industry rule of thumb / trade practice. No standard behind it. |
| **[U]** | Could not be verified in this research - listed again in section 14. |

Important access limits of this research: files hosted under `kseb.in/uploads/...` (Supply Code 2014 and its
amendments, KSEB board orders, KSEB solar FAQ PDF) and the BEE copy of the 2024 EV guidelines could not be
opened. IS 732:2019, SP 30:2023 (NEC 2023), NBC 2016 Part 8 and IS/IEC 62305 are paid documents and were
not read; they are represented here only through drafts, older editions and secondary summaries.

---

## 1. Service connection in Kerala

### 1.1 Supply voltage vs connected load

| Item | Value | Tag / source |
|---|---|---|
| Single-phase LT (240/230 V) | connected load up to **5000 W** | [P] KSEB FAQ (S1); same limit in Supply Code 2005 cl. 4(5) [P-old] (S3) |
| Three-phase LT (415/400 V) | above 5 kW up to **100 kVA** | [P-old] Supply Code 2005 cl. 4(5) (S3); a Kerala PSC answer key on Inspectorate functions also uses 100 kVA [S] (S10). Supply Code 2014 reg. 8 not readable [U] |
| HT 11 kV | contract demand up to 3000 kVA | [P-old] (S3) |
| Own transformer | at 50 kVA and above the 2005 Code required a separate transformer and space from the owner; high-rise (> 15 m) the same threshold | [P-old] (S3, S4). 2014 Code position [U] |
| High-rise definition (electrical) | building over **15 m** | [P] G.O.(P) 4/2023/Power (S7); CEA Reg. 38 (S12) |

Design consequence: the 5 kW line is a **KSEB connected-load** test, not a demand test. See 1.2.

### 1.2 How connected load is counted

- Definition (Supply Code 2005 cl. 2(1)(l)): the sum of the rated kW/kVA of all energy-consuming devices in
  the installation. For tariff/charges an empty plug point counts **60 W (5/6 A)** and **500 W (15/16 A)**;
  if an appliance is connected, only the appliance rating counts. Fire-fighting equipment fed from a standby
  generator is left out. [P-old] (S3). Whether the 2014 Code keeps the 60/500 W convention is [U] - the
  repo's existing `WATT` values for sockets already match it.
- Practice [R]: the licensed contractor lists the points/appliances with wattage in the test-cum-completion
  report; the KSEB inspection checks the sketch against the site.
- The domestic tariff has consumption slabs, not load slabs, but connected load matters for: 1-phase vs
  3-phase, the service-connection charge (per kW from Oct 2026), security deposit, and BPL concessions
  (<= 1000 W, <= 500 W categories). [P] tariff circular (S5).

### 1.3 Application, documents, certificates

| Step | Requirement | Tag |
|---|---|---|
| Application | Online at wss.kseb.in; application fee Rs 50 | [P] (S2) |
| Mandatory documents | (1) identity proof, (2) proof of ownership/occupancy (ownership certificate, possession certificate, tax receipt, deed, occupancy certificate; tenants add owner NOC). For a construction site an approved plan / building permit is accepted | [P] (S2) |
| Simplified path | If the premises is within 200 m of the distribution main (plus 35 m of weatherproof service cable), fee + security deposit + per-kW service charge are paid upfront and the connection is targeted within 7 days | [P] (S2) |
| Wiring certificate | "LT Test cum Completion Certificate" is a listed KSEB form; for load/phase change KSEB asks for a work-completion certificate and test report from a licensed electrical contractor plus a load sketch | [P] (S2a, S2b) |
| Who signs | Test/completion report signed by the supervisor who supervised the work, countersigned by the contractor and the consumer (Kerala State Electricity Licensing Board Rules 2020, r. 30(6)-(8)) | [P] (S8) |
| Licence classes | Contractor Grade C: LV/MV works; Grade B: up to 650 V; Grade A: as endorsed (HT/EHT). Supervisor Grade B: up to 650 V. No kW cap for a wireman permit is stated in the rules as read | [P] (S8) |
| Own meter | Consumer may buy a meter, get it lab-tested and avoid meter rent (FAQ quotes rent Rs 6 single-phase / Rs 15 three-phase per month - possibly dated) | [P] (S1) |
| Load change | Reduction only after 6 months from energisation (LT) | [P] (S2b) |

### 1.4 Service connection charges (new per-kW regime)

Reported from the KSERC order on petition OP 34/2026, effective for payments on or after **12 Oct 2026**,
premises within 200 m of the mains. Read from a trade-press summary [S] (S6) - verify the category labels:

| Connection | Load | Charge |
|---|---|---|
| Single-phase, government-assisted housing (LIFE etc.) | up to 2 kW | Rs 2,000 flat |
| Single-phase | up to 1 kW | Rs 2,500 |
| Single-phase | 1-2 kW | Rs 3,000 |
| Single-phase | 2-5 kW | Rs 5,000 |
| Three-phase | 5-7 kW | Rs 8,000 |
| Three-phase | 7-10 kW | Rs 10,000 |
| Three-phase LT | 10-30 kW/kVA | Rs 1,560 per kW/kVA |
| Three-phase LT | 30-40 / 40-50 / 50-100 | Rs 2,890 / 4,225 / 5,670 per kW/kVA |
| 1-phase to 3-phase conversion, same load | - | Rs 700 per kW |

### 1.5 When the Electrical Inspectorate is involved

Kerala notification G.O.(P) No. 4/2023/Power dated 18.09.2023 (S.R.O. 1026/2023) under the CEA 2023
regulations [P] (S7):

| Installation | Rule |
|---|---|
| Installations at **650 V and below** | Owner/consumer inspects, tests and **self-certifies** (Form I/II report to the Electrical Inspector) before commencement or after 6 months' shutdown |
| Above 650 V (HT) | Inspection and testing by the Electrical Inspector before energisation |
| **Multi-storey building > 15 m**, connected load >= 1 kW, supply at 415 V or above | Inspection by the Electrical Inspector before commencement; yearly periodic inspection |
| Generators (including renewables) | Inspected before commissioning, **except**: below 10 kVA where Section 54 does not apply; up to 25 kVA in telecom towers; up to 30 kVA for non-HT industrial consumers; **solar up to 50 kWp** |
| Periodic inspection | <= 250 V: self-certified, 5-yearly; 250-650 V: 3-yearly by the Inspector; lifts/escalators 3-yearly; HT, generators, X-ray/CT, neon signs, > 15 m buildings yearly |
| Places where 100 or more people assemble (Section 54 of the Act) | Inspection/sanction by the Inspector [S] (S10) |

Practical triggers for the design scripts: `height > 15 m`, `any HT/transformer`, `DG >= 10 kVA`,
`solar > 50 kWp`, `lift`, `assembly occupancy`. Scheme approval (drawing approval before execution) applies to
HT/transformer/large DG schemes and is valid 2 years [S] (S10); the exact list of schemes needing prior
approval was not found in a primary text [U]. Lift licensing under the Kerala Lifts and Escalators Act is [U].

Other CEA 2023 points that shape a small building [P] (S12, S12d):

- Reg. 44: every installation controlled by an RCD; for **domestic installations not more than 30 mA**. The
  final text as read shows no kW exemption (older editions exempted very small loads).
- Reg. 37: a main isolating switch/breaker close to the point of commencement of supply, readily accessible;
  a breaker or fuse for each distinct circuit.
- Reg. 17: no switch/cut-out in the neutral except a linked switch that opens the phases together.
- Reg. 18: supplier provides an earthed terminal; where voltage exceeds 250 V (three-phase) the consumer
  also provides an independent earth electrode connected to it.
- Reg. 43: for installations up to 250 V, new/renovated work must use three-pin sockets with the third pin
  earthed; 250-650 V apparatus frames need two separate earth connections.
- Reg. 38 (buildings > 15 m): isolating device not higher than 1.70 m; FRLSH cables; lightning protection to
  IS/IEC 62305; no meters in staircases; 30 days' notice to the Inspector.
- Reg. 39 (draft numbering): 1 m clear in front of a switchboard.
- Insulation resistance (draft Reg. 35(1)): up to 1 kV installation, 500 V DC for 1 minute, at least 1 megohm.

### 1.6 Meter board, service line, meters

| Item | Value | Tag |
|---|---|---|
| Service cable allowance in the simplified scheme | 35 m of weatherproof cable beyond the 200 m mains limit | [P] (S2) |
| Meter position | Near the gate/boundary side, accessible to the meter reader without entering the house, weather-protected; not in a staircase (CEA Reg. 38(9) for > 15 m buildings) | [R] + [P] (S12). KSEB's own dimensional rule (height, distance) [U] |
| Meter board height | Meter window about 1.5-1.8 m above ground | [R] [U] |
| Meter types | Single-phase / three-phase static whole-current; ToD-capable meter for domestic consumers above 250 units/month; bidirectional net meter plus separate solar (RE) meter for prosumers | [P] (S5, S15) |
| Service line size | Supplied and sized by KSEB up to the meter; consumer's "mains" run from meter to main DB (see 2.4) | [R]; KSEB standard sizes [U] |
| Clearance of building from LT overhead line | 2.5 m vertical above roof, 1.2 m horizontal (CEA Reg. 62 draft numbering); KMBR Table 2: 1.2 m horizontal up to 11 kV | [P-draft] (S12a), [P] (S20) |

### 1.7 Tariff facts relevant to design (LT-I domestic, 1 Apr 2025 - 31 Mar 2027)

[P] KSEB tariff revision circular, read from a third-party mirror (S5).

| Monthly slab | Energy Rs/unit | Fixed 1-ph Rs/month | Fixed 3-ph Rs/month |
|---|---|---|---|
| 0-50 (telescopic) | 3.35 | 50 | 130 |
| 51-100 | 4.25 | 85 | 175 |
| 101-150 | 5.35 | 105 | 205 |
| 151-200 | 7.20 | 140 | 215 |
| 201-250 | 8.50 | 160 | 235 |
| 0-300 (non-telescopic, all units) | 6.75 | 220 | 240 |
| 0-350 | 7.60 | 240 | 250 |
| 0-400 | 7.95 | 260 | 260 |
| 0-500 | 8.25 | 285 | 285 |
| above 500 | 9.20 | 310 | 310 |

- Above 250 units/month the whole consumption is billed at one rate and ToD applies: day 6 am-6 pm 90 %,
  peak 6-10 pm 125 %, night 100 %. Design levers: solar, timer on geyser/pump/EV, BLDC fans, 5-star AC.
- Home EV charging from the house connection is billed at the domestic tariff (LT-X is for public stations).
- A three-phase connection costs Rs 80-90 more per month in fixed charge at low consumption - a reason not to
  jump to three-phase when the honest connected load is under 5 kW.

---

## 2. Wiring design rules

### 2.1 Final sub-circuits

| Circuit | Limit | Tag |
|---|---|---|
| Light + fan sub-circuit | not more than **10 points or 800 W** (a light, a fan and a 6 A socket each count as one point) | [P-old] CPWD 2013 cl. 3.10(i) (S14); [S] NEC/IS 732 via ITI text (S16) |
| Same, draft revision of IS 4648 | 8 points or 1000 W | [P-draft] cl. 6.2.1 (S13) |
| Number of lighting circuits | at least two per dwelling so one fault does not black out the house | [S] (S16) |
| Power sub-circuit | not more than **2 x 16 A outlets or 3000 W** | [P-draft] cl. 6.2.2 (S13); [S] (S10, S16) |
| Residential power circuit alternative | 2 x 16 A, or 3 x 6 A, or 1 x 16 A + 2 x 6 A | [P-old] CPWD 3.10(iii) (S14) |
| Dedicated circuit required | air conditioner; water heater; kitchen appliance >= 2 kW; washing machine / dishwasher >= 2 kW; water pump; EV charging | [P-draft] cl. 6.2.2 (S13) |
| Any load above 1 kW | own MCB, cable sized by calculation | [P-old] CPWD 3.10(iv) (S14) |

### 2.2 Conductor size by circuit (copper, PVC insulated to IS 694, FR/FRLS, in conduit)

Minimum sizes from the BIS draft revision of IS 4648, Table 4 [P-draft] (S13), with CPWD 2013 [P-old] (S14)
where it is stricter, and a working MCB selection [R]:

| Circuit | Min Cu size | MCB (typical) | Notes |
|---|---|---|---|
| Light / fan / bell / single 6 A point | 1.5 sq mm | 6 A B-curve SP | 1.0 sq mm is still seen in old practice; CPWD minimum is 1.5 |
| DB to switchboard (loop feeding several boards) | 2.5 sq mm | 10 A B | |
| 6 A socket circuit (up to 8 points) | 2.5 sq mm trunk, 1.5 drops | 10 A B | [R] grouping |
| 16 A power circuit, up to 2 outlets or one <= 3 kW appliance (geyser, microwave, OTG, induction) | 2.5 sq mm | 16 A (B, or C for motor loads) | CPWD asks 4 sq mm for all power wiring |
| AC point 16/25 A (2-3 TR), up to 5 kW | 4 sq mm | 20 A C (<= 2 TR), 25 A C (above) | C-curve for compressor inrush [P-old] CPWD Table 4 |
| Storage geyser 2-3 kW | 2.5 sq mm (4 if run > 20 m) | 16 A / 20 A **DP** | DP isolation near the bathroom door, outside |
| Pump 0.5-1 HP single-phase | 2.5 sq mm | 10 A C + DOL starter with overload | float/level controller |
| EV AC 3.3 kW (16 A) | 4 sq mm | 20 A RCBO, Type A 30 mA | see section 8 |
| EV AC 7.4 kW (32 A) | 6 sq mm up to ~20-25 m, 10 sq mm beyond | 40 A RCBO/MCB + Type A (or B) 30 mA RCD | [S] (S24) |
| Mains / sub-mains up to 5 kW | 4 sq mm (6 preferred [R]) | 32 A DP | [P-draft] |
| Sub-mains 5-7 kW | 6 sq mm | 40 A | [P-draft] |
| Sub-mains 7-10 kW | 10 sq mm single-phase, or 4/6 sq mm 4-core + E three-phase | 63 A / 32 A 4P | [P-draft] |
| 10 kW and above | calculate to IS 732 Annex T with derating, then go one size up | - | [P-draft] |
| Protective (earth) conductor | same size as phase up to 16 sq mm; 16 sq mm for phase 16-35; half above 35; never under 2.5 sq mm protected / 4 sq mm unprotected | - | [P-old] IS 3043:1987 Table 7, cl. 12.2.2.3 (S17); CPWD (S14) |

Approximate current capacity of single-core PVC copper in conduit, for MCB <= cable checks [R] (manufacturer /
BS 7671-type values; IS 732 Annex tables not read [U]): 1.5 -> 14 A, 2.5 -> 19 A, 4 -> 25 A, 6 -> 32 A,
10 -> 44 A, 16 -> 59 A. Kerala ambient (35-40 deg C in roof voids) and bunching reduce these further.

### 2.3 Voltage drop

- IS 732:2019 follows IEC 60364-5-52: the usual statement is **3 % for lighting and 5 % for other uses**
  between the origin and the load [S]; one digest of IS 732 gives a single 3 % limit [S] (S19). Not verified [U].
- Script rule proposed: flag any circuit above 3 %, fail above 5 %.
- Working formula (single-phase): `Vd = (mV/A/m) x I x L / 1000`, with L the one-way run in metres and
  mV/A/m of about 29 (1.5), 18 (2.5), 11 (4), 7.3 (6), 4.4 (10), 2.8 (16 sq mm) [R].
  Example: 16 A on 2.5 sq mm over 25 m -> 7.2 V = 3.1 %.

### 2.4 Conduits

| Item | Value | Tag |
|---|---|---|
| Minimum conduit | 20 mm; 19-20 mm for point wiring, 25 mm for circuit mains / sub-mains / AC | [P-old] CPWD 4.2.1 (S14), [R] |
| Cover over concealed conduit | at least 15 mm of plaster | [S] (S19) |
| Capacity, straight / with bends (CPWD Table I) | 20 mm: 1.5 sq mm 5/4, 2.5 sq mm 5/3, 4 sq mm 3/2, 6 sq mm 2/- ; 25 mm: 1.5 sq mm 10/8, 2.5 sq mm 8/6, 4 sq mm 6/5, 6 sq mm 5/4, 10 sq mm 4/3 ; 32 mm: 1.5 sq mm 18/12, 2.5 sq mm 12/10, 4 sq mm 10/8, 6 sq mm 8/7, 10 sq mm 6/5, 16 sq mm 3/3 | [P-old] (S14) |
| Draw boxes | straight runs up to 4.25 m between boxes for the "straight" column | [P-old] (S14) |
| Segregation | power and ELV/data in separate conduits and boxes; inverter circuits in their own conduit runs | [S] (S26), [R] |
| Type | heavy/medium PVC to IS 9537 in slab and walls; 25 mm HDPE/DWC or GI below ground to gate, pump, EV | [R] |

### 2.5 Colour identification

| Conductor | Colour | Tag |
|---|---|---|
| Phases | Red / Yellow / Blue (single-phase live: red) | [P-old] CPWD 3.5(v) (S14) |
| Neutral | Black | [P-old] (S14) |
| Protective earth | Green or green-yellow | [P-draft] (S13), [P-old] (S14) |
| Inverter / UPS standby circuits | Brown or grey phase, to tell them from mains circuits | [P-draft] IS 4648 draft cl. 6.2.3 (S13) |

### 2.6 Standard load per point

| Point | KSEB connected-load convention | Design value (NEC/NBC teaching values) | Realistic 2026 appliance | Tag |
|---|---|---|---|---|
| LED light | actual | 60 W lamp (legacy) | 9-15 W; 20-36 W batten | [S] (S16), [R] |
| Ceiling fan | actual | 60 W | 50-75 W induction, 28-35 W BLDC | [S] (S16), [R] [U] |
| 6 A socket | 60 W [P-old] (S3) | 100 W | - | [S] (S16) |
| 16 A socket | 500 W [P-old] (S3) | 1000 W | - | [S] (S16) |
| Exhaust fan | actual | 40 W | 30-45 W | [R] |
| Split AC 1 / 1.5 / 2 TR | actual nameplate | 1000 / 1500 / 2000 W | inverter units draw less on average | [R] |
| Storage geyser | actual | 2000 W (3000 W for 25 L fast units) | | [R] |
| Induction hob / OTG / microwave | actual | 2000 / 2000 / 1200 W | | [R] |
| Mixer-grinder / wet grinder | actual | 750 / 300 W | | [R] |
| Washing machine | actual | 500 W (2000 W with heater) | | [R] |
| Refrigerator | actual | 200-300 W | | [R] |
| Pump | actual | 0.5 HP = 370 W, 1 HP = 750 W | | [R] |
| EV | actual | 3300 W / 7400 W | | [R] |

### 2.7 Diversity (demand) factors for a single dwelling

Table widely attributed to NBC Part 8 Section 2 / NEC ("individual household installations"); read only from
secondary sources [S] (S18) - verify against NBC 2016 or SP 30:2023 before quoting in a report [U]:

| Load | Demand allowance |
|---|---|
| Lighting | 66 % of total |
| Heating and power | 100 % up to 10 A + 50 % of the balance |
| Cooking appliances | 10 A + 30 % of the balance (+ 6 A if the cooker unit has a socket) |
| Motors (not lifts) | 100 % of largest + 80 % of second (+ 60 % of the rest in the IEE-derived version) |
| Instantaneous water heaters | 100 % of the two largest + 25 % of the rest |
| Thermostatic storage water heaters | no diversity |
| Socket outlets / stationary equipment | 100 % of the largest point + 40 % of every other point |

Overall check [R]: maximum demand of a Kerala house is typically 40-60 % of connected load.

---

## 3. Protection

### 3.1 MCBs (IS/IEC 60898-1)

| Curve | Magnetic trip | Use | Tag |
|---|---|---|---|
| B | 3-5 In | lighting, sockets, resistive loads | [P-old] CPWD Table 4 (S14) |
| C | 5-10 In | AC, pump, refrigerator, inverter, inductive loads | [P-old] (S14) |
| D | 10-20 In | high-inrush machines - not normally in houses | [P-old] (S14) |

Ratings used at home: 6, 10, 16, 20, 25, 32, 40, 63 A. Breaking capacity 6 kA minimum, 10 kA at the main
board near a transformer [R]. SP on final circuits with a neutral link, **DP** on incomers, geysers, EV and any
circuit that needs full isolation; 4P/TPN for three-phase incomers.

### 3.2 RCCB / RCBO (IS 12640 Part 1 / Part 2)

| Rule | Tag |
|---|---|
| Whole domestic installation behind an RCD of not more than 30 mA | [P] CEA 2023 Reg. 44 (S12d); [P-draft] IS 4648 draft cl. 6.2.9 (S13); [P-old] CPWD App. G.3.1 (S14) |
| Additional upstream RCD up to 300 mA (time-delayed "S" type) is allowed at the point of supply for fire protection - it is in addition to, not instead of, 30 mA | [P-draft] (S13) |
| Preferred sensitivities 10 / 30 / 100 / 300 mA; standing leakage on one RCD under half its rating | [P-old] CPWD G.2.4 (S14) |
| Bathrooms, individual sockets, outdoor: 30 mA maximum | [P-old] CPWD G.3.2-3.3 (S14) |
| RCD x earth-loop impedance <= 50 V | [P-old] CPWD G.1.1 (S14) |
| Type A (pulsating DC sensitive) for inverter ACs, washing machines, induction hobs, EV; Type AC only for plain resistive/lighting groups | [R]; Type A or better is the CEA draft wording for EV (S12b) |

Good practice [R]: do not hang the whole house on one 30 mA RCCB. Use 2-4 RCCB groups (or RCBOs on wet /
outdoor / kitchen circuits) so one leaking appliance does not black out everything; never share a neutral
between two RCCB groups or between mains and inverter circuits.

### 3.3 Isolators, SPD, AFDD

- Main isolator / incomer MCB next to the meter and again at the main DB (CEA Reg. 37) [P].
- **SPD**: provision depends on how exposed the site is (IS 732 cl. 5.3.5 as cited by the IS 4648 draft)
  [P-draft] (S13). Working rule [R], based on IEC 60364-5-534 practice [U]: Type 2 SPD (Uc >= 275-320 V,
  In 20 kA, Imax 40 kA, Up <= 1.5 kV; 1P+N or 3P+N) at the main DB for every Kerala house; Type 1+2
  (Iimp 12.5 kA per pole) where there is an external lightning protection system, an overhead service drop,
  or a hill-top/open-paddy site; Type 3 or surge-protected sockets for TV/router/CCTV. SPD needs its own
  backup MCB/fuse and a short (< 0.5 m total) connection to the earth bar.
- Kerala exposure: research at CUSAT cited in the press names Kottayam as the State's lightning hotspot, with
  adjoining Ernakulam, Idukki and Pathanamthitta foothills also high-risk; activity peaks in the pre-monsoon
  and north-east monsoon periods [S] (S27).
- **AFDD** (IS/IEC 62606 family): the IS 4648 draft makes it a requirement only for high-risk buildings
  such as high-rises with difficult evacuation [P-draft] (S13). Optional for timber-roofed traditional houses [R].

### 3.4 DB architecture

Single-phase house (connected load <= 5 kW):

```
KSEB meter -> main switch / 32-40 A DP MCB (meter board) -> main DB:
  40 A DP isolator
  Type 2 SPD (1P+N) with 32 A backup MCB
  RCCB-1 40 A 2P 30 mA  -> lighting 1, lighting 2, 6 A sockets (non-inverter part)
  RCCB-2 40 A 2P 30 mA (Type A) -> kitchen power, AC(s), geyser(s), washing machine, pump, outdoor
  RCBO Type A 30 mA -> EV (if any)
  40 A DP MCB -> inverter input ; inverter output returns to a separate "UPS" section
  UPS section: own RCCB 30 mA + own neutral bar -> lights/fans/6 A essential circuits
```

Three-phase house (connected load > 5 kW):

```
KSEB 3-ph meter -> 40-63 A 4P MCB (+ optional 100/300 mA S-type 4P RCCB) -> main DB (TPN, per-phase rows):
  4P isolator ; Type 1+2 or Type 2 SPD (3P+N)
  R row: RCCB 2P 30 mA -> circuits on R
  Y row: RCCB 2P 30 mA -> circuits on Y
  B row: RCCB 2P 30 mA -> circuits on B
  4-core sub-main (4/6 sq mm + E) to each floor SDB, or one phase per floor for small houses
  three-phase loads (lift, 3-ph pump, 11 kW EV, > 5 kW solar inverter) on TP/4P MCBs
```

- Phase balance target: no phase more than about 15-20 % above the average demand [R].
- Spread ACs and geysers across phases; keep each floor's lighting on two phases so one phase failure
  leaves light.
- **Phase selector** (rotary 3-position or automatic) [R]: common in Kerala to move the essential single-phase
  section (lights, fans, fridge) to a healthy phase. It must switch the phase only, never parallel two phases,
  and the selected section must sit behind one RCCB with its own neutral. Do not put ACs/geysers on it.
- DB location: dry, ventilated, near the entry/stair, not in a bathroom or behind a door; 1 m clear in front
  (CEA Reg. 39 draft numbering) [P-draft]; not within 2.5 m of a washing unit (CPWD 3.19(iii)) [P-old].
- Provide 25-30 % spare ways [R].

### 3.5 Inverter / UPS and generator

- Back up only essentials: lights, fans, router, TV, some 6 A sockets, sometimes fridge; not AC, geyser, motors
  [S] (S25).
- Wire those points as **separate circuits from a separate inverter section/DB**, with their own neutral bar
  and their own 30 mA RCCB; mark standby circuit phases brown/grey (IS 4648 draft cl. 6.2.3) [P-draft].
- Mains and standby must be interlocked through a changeover (manual or automatic) so the two sources can
  never be paralleled and nothing back-feeds the KSEB line [S] (S25).
- Inverter point: 16 A socket on a 16-20 A C-curve MCB, ventilated dry location (stair-under or utility),
  battery on a tray with 150 mm clear around, away from the bedroom [R].
- Generator: 4-pole (3-ph) or 2-pole (1-ph) changeover that switches the neutral; generator frame and neutral
  earthed; sets of 10 kVA and above need Inspectorate inspection before commissioning in Kerala [P] (S7).

---

## 4. Earthing and lightning protection

### 4.1 Earth electrodes

| Electrode | Dimensions | Tag |
|---|---|---|
| GI pipe (CPWD) | 40 mm dia medium class, 4.5 m long, no joint; top >= 200 mm below ground | [P-old] CPWD (S14) |
| GI pipe / rod (IS 3043) | 40 mm GI pipe in treated pit or 40 mm MS rod; driven rods 13/16/19 mm dia, 1.22-2.44 m; typical domestic pipe 2.5-3 m | [P-old] IS 3043:1987 cl. 9.2.2 (S17) |
| Plate | 600 x 600 mm minimum; copper 3.15 mm, GI/steel 6.3 mm, cast iron 12 mm; top edge at least 1.5 m below ground (CPWD: 3 m) | [P-old] (S17, S14) |
| Strip | GI 100 sq mm or copper 40 sq mm, >= 0.5 m deep, >= 15 m long | [P-old] (S14) |
| Spacing | rods not closer than their driven depth; plates about 2 m minimum (10 m ideal); CPWD 2 m between electrodes | [P-old] (S17, S14) |
| Distance from building | 1.5 m | [P-old] CPWD (S14) |
| Water / gas pipes | never used as the earth electrode | [P-old] (S17, S14) |
| Backfill | salt + charcoal or (better) bentonite; watering funnel; inspection chamber | [P-old] IS 3043 cl. 8.5-8.8 (S17) |

### 4.2 Number of pits and resistance targets

| Rule | Tag |
|---|---|
| Three-phase (> 250 V) consumer: own independent electrode, linked to the supplier's earthed terminal | [P] CEA Reg. 18 (S12d) |
| 250-650 V apparatus frames: two separate and distinct earth connections -> in practice **2 pits** for a three-phase house, 1 pit (2 preferred) for single-phase | [P] CEA Reg. 43(vii) + [R] |
| Rooftop solar: adequate interconnected earth pits (final 2023 text); the 2022 draft said at least four per location. Trade practice for a house: separate pits for AC side, DC/array structure and lightning arrester, bonded together | [P] (S12c), [P-draft] (S12b), [R] |
| Lightning protection: each down conductor to its own earth termination; whole LPS earth <= 10 ohm | [P-old] NEC 2011 Pt 1 Sec 15 cl. 9.5, 9.8 (S21); CPWD (S14) |
| Electrode resistance: not above 5 ohm (8 ohm in rock) per electrode | [P-old] CPWD (S14); "5 ohm for a building" also quoted from NBC [S] (S22) |
| With a 30 mA RCD the theoretical electrode limit is far higher (IS 3043 Table 9: 1666 ohm), so 5 ohm is a quality target, not the shock-protection limit | [P-old] (S17) |
| Earth continuity from electrode to any point <= 1 ohm | [P-old] CPWD 16.4 (S14) |
| Earthing conductor to electrode: 4 mm dia (8 SWG) copper, or 25 x 4 mm GI strip, or 20 x 3 mm copper strip minimum; buried bare copper >= 25 sq mm / steel >= 50 sq mm if unprotected | [P-old] (S14, S17) |
| Annual dry-season earth test, records kept | [P] CEA Reg. 43(x)-(xi) for suppliers; good practice for consumers (S12d) |

Siting [R]: pits on the KSEB-entry side, 1.5 m from the wall, at least 3 m apart from each other where the plot
allows, clear of the well, septic tank/soak pit, water sump and vehicle path; in laterite/rocky sites plan a
chemical-gel electrode or a strip in a trench.

### 4.3 Equipotential bonding

- Main bonding: incoming metallic water pipe, gas pipe, structural steel, solar structure and LPS to the main
  earthing terminal (IS 3043 cl. 18.2.3) [P-old] (S17).
- Bathroom supplementary bonding (metal pipes, geyser body, metal bath, exposed metal within reach) is an
  IEC 60364-7-701 / IS 732 Part 7 measure [S] [U]; with all-CPVC plumbing bond the geyser body and any metal
  fittings only. Conductor 4 sq mm Cu unprotected / 2.5 sq mm protected (IS 3043 cl. 12.2.2.3 minimums) [P-old].

### 4.4 Lightning protection system (LPS)

| Rule | Tag |
|---|---|
| Mandatory for buildings above 15 m (IS/IEC 62305) | [P] CEA Reg. 38(7) (S12) |
| For other buildings the need comes from the IS/IEC 62305-2 risk assessment (flash density, size, isolation, contents) - not run here | [U] |
| Script trigger proposed [R]: recommend LPS when height > 15 m, or the building is the tallest object within about 3x its height, or hill-top / open paddy / coastal site, or it carries rooftop solar, or the district is Kottayam / Idukki / Pathanamthitta / Ernakulam foothills | [R] + [S] (S27) |
| Air terminal projects >= 300 mm above the protected part; no roof point more than 9 m from a horizontal conductor | [P-old] NEC 2011 Sec 15 cl. 9.1 (S21), CPWD (S14) |
| Down conductors: one for the first 100 sq m of plan area plus one per further 300 sq m, or one per 30 m of perimeter (smaller number); test joint on each | [P-old] (S21, S14) |
| Fixings every 1.2 m horizontal / 1.0 m vertical | [P-old] CPWD (S14) |
| LPS earth bonded to the main earth through the earth bar; SPD Type 1+2 becomes necessary once an LPS exists | [R] [U] |

---

## 5. Mounting heights and positions

Heights are to the centre of the box above finished floor level (FFL) unless stated.

| Point | Height (m) | Basis |
|---|---|---|
| Switchboard (lights/fan/regulator) | **1.30** (CPWD: box bottom at 1.25) | [P-draft] IS 4648 draft cl. 5.5.3a (S13); [P-old] CPWD 3.15 (S14) |
| General 6 A / 16 A socket, low level | **0.30**, shuttered type (CPWD: 0.23) | [P-draft] (S13); [P-old] (S14) |
| Socket above a table / desk | 0.15 above the top (about 0.90) | [P-draft] (S13) |
| Kitchen / work-area counter sockets | at least 0.15 above the platform (CPWD 0.23) -> **1.05-1.10** for an 0.85 m counter | [P-draft] (S13); [P-old] (S14) |
| Bedside socket + two-way switch | 0.75 | [R] (S23) |
| TV socket + data + DTH | 0.60 for a console, 1.10-1.20 behind a wall-mounted TV | [R] (S23) |
| Refrigerator 16 A | 0.45 (or 1.20 beside the unit for access) | [R] (S23) |
| Washing machine 16 A | 1.05 | [R] (S23) |
| Dishwasher / under-counter RO | 0.45 inside the adjoining cabinet, switch above counter | [R] |
| Mixer-grinder, microwave, OTG, induction | counter line 1.05-1.10; built-in oven per unit height | [R] |
| Chimney hood 6 A | 2.10 (hidden behind the flue) | [R] (S23) |
| Wall-mounted RO purifier 6 A | 1.50 near the sink, clear of splash | [R] |
| Split AC point | **2.25** (2.1-2.4), next to the indoor unit | [R] (S23) |
| Geyser point | **2.10**: control above 2.0 m and at least 1.0 m from the shower; isolator outside the bathroom | [P-old] CPWD 3.11(vi)(c) (S14) |
| Bathroom shaver / hair-dryer socket | 1.30 beside the mirror, outside zones 0-2, 30 mA protected; CPWD does not allow portable-appliance sockets in bathrooms at all | [S] + [P-old] (S14) |
| Exhaust fan | 2.30-2.40 on an external wall or ventilator | [R] |
| Wall light / bracket | 2.40 | [P-draft] cl. 5.5.1c (S13); CPWD 3.14 (S14) |
| Mirror light | 1.90-2.00 | [R] |
| Ceiling light | ceiling soffit | - |
| Ceiling fan | blades at least **2.40 above floor and 0.30 below ceiling**; CPWD hangs fans at 2.75 m; 12 mm MS U-hook cast into the slab | [P-draft] cl. 9.2 (S13); [P-old] CPWD 3.16 (S14) |
| Main / sub DB | centre about 1.60; top not above 1.80-2.00; operating handles not above 1.70 | [R]; 1.70 from CEA Reg. 38(3) for the emergency isolator [P] |
| Meter board | 1.50-1.80 | [R] [U] |
| Bell push | 1.30 at gate and at door; chime 2.20 inside | [R] |
| Staircase two-way switches | 1.30 at each landing | [R] |
| Outdoor / sit-out / balcony socket | 0.45 minimum, IP55 cover (1.20 where driving rain) | [R] (S23) |
| Gate pillar light | top of pillar (about 1.8-2.1) with underground conduit | [R] |
| Pump starter / level-controller | 1.50, under cover | [R] |
| EV charging outlet | at least **0.80** above ground; mount at 1.00-1.20; vehicle inlet within 5 m | [P] CEA 2023 Reg. 124 (S12c) |
| Inverter | floor/trolley with a 16 A socket at 0.45 or wall unit at 1.50 | [R] |
| Solar inverter / ACDB / DCDB | 1.50, shaded ventilated wall | [R] |
| Data outlet | 0.30 beside sockets; Wi-Fi access point on the ceiling; router shelf 1.80-2.10 | [R] (S23, S26) |
| CCTV camera | 2.70-3.00 under the eaves | [R] |
| Video door phone | outdoor station 1.40-1.50, indoor monitor 1.40-1.50 | [R] |

### Bathroom zones

IS 732:2019 and the IS 4648 draft classify wet areas by the IEC 60364-7-701 zones [P-draft] (S13). The zone
dimensions below are the IEC ones quoted from general knowledge of that standard, not read in the Indian text [U]:

| Zone | Extent | Equipment |
|---|---|---|
| 0 | inside the bath tub / shower tray | SELV <= 12 V only, IPX7 |
| 1 | above zone 0 up to 2.25 m; with no tray, 1.2 m radius around the shower head | IPX4 (IPX5 if hosed); fixed geyser allowed; no sockets or switches |
| 2 | 0.6 m beyond zone 1, up to 2.25 m | IPX4; shaver unit only; no ordinary sockets or switches |
| outside | beyond zone 2 | sockets allowed with 30 mA RCD |

Kerala bathrooms are usually 1.2-1.5 m wide wet rooms, so in practice the whole room is zone 1/2: keep every
switch outside the door, the geyser high on the wall away from the shower rose, lights IP44 or better.

---

## 6. Point schedule norms

### 6.1 Published minimums

BIS draft revision of IS 4648 "Guide for electrical layouts in residential buildings", Tables 2-3 [P-draft]
(S13) - minimum points:

| Space | Lights | Fan | 6 A | 6/16 A | 20/25 A (AC) |
|---|---|---|---|---|---|
| Hall / living | 4 | 1 | 8 | 1 | 1 |
| Kitchen / dining | 2 | 1 + 1 exhaust | 4 | 4 | - |
| Bedroom | 5 | 1 | 7 | 1 | 1 |
| Bath / toilet | 2 | - | 1 | 1 | - |
| Passage | 1 | - | 2 | - | - |
| Balcony | 1 | - | 1 | - | - |
| Entrance | 1 | - | 1 | - | - |
| Servant room / garage | 2 | 1 | 2 | 1 | - |
| Dry balcony | 1 | - | - | - | - |

Older NEC/BIS table by dwelling area, via ITI trade-theory text [S] (S16):

| Dwelling area (sq m) | 35 | 45 | 55 | 85 | 140 |
|---|---|---|---|---|---|
| Light points | 7 | 8 | 10 | 12 | 17 |
| Ceiling fans | 2 | 3 | 4 | 5 | 7 |
| 6 A sockets | 2 | 3 | 4 | 5 | 7 |
| 16 A sockets | - | 1 | 2 | 3 | 4 |
| Call bell | - | - | 1 | 1 | 1 |

Per-room sockets in the same text [S]: bedroom 2-3 x 6 A + 1 x 16 A; living 2-3 x 6 A + 2 x 16 A; kitchen
1 x 6 A + 2 x 16 A; dining 2 x 6 A + 1 x 16 A; garage 1 + 1; verandah 1 x 6 A per 10 sq m + 1 x 16 A;
bathroom 1 x 6 A + 1 x 16 A; one 16 A each for refrigerator and each air conditioner.

### 6.2 Proposed Kerala tiers (design proposal - [R], anchored on 6.1)

Columns: L lights, F fan, 6A, 16A (general), AC, Ex exhaust, Gy geyser, TV, D data, USB, 2W two-way pairs.
Named appliance points are in 6.3. Add 2 lights when the room is over 20 sq m (existing rule).

| Room | Budget (L F 6A 16A AC Ex Gy TV D USB 2W) | Standard | Premium |
|---|---|---|---|
| living | 2 1 3 1 0 0 0 1 0 0 0 | 4 2 6 1 1p 0 0 1 1 1 1 | 6 2 8 2 1 0 0 1 2 2 1 |
| dining | 1 1 2 0 0 0 0 0 0 0 0 | 2 1 3 1 0 0 0 0 0 0 0 | 3 1 4 1 0 0 0 0 0 1 0 |
| family | 2 1 2 0 0 0 0 1 0 0 0 | 3 1 4 1 1p 0 0 1 1 1 1 | 4 1 6 1 1 0 0 1 1 2 1 |
| kitchen | 2 0 2 2 0 1 0 0 0 0 0 | 3 1 4 3 0 1 0 0 0 0 0 | 4 1 6 4 0 1 0 0 0 1 0 |
| work_area | 1 0 1 1 0 0 0 0 0 0 0 | 1 0 2 2 0 0 0 0 0 0 0 | 2 0 2 2 0 1 0 0 0 0 0 |
| master_bedroom | 2 1 3 0 1p 0 0 0 0 0 1 | 3 1 5 1 1 0 0 1 1 2 1 | 5 1 7 1 1 0 0 1 1 2 1 |
| bedroom | 2 1 2 0 0 0 0 0 0 0 0 | 2 1 4 1 1p 0 0 0 1 1 1 | 4 1 6 1 1 0 0 1 1 2 1 |
| toilet / bath | 1 0 0 0 0 1 0 0 0 0 0 | 2 0 1 0 0 1 1 0 0 0 0 | 2 0 1 0 0 1 1 0 0 0 0 |
| office / study | 2 1 3 0 0 0 0 0 1 0 0 | 2 1 5 1 1p 0 0 0 2 1 0 | 3 1 6 1 1 0 0 0 2 2 0 |
| pooja | 1 0 1 0 0 0 0 0 0 0 0 | 1 0 1 0 0 0 0 0 0 0 0 | 2 0 1 0 0 0 0 0 0 0 0 |
| hall / lobby | 1 0 1 0 0 0 0 0 0 0 0 | 2 1 1 0 0 0 0 0 0 0 1 | 3 1 2 0 0 0 0 0 0 0 1 |
| stair | 1 0 0 0 0 0 0 0 0 0 1 | 2 0 0 0 0 0 0 0 0 0 1 | 3 0 1 0 0 0 0 0 0 0 1 |
| sitout | 1 0 1 0 0 0 0 0 0 0 0 | 2 1 1 0 0 0 0 0 0 0 0 | 3 1 1 0 0 0 0 0 0 0 0 |
| porch / garage | 1 0 1 0 0 0 0 0 0 0 0 | 2 0 1 1 0 0 0 0 0 0 0 | 3 0 1 1 0 0 0 0 0 0 0 |
| balcony | 1 0 0 0 0 0 0 0 0 0 0 | 1 0 1 0 0 0 0 0 0 0 0 | 2 0 1 0 0 0 0 0 0 0 0 |
| terrace | 1 0 0 0 0 0 0 0 0 0 0 | 2 0 1 0 0 0 0 0 0 0 0 | 3 0 1 1 0 0 0 0 0 0 0 |
| store | 1 0 0 0 0 0 0 0 0 0 0 | 1 0 1 0 0 0 0 0 0 0 0 | 1 0 1 0 0 0 0 0 0 0 0 |
| utility / laundry | 1 0 1 1 0 0 0 0 0 0 0 | 1 0 1 2 0 0 0 0 0 0 0 | 2 0 2 2 0 1 0 0 0 0 0 |
| dressing | 1 0 0 0 0 0 0 0 0 0 0 | 1 0 1 0 0 0 0 0 0 0 0 | 2 0 1 0 0 0 0 0 0 0 0 |

`1p` = AC provision only (conduit, box and 4 sq mm pull-wire route, no AC counted in connected load unless
`services.ac_rooms` lists the room).

### 6.3 Named appliance and site points (all tiers unless marked)

| Point | Where | Circuit | Budget | Standard | Premium |
|---|---|---|---|---|---|
| Refrigerator 16 A | kitchen/dining | shared power circuit (max 2) | yes | yes | yes |
| Mixer-grinder 16 A at counter | kitchen | kitchen power | yes | yes | yes x2 |
| Induction / hob 16 A | kitchen counter | dedicated 16 A | - | yes | yes |
| Microwave / OTG 16 A | kitchen | dedicated if >= 2 kW | - | yes | yes |
| Chimney 6 A (2.1 m) | kitchen | 6 A circuit | - | yes | yes |
| RO purifier 6 A | kitchen | 6 A circuit | yes | yes | yes |
| Dishwasher 16 A | kitchen | dedicated | - | - | yes |
| Wet grinder 6 A | work area | 6 A circuit | yes | yes | yes |
| Washing machine 16 A | work area / utility | dedicated if heater type | yes | yes | yes |
| Water heater | each attached bath (budget: common bath only, or solar) | dedicated 16 A DP | 1 | per bath | per bath |
| Pump + level controller | well / sump side | dedicated + starter | yes | yes | yes |
| Door bell push + chime | gate and front door | lighting circuit / inverter | door | gate + door | VDP |
| Gate light(s) | gate pillars | outdoor circuit, 30 mA | 1 | 2 | 2 + landscape |
| Compound / garden lights | boundary | outdoor circuit, photocell/timer | - | 2 | 4+ |
| Outdoor socket IP55 | sit-out / porch / terrace | outdoor circuit | - | 1 | 2 |
| Terrace 16 A (pressure washer, solar service) | terrace / stair head | power | - | - | 1 |
| Inverter point 16 A | under stair / utility | dedicated C-curve | yes | yes | yes |
| EV point | car porch | dedicated, Type A RCD | conduit only | 3.3 kW point | 7.4 kW point or conduit sized for it |
| Solar PV provision | terrace to main DB | 2 x 25 mm conduits + earth | conduit | conduit | system |
| CCTV points | eaves corners, gate | ELV conduit | - | 2-4 conduits | 4-8 |
| Wi-Fi AP / data | per floor | Cat6 home-run | - | 1 per floor | 1 per floor + room outlets |
| Night / foot lamp | bedrooms, stair | lighting | - | - | yes |

---

## 7. Low-voltage (ELV) systems

| Item | Guidance | Tag |
|---|---|---|
| Systems to allow for | data/Wi-Fi, TV/DTH, CCTV, video door phone, intercom, gate automation, smoke alarm, home automation, audio | [S] (S26) |
| Topology | star: every outlet home-runs to one ventilated, powered ELV cabinet (same niche as router/NVR) | [S] (S26) |
| Cable | Cat6 (Cat6A for future) for data, PoE cameras and APs; RG6 for DTH dish to each TV; 2-core + Cat6 for VDP/gate | [S] (S26) |
| Channel length | 90 m permanent link is the ISO/IEC 11801 limit | [R] [U] |
| Conduits | separate from power, with spare capacity; 20-25 mm per run, 25-32 mm risers; never share a box with 230 V | [S] (S26) for separation; sizes [R] |
| Separation | cross power at right angles; keep parallel runs apart (trade figure 150-300 mm) | [R] [U] |
| Standard conduits to cast in | (1) gate pillar to ELV cabinet: 25 mm x2 (bell/VDP/gate motor + data); (2) cabinet to each TV point; (3) cabinet to each floor ceiling centre for an AP; (4) cabinet to each eave corner for CCTV; (5) terrace to cabinet for DTH/fibre entry; (6) KSEB-side pole to cabinet for the fibre drop | [R] |
| Power | ELV cabinet on the inverter circuit with a surge-protected 6 A socket pair | [R] |
| Standards | IS 732 (segregation), IS/ISO/IEC 11801, SP 30:2023 | [S] (S26) |

---

## 8. Rooftop solar, solar water heating, EV charging

### 8.1 Rooftop PV in Kerala

| Topic | Value | Tag |
|---|---|---|
| Current regulation | KSERC (Renewable Energy and Related Matters) Regulations 2025, in force from 6 Nov 2025 to 31 Mar 2030, new billing from 1 Jan 2026 | [S] trade press (S29) |
| Net metering ceiling | domestic up to **20 kW**; industrial 500 kW; agricultural 3000 kW; apartment common services 500 kW. (The May 2025 draft's 3 kW cap and storage conditions were dropped in the final per press reports - battery conditions in the final text [U]) | [S] (S29, S30) |
| Grid support charge | none up to 10 kW; above 10 kW, 50 paise/unit for the first 300 units and Re 1 beyond, on banked energy drawn in non-solar hours | [S] (S29) |
| Earlier 2020 regulations (superseded, useful where the new text is silent) | capacity 1 kW-1 MW within sanctioned load; domestic up to 20 kW regardless of load; **single-phase consumers limited to 5 kW**; cumulative solar not above 75 % of the distribution transformer (press later reported this cap being lifted); manual isolating switch and anti-islanding inverter; net meter + solar meter by the licensee; settlement year 1 Oct-30 Sep | [P] (S15); carry-over into 2025 regulations [U] |
| Application | KSEB e-Kiran / national PM Surya Ghar portal; feasibility by KSEB; net meter and RE meter mandatory | [P] (S15a) |
| Inspectorate | solar up to 50 kWp exempt from Electrical Inspector inspection | [P] (S7, S9) |
| Yield | 4-6 units per kWp per day | [P] KSEB FAQ (S15a) |
| Central subsidy (PM Surya Ghar) | Rs 30,000 for 1 kW, Rs 60,000 for 2 kW, Rs 78,000 for 3 kW and above (cap) | [P] PIB (S31) |
| Safety (CEA 2023 Reg. 121 as read; chapter numbering differs from the 2022 draft) | 75 cm clear access path with handrail on roofs; accessible DC disconnection; manual AC isolation switch outside the AC combiner; inverter frame bonded to the earth bar; interconnected earth pits; SPD in combiner boxes; earth-fault / insulation monitoring | [P] (S12c) |
| Draft-only detail | enclosures IP65 outdoor / IP54 indoor; UV-resistant DC cable; design and earthing to IEC 62548 | [P-draft] (S12b) |
| DB integration | solar ACDB (MCB + Type 2 SPD + isolator) -> solar meter -> main DB on the grid side of the inverter-backup section, through its own MCB; single-phase inverter up to 5 kW, three-phase above; label the main DB "dual supply" | [R] + [P] (S15) |
| Provisions in a new house | 2 x 25 mm conduits terrace to main DB (DC/AC + earth/data), space for ACDB/DCDB and inverter on a shaded wall, lightning arrester with its own pit, about 8-10 sq m of shade-free roof per kWp | [R] [U] |

### 8.2 Building-rule triggers (KMBR 2019 as amended; KPBR mirrors it)

| Rule | Trigger | Requirement | Tag |
|---|---|---|---|
| R. 77 (2019 text) | A1 apartments, A2, C, D over 500 sq m; single-family houses over 400 sq m | rooftop solar provision | [P] (S20a) |
| R. 77 (Amendment Rules 2025, S.R.O. 1240/2025, 29 Oct 2025) | new buildings over 500 sq m built-up in A1, A2, C, D | minimum kW per sq m of built-up area: single/dual residential 0.0023; apartments 0.0017; A2 0.0027; C 0.0033; D 0.0050 (e.g. 600 sq m house -> 1.38 kW); verified before occupancy certificate. Whether the separate 400 sq m single-family trigger survives the amendment [U] | [P] (S20) |
| R. 78 | same buildings with hot-water systems | solar water heater, at least 25 L/day per bathroom and kitchen; collectors to IS 12933 | [P] (S20a) |
| R. 29(12) | all buildings that require parking | EV charging facility; number of points to be notified by Government | [P] (S20, S20a) |
| R. 22(5) Table 2 | near overhead lines | 1.2 m horizontal clearance up to 11 kV; 2.0 m for 11-33 kV | [P] (S20) |
| R. 42 / 81 | lifts | not required for single/dual residences up to 1000 sq m; stretcher lift in high-rise apartments over 16 units | [P] (S20, S20a) |
| R. 76 | over 300 sq m | rainwater storage (not electrical, but the pump point follows) | [P] (S20) |

### 8.3 Solar water heater

- Size [R]: about 25 L per person per day; 100 L for 3-4 people, 200 L for 5-7 (repo already uses
  `max(100, 25 x occupants)`), matching the R. 78 figure of 25 L per bathroom/kitchen as a floor.
- Electrical items: back-up element (2 kW) on a dedicated 16 A DP circuit with timer/thermostat, or keep
  small geysers on the two most-used baths only; earth the tank and stand.

### 8.4 EV charging at home

| Topic | Value | Tag |
|---|---|---|
| Legal basis | CEA 2023 Chapter XI (Regs 123-128 as read): dedicated final sub-circuit with overcurrent protection; socket-outlet at least 800 mm above ground; vehicle within 5 m; earth-continuity monitoring; protection against reverse flow; lightning protection per standards | [P] (S12c) |
| RCD | not more than 30 mA, breaking all live conductors including neutral, Type A or better | [P-draft] 2022 draft Reg. 123 (S12b); final wording [U] |
| Standards | IS 17017 series / IEC 61851; outdoor equipment at least IPX4 | [P-draft] (S12b) |
| Policy | Ministry of Power guidelines (17 Sep 2024) allow private charging from the existing connection; text not readable here | [U] (S32) |
| 3.3 kW (16 A) | 4 sq mm, 20 A, Type A 30 mA RCBO, industrial 16 A socket or wallbox | [S] (S24) + [R] |
| 7.4 kW (32 A) | 6 sq mm to 20-25 m, 10 sq mm beyond; 40 A; Type A + 6 mA DC detection in the charger, or Type B | [S] (S24) + [R] |
| 11 / 22 kW | three-phase only | [S] (S24) |
| Service impact | a 7.4 kW charger alone exceeds the 5 kW single-phase limit -> three-phase connection, or load management; a 3.3 kW charger usually pushes a 3-4 kW house over 5 kW connected load as KSEB counts it | [P] (S1) + reasoning |
| Tariff | domestic tariff applies to charging from the house connection; ToD (if above 250 units) makes 6 am-6 pm cheapest | [P] (S5) |

---

## 9. Lighting design basics

| Space | Illuminance (lux) | Tag |
|---|---|---|
| Living / dining, general | 100-200 | [S] NBC digest (S22) |
| Bedroom, general | 30-50-100 (IS 3646 hotel-bedroom row) | [P-old] IS 3646-1:1992 Table 1 (S28) |
| Bathroom | 50-100-150 | [P-old] (S28) |
| Stairs / corridors | 100 | [S] (S22) |
| Kitchen general / counter task | 200 / 300-500 | [R] [U] |
| Study / home office desk | 300-500 (IS 3646 office row 300-500-750) | [P-old] (S28) |
| Small shop | 300-500-750 | [P-old] (S28) |
| Porch / sit-out / car porch | 50-100 | [R] |

IS 3646 has no dwelling table; NBC 2016 Part 8 Section 1 / SP 72 residential values were not read [U].

Lumen method: `N = E x A / (lm_per_fitting x UF x MF)` with utilisation factor 0.4-0.6 (light-coloured Kerala
interiors about 0.5) and maintenance factor 0.8 [R]. With LED at about 100 lm/W this gives
`W = E x A / 40`: 150 lux over a 15 sq m bedroom needs about 56 W, i.e. 4 x 15 W - consistent with the
"standard" tier. Rule of thumb [R]: 2.5-4 W/sq m of LED for living spaces, 5-7 W/sq m for kitchens and studies.

Typical LED fittings [R]: 9-12 W bulb about 900-1200 lm; 15-18 W panel 1400-1800 lm; 20 W batten 2000 lm.
Colour temperature [R]: 2700-3000 K bedrooms/living/dining, 4000 K kitchen/study/bath, 5000-6500 K only for
work areas and utility; CRI 80 or better (90 at mirrors and kitchen counters). Sit-out, porch, bathroom and
gate fittings IP44 or better; coastal sites use non-corroding bodies.

---

## 10. Costing units and benchmarks (2025-26)

Evidence here is thin; Kerala contractors quote **per point** (labour, or labour + material), per sq ft, or
lump sum for DB/mains/earthing. All values are indicative; get three local quotes.

| Unit | Benchmark | Source / tag |
|---|---|---|
| Labour per point (Kerala) | Rs 300-500 per switch/socket/light point | Kerala builder blog, 2023-24 [S] (S33) |
| Whole electrical work, India | Rs 20-30 /sq ft basic, 30-45 standard, 45-55 premium (labour alone Rs 10-20) | 2026 blog [S] (S34) |
| Whole electrical work, Kochi | 5-7 % of construction cost, Rs 105-175 /sq ft on a Rs 2,400-2,900 /sq ft standard build | 2026 rate site [S] (S35). Far above the previous row - the difference is fittings, fans, DBs, earthing and the tier assumed; treat as the upper bound |
| Electrician day wage, Kochi | Rs 450-650 (looks low against field experience of Rs 900-1,200) | [S] (S35) - doubtful [U] |
| Wire | Rs 7-15 per metre house wire; roughly Rs 800+ per coil at the low end | [S] (S34); brand/size coil prices [U] |
| Modular switch / socket | Rs 150-800 per module by brand tier (basic non-modular from Rs 20) | [S] (S34, S33) |
| MCB | Rs 50-200 each (low-end figure) | [S] (S33) |
| Rooftop solar on-grid, Kerala | 1 kW Rs 60-85k; 2 kW Rs 1.0-1.55 L; 3 kW Rs 1.7-2.3 L; 5 kW Rs 2.6-3.6 L; 10 kW Rs 4.5-6.5 L before subsidy | 2026 vendor/trade articles [S] (S36, S37) |
| KSEB service connection | section 1.4 | [S] (S6) |
| Repo placeholders (`rates/kerala_rates.csv`) | E01 1150, E02 950, E03 2100, E04 4200 per point; E05 DB 24,000; E06 95,000 LS; E08 EV 12,000 | still "placeholder" - none could be confirmed from a published Kerala schedule [U] |

Kerala PWD / CPWD DSR (E&M) point-wiring rates with the Kerala cost index would be the defensible public
benchmark; they were not retrievable in this research [U].

---

## 11. Testing and commissioning checklist

| # | Test | Acceptance | Tag |
|---|---|---|---|
| 1 | Visual: cable sizes vs MCBs, colour code, terminations, IP ratings outdoors/bath, conduit fill, labelling, circuit chart in each DB | matches schedule | [R] |
| 2 | Continuity of every protective conductor and bonding conductor | electrode to any point <= 1 ohm | [P-old] CPWD 16.4 (S14) |
| 3 | Insulation resistance, 500 V DC megger, phase-neutral, phase-earth, neutral-earth, per circuit, lamps/electronics out | at least 1 megohm (CEA draft Reg. 35: 500 V for 1 minute); CPWD expects 12.5 megohm on new PVC wiring, 25 megohm before fittings | [P-draft] (S12a), [P-old] CPWD 16.2 (S14) |
| 4 | Polarity: every single-pole switch and MCB in the phase; socket phase on the right (viewed from front), neutral left, earth top | all correct | [P-old] CPWD 16.3 (S14) + [R] |
| 5 | Earth electrode resistance, 3-point fall-of-potential, dry season | <= 5 ohm each (8 ohm rock); LPS <= 10 ohm | [P-old] CPWD (S14) |
| 6 | Earth-fault loop impedance at the farthest socket | RCD rating x Zs <= 50 V | [P-old] CPWD G.1.1 (S14) |
| 7 | RCCB/RCBO: test button, then tester at 1x rated current | trips; 30 mA general type within 300 ms at rated current, 40 ms at 5x (IS 12640 / IEC 61008 values) | [R] [U] |
| 8 | No shared neutrals between RCCB groups or between mains and inverter sections (switch one group off, check the other stays up under load) | no cross-trip | [R] |
| 9 | Phase sequence and voltage at the 3-phase incomer; phase balance with the house loaded | within 15-20 % | [R] |
| 10 | Functional: two-way switches, bell, pump controller, changeover/inverter transfer, SPD indicator, EV charger self-test, solar anti-islanding (switch off mains -> inverter stops export) | works | [R] |
| 11 | Documents: KSEB LT test-cum-completion certificate signed by supervisor + contractor + consumer; as-built single-line diagram and conduit photos before plaster; earth test record; for > 15 m buildings / DG >= 10 kVA / HT the Inspectorate sanction | complete | [P] (S2a, S7, S8) |
| 12 | Periodic: earth resistance yearly (dry season); self-certified inspection every 5 years for <= 250 V | - | [P] (S7, S12d) |

---

## 12. Review of the current generator (`scripts/kbs/mep.py`) against the findings

| # | Current behaviour | Finding | Severity |
|---|---|---|---|
| 1 | `three = connected > 5000` with sockets at 60/500 W | Threshold and socket convention agree with KSEB practice; keep, but name it the KSEB connected load and compute a separate design load | keep / clarify |
| 2 | Three-phase incomer text says a 100 mA S-type RCCB at the meter board "+ 30 mA on socket/wet/outdoor groups" | CEA Reg. 44 wants the domestic installation behind <= 30 mA; lighting circuits also need it | fix |
| 3 | 6 A socket circuits get a fixed `load_w` of 480; 16 A circuits a fixed 1000 even with one outlet | Phase totals and demand are wrong | bug |
| 4 | Phase = circuit index mod 3 | Not load-balanced; an all-AC phase is possible | fix |
| 5 | Lighting circuit split by 10 points only | Also needs the 800 W cap and a minimum of two lighting circuits per dwelling | fix |
| 6 | All 6 A sockets at z = 0.3, including kitchen, work area and toilet | Counter sockets belong 150-230 mm above the counter; no low socket in a bathroom | fix |
| 7 | Switchboard z = 1.2; light z = 2.9; fan z = 2.7 regardless of storey height | 1.30 m; derive from level height (fan blade >= 2.4 m and 0.3 m below ceiling) | fix |
| 8 | Geyser in every toilet/bath, only placed if an external wall exists but always counted | Count and place consistently; tier-dependent | fix |
| 9 | AC circuit "20 A SP", geyser "16 A DP", wire sizes | Consistent with the IS 4648 draft; choose AC MCB by tonnage from `hvac.rooms` | refine |
| 10 | EV always 3.3 kW when a porch exists, counted at 100 % in connected load | Forces three-phase on most houses; make it `services.ev` = none / conduit / 3.3 / 7.4 | fix |
| 11 | Service cable strings "2-core 6 sq mm Cu armoured" / "4-core 10 sq mm Cu armoured" | KSEB supplies the service line; consumer mains should be sized from maximum demand | fix |
| 12 | Earthing string fixed at 2 pits | Derive: 1-ph 1 (recommend 2), 3-ph 2, + LPS and solar pits | refine |
| 13 | No TV, data, bell, two-way, outdoor, pump position, inverter, SPD, meter board, earth pits as points | Add types so the 3D model and BOQ see them | add |
| 14 | Demand factors hand-set (0.8 / 0.4 / 0.5 / 0.7 / 0.4) | Replace with the NBC-attributed rules in 2.7, labelled | refine |
| 15 | Assumption text cites "NBC 2016 Part 8" only | Add CEA 2023, G.O.(P) 4/2023, IS 4648 draft, KSEB 5 kW, tier used | docs |

---

## 13. Proposed changes (precise)

### 13.1 Data tables

```python
# tier in plan["services"].get("electrical_tier", "standard")
# tuple: light, fan, s6, s16, ac, exhaust, geyser, tv, data, usb, twoway
ELEC = {
 "standard": {
  "living": (4,2,6,1,0,0,0,1,1,1,1), "dining": (2,1,3,1,0,0,0,0,0,0,0), "family": (3,1,4,1,0,0,0,1,1,1,1),
  "kitchen": (3,1,4,3,0,1,0,0,0,0,0), "work_area": (1,0,2,2,0,0,0,0,0,0,0),
  "bedroom": (2,1,4,1,0,0,0,0,1,1,1), "master_bedroom": (3,1,5,1,1,0,0,1,1,2,1),
  "toilet": (2,0,1,0,0,1,1,0,0,0,0), "bath": (2,0,1,0,0,1,1,0,0,0,0),
  "office": (2,1,5,1,0,0,0,0,2,1,0), "pooja": (1,0,1,0,0,0,0,0,0,0,0),
  "hall": (2,1,1,0,0,0,0,0,0,0,1), "lobby": (2,1,1,0,0,0,0,0,0,0,1), "stair": (2,0,0,0,0,0,0,0,0,0,1),
  "sitout": (2,1,1,0,0,0,0,0,0,0,0), "porch": (2,0,1,1,0,0,0,0,0,0,0), "balcony": (1,0,1,0,0,0,0,0,0,0,0),
  "terrace": (2,0,1,0,0,0,0,0,0,0,0), "store": (1,0,1,0,0,0,0,0,0,0,0),
  "utility": (1,0,1,2,0,0,0,0,0,0,0), "laundry": (1,0,1,2,0,0,0,0,0,0,0), "dressing": (1,0,1,0,0,0,0,0,0,0,0),
 },
 # "budget" and "premium": rows of section 6.2
}
# AC count now comes only from services.ac_rooms (default: master_bedroom); other AC_TYPES rooms get an
# "ac_provision" point (conduit + box) that is drawn and costed but carries no load.

# Named points added per building (section 6.3), each with its own type so 3D/BOQ can see them:
APPLIANCE_POINTS = {
  "kitchen":   ["fridge16", "mixer16", "hob16", "oven16", "chimney6", "ro6"],          # premium adds "dishwasher16"
  "work_area": ["washer16", "grinder6"], "utility": ["washer16"], "laundry": ["washer16"],
}
SITE_POINTS = ["meter_board", "earth_pit", "bell_push", "bell", "gate_light", "outdoor_socket",
               "pump", "pump_starter", "inverter", "spd", "elv_cabinet", "cctv", "wifi_ap", "ev", "solar_acdb"]
```

### 13.2 Load assumptions

```python
# Two wattage sets. "kseb" reproduces how the licensee counts connected load (Supply Code 2005 definition:
# empty 6 A plug 60 W, empty 16 A plug 500 W, named appliances at rating) - confirm against Supply Code 2014.
# "design" is used for circuit loading and demand (NEC/NBC teaching values).
WATT_KSEB   = {"light": 15, "fan": 60, "s6": 60,  "s16": 500,  "exhaust": 40, "tv": 60, "usb": 0}
WATT_DESIGN = {"light": 15, "fan": 75, "s6": 100, "s16": 1000, "exhaust": 40, "tv": 150, "usb": 15}
APPLIANCE_W = {"ac_0.8": 900, "ac_1.0": 1100, "ac_1.5": 1600, "ac_2.0": 2100, "geyser": 2000, "fridge16": 250,
               "mixer16": 750, "hob16": 2000, "oven16": 2000, "dishwasher16": 1800, "washer16": 500,
               "chimney6": 200, "ro6": 60, "grinder6": 300, "pump_0.5hp": 370, "pump_1hp": 750,
               "ev_3.3": 3300, "ev_7.4": 7400, "inverter_charge": 500}
```

### 13.3 Demand (maximum demand in W) - NBC-attributed rules of 2.7, flagged as secondary

```python
def max_demand(loads):                      # loads: dict of lists of design watts per point
    d  = 0.66 * (sum(loads["light"]) + sum(loads["fan"]) + sum(loads["exhaust"]))
    sk = sorted(loads["s6"] + loads["s16"] + loads["tv"] + loads["small_appliance"], reverse=True)
    d += (sk[0] if sk else 0) + 0.40 * sum(sk[1:])                    # largest 100 %, rest 40 %
    ck = sum(loads["cooking"])                                        # hob + oven
    d += min(ck, 2300) + 0.30 * max(0, ck - 2300)                     # 10 A + 30 % of balance
    mt = sorted(loads["ac"] + loads["pump"], reverse=True)            # motor loads
    d += sum(w * f for w, f in zip(mt, [1.0, 0.8] + [0.6] * len(mt)))
    d += sum(loads["geyser"])                                         # thermostatic storage: no diversity
    d += sum(loads["ev"])                                             # continuous load: 100 %
    return d
# Report: connected (KSEB), connected (design), maximum demand, demand/connected ratio (warn if outside 0.35-0.75).
```

### 13.4 Single / three-phase rule

```python
kseb_kw = connected_kseb / 1000
three = (kseb_kw > 5.0                                   # KSEB: single-phase up to 5000 W
         or any(p["type"] == "ev" and p["kw"] > 5 for p in pts)
         or services.get("solar_kw", 0) > 5              # single-phase prosumers were capped at 5 kW (2020 regs)
         or services.get("three_phase_motor") or services.get("lift"))
if kseb_kw > 100:    notes.append("Above the LT limit (100 kVA) - HT supply and transformer; Electrical Inspectorate approval.")
elif kseb_kw >= 50:  notes.append("50 kVA or more: dedicated transformer/space was required under the Supply Code - confirm with KSEB.")
if 4.5 <= kseb_kw <= 5.5:
    notes.append("Connected load is within 10 % of the 5 kW single/three-phase line: review EV, geyser and AC counts; "
                 "three-phase costs more in fixed charges and connection fee.")
```

### 13.5 Circuit grouping and MCB / wire selection

```python
RULES = {  # type: (max_points, max_watts, mcb, curve, poles, cu_sqmm)
 "lighting": (10, 800, 6, "B", "SP", 1.5),        # lights + fans + exhaust + bell; >= 2 circuits per dwelling,
                                                  # each floor's rooms alternated between two circuits
 "s6":       (8, 800, 10, "B", "SP", 2.5),        # 6 A sockets + TV + USB + chimney/RO/grinder
 "power16":  (2, 3000, 16, "B", "SP", 2.5),       # general 16 A + fridge/mixer/washer (non-heater)
 "kitchen_dedicated": (1, 3000, 16, "B", "SP", 2.5),  # hob, oven/OTG, dishwasher, heater-type washer
 "ac":       (1, 5000, None, "C", "SP", 4.0),     # mcb = 16 if tr <= 1.0 else 20 if tr <= 2.0 else 25
 "geyser":   (1, 3000, 16, "B", "DP", 2.5),       # 20 A + 4 sq mm when 3 kW or run > 20 m
 "pump":     (1, 1500, 10, "C", "SP", 2.5),       # + DOL starter / MPCB + level controller
 "ev_3.3":   (1, 3300, 20, "C", "DP RCBO Type A 30 mA", 4.0),
 "ev_7.4":   (1, 7400, 40, "C", "DP + Type A 30 mA RCD (6 mA DC detection in EVSE) or Type B", 6.0),
 "outdoor":  (8, 800, 10, "B", "DP RCBO 30 mA", 2.5),   # gate, garden, porch/sit-out sockets
 "inverter_in": (1, 1500, 16, "C", "DP", 2.5),
 "sdb_feed": (None, None, "by demand", "C", "DP/4P", "4 (<=5 kW), 6 (5-7 kW), 10 (7-10 kW) or 4-core 6"),
}
AMPACITY = {1.5: 14, 2.5: 19, 4.0: 25, 6.0: 32, 10.0: 44, 16.0: 59}       # rule-of-thumb, in conduit
MV_A_M   = {1.5: 29, 2.5: 18, 4.0: 11, 6.0: 7.3, 10.0: 4.4, 16.0: 2.8}

def make_circuits(points_of_type, rule):
    n = max(ceil(len(pts) / rule.max_points), ceil(sum(w) / rule.max_watts))
    split pts into n groups by room adjacency (not arbitrary order); load_w = actual sum of design watts
    run_m = manhattan distance DB -> farthest point + 2 x (ceiling height - point height) ; x 1.15 routing factor
    Ib = load_w / 230 ; vd_pct = MV_A_M[size] * Ib * run_m / 1000 / 230 * 100
    while vd_pct > 3 or AMPACITY[size] < mcb: size = next size up
```

Phase allocation (three-phase): greedy largest-first.

```python
for c in sorted(circuits, key=lambda c: -c.demand_w):
    c.phase = min("RYB", key=lambda p: phase_load[p]); phase_load[c.phase] += c.demand_w
# constraints: the two lighting circuits of a floor on different phases; ACs spread round-robin first;
# all inverter-backed circuits on ONE phase (the inverter's input phase).
```

### 13.6 DB architecture output (replace the incomer strings)

```python
main_A = next(r for r in (32, 40, 63, 80, 100) if r >= 1.25 * I_demand_worst_phase)
db = {
 "meter_board": {"at": "gate side / front boundary wall", "z": 1.6, "items": ["KSEB meter", f"{main_A} A {'4P' if three else 'DP'} MCB"]},
 "main_db": {
   "incomer": f"{main_A} A {'4P' if three else 'DP'} isolator/MCB",
   "spd": ("Type 1+2" if lps or overhead_service else "Type 2") + (" 3P+N" if three else " 1P+N"),
   "rccb_groups": [  # every final circuit sits under one 30 mA group
     {"name": "lighting/6 A", "device": "40 A 2P 30 mA", "per_phase": three},
     {"name": "power/kitchen/AC/geyser", "device": "40 A 2P 30 mA Type A", "per_phase": three},
     {"name": "outdoor + pump", "device": "RCBO 30 mA per circuit"},
     {"name": "EV", "device": "RCBO Type A 30 mA"},
   ],
   "upstream_rcd": "optional 100/300 mA S-type 4P at the meter board for fire protection (not a substitute)",
   "ups_section": {"input": "16-20 A C DP", "output": "separate neutral bar + 30 mA RCCB", "circuits": inverter_circuits,
                   "changeover": "inverter internal / manual DP bypass switch", "phase_colour": "brown or grey"},
   "phase_selector": three and "optional, essential section only, behind its own RCCB and neutral",
   "ways": ceil(1.25 * ways_used),
 },
 "sdb": [{"level": l, "feed": "4-core 6 sq mm Cu + E" if three else "2 x 6 sq mm + E", "rccb": "30 mA 2P per phase"} for l in upper_levels],
}
# Inverter circuit list (default): one lighting circuit per floor, all fans, router/ELV cabinet, TV point,
# one 6 A socket per bedroom, bell. Cap at 800-1000 VA unless services.inverter_va says otherwise.
```

### 13.7 Earthing, SPD, lightning items

```python
pits = 1 if not three else 2                      # CEA Reg. 18 / 43(vii); recommend 2 even for single-phase
if lps:   pits += n_down_conductors               # 1 for the first 100 sq m + 1 per extra 300 sq m, or perimeter/30 m
if solar: pits += 2                               # array/DC + lightning arrester (trade practice), all bonded
lps = (height > 15) or services.get("lps") or site.get("exposed") or solar or district in LIGHTNING_HOTSPOTS
# place pits: >= 1.5 m from building, >= 3 m apart (2 m minimum), clear of well / septic / soak pit / sump
# (reuse the KMBR distance check geometry), on the meter-board side.
earth = {"electrode": "40 mm GI pipe 2.5-3 m in treated pit with chamber (IS 3043) or 600x600x3.15 mm Cu plate",
         "target_ohm": 5, "main_earth_conductor": "8 SWG Cu or 25x3 mm GI strip to main DB earth bar",
         "bonding": ["water pipe (if metallic)", "solar structure", "LPS", "geyser bodies", "pump"]}
```

### 13.8 Mounting heights for the 3D model (`z` in metres; `H` = storey clear height)

```python
Z = {"switchboard": 1.30, "s6": 0.30, "s16": 0.30, "s6_counter": 1.10, "s16_counter": 1.10, "s6_bedside": 0.75,
     "s6_table": 0.90, "tv": 1.10, "data": 0.30, "usb": 0.75, "fridge16": 0.45, "washer16": 1.05, "mixer16": 1.10,
     "hob16": 1.10, "oven16": 1.10, "dishwasher16": 0.45, "chimney6": 2.10, "ro6": 1.50, "grinder6": 1.10,
     "ac_point": 2.25, "ac_provision": 2.25, "geyser": 2.10, "bath_socket": 1.30, "exhaust": 2.35,
     "wall_light": 2.40, "mirror_light": 1.95, "db": 1.60, "meter_board": 1.60, "bell_push": 1.30, "bell": 2.20,
     "twoway": 1.30, "outdoor_socket": 0.45, "gate_light": 2.00, "pump_starter": 1.50, "ev": 1.10,
     "inverter": 0.45, "solar_acdb": 1.50, "spd": 1.60, "elv_cabinet": 1.80, "wifi_ap": "H", "cctv": "H - 0.2",
     "earth_pit": 0.0}
z_light = H - 0.05
z_fan   = max(2.40, min(H - 0.30, 2.75))          # warn if H < 2.75 (blade clearance cannot be met)
```

Placement rules to add:
- kitchen/work-area sockets go on walls that carry a counter (from `07_interiors/furniture_layout.json` when
  present, else the longest wall without a door) at `s*_counter` height;
- bedroom: one `s6_bedside` each side of the bed wall, a `twoway` pair (door + bedside);
- toilet/bath: the 6 A socket becomes `bath_socket` on the wall farthest from the shower fixture, and is
  dropped when no wall point is at least 0.6 m + 1.2 m from the shower; geyser at least 1.0 m from the shower;
  the room's switchboard is placed on the corridor side of the door;
- stair: `twoway` at the bottom and the top landing; lights at each landing;
- `meter_board` on the front boundary/gate-side external wall; `db` not on a wet-room wall, not behind a door
  swing, 1.0 m clear in front;
- `ev` on the porch wall nearest the DB, `z >= 0.8`;
- outdoor points get `ip: "IP55"`; bathroom lights `ip: "IP44"`.

### 13.9 Validation checks a script can run

| ID | Check | Level |
|---|---|---|
| V01 | lighting circuit: points <= 10 and design watts <= 800 | error |
| V02 | dwelling has >= 2 lighting circuits; each floor's lights on >= 2 circuits | warn |
| V03 | power circuit: <= 2 outlets and <= 3000 W | error |
| V04 | AC, geyser, hob/oven >= 2 kW, heater washer/dishwasher, pump, EV each on a dedicated circuit | error |
| V05 | MCB rating >= design current and <= cable ampacity (table 13.5) | error |
| V06 | voltage drop: > 3 % warn, > 5 % error | warn/error |
| V07 | every final circuit under a <= 30 mA RCD group; no group with more than about 8 circuits or 10 mA estimated standing leakage | error/warn |
| V08 | KSEB connected load <= 5.0 kW when supply is single-phase; note when within 10 % of the line | error/warn |
| V09 | three-phase: each phase within 20 % of the mean demand; no phase holds all ACs | warn |
| V10 | all inverter-backed circuits on one phase, in the UPS section, with neutral not shared | error |
| V11 | no socket/switch inside bathroom zones (within 0.6 m horizontally of the shower/tub zone, below 2.25 m); geyser >= 1.0 m from shower | error |
| V12 | counter sockets >= 0.15 m above counter; low sockets >= 0.23 m; switchboards 1.25-1.35 m | warn |
| V13 | fan: `H - 0.30 >= 2.40`; fan not within 0.3 m of a ceiling light or beam in plan | warn |
| V14 | DB: 1.0 m clear in front, not in wet room, not within 2.5 m of a washing unit | warn |
| V15 | earth pits: count per 13.7, >= 1.5 m from building, >= 2 m apart, clear of well/septic/soak pit | warn |
| V16 | SPD present; Type 1+2 when `lps` or overhead service | warn |
| V17 | Inspectorate flags: height > 15 m; DG >= 10 kVA; solar > 50 kWp; HT/transformer; lift; assembly occupancy | note |
| V18 | KMBR flags: built-up > 500 sq m (A1/A2/C/D) -> solar kW = factor x area (Rule 77, Table 19) and solar water heater (Rule 78); parking required -> EV provision (Rule 29(12)) | note |
| V19 | solar: single-phase inverter <= 5 kW; solar kW <= 20 kW for domestic net metering; > 10 kW note grid support charge | note |
| V20 | EV 7.4 kW on single-phase supply -> needs three-phase or load management | error |
| V21 | conduit fill per CPWD Table I for the wires in each run (20 mm: max 5 x 1.5 or 3 x 4 sq mm on bends 4/2) | warn |
| V22 | lux estimate per room `lights x lumens x 0.4 / area` against section 9 targets | note |
| V23 | each room with a door has a switchboard on the latch side, 150-200 mm from the frame | warn |
| V24 | points clash with furniture (wardrobe covering a socket, bed head without sockets, TV wall without TV point) | warn |

### 13.10 BOQ additions (`rates/kerala_rates.csv`, category "B Electrical")

Rates are **unsourced placeholders** to be replaced by local quotes or the Kerala PWD/CPWD E&M schedule.

| Code | Item | Unit | Quantity from |
|---|---|---|---|
| E01 | Light / fan / exhaust / bell point wiring, 1.5 sq mm FRLS in concealed PVC conduit, modular switch | no | counts |
| E02 | 6 A socket point (incl. TV-power, chimney, RO) | no | counts |
| E03 | 16 A power point on 2.5 sq mm | no | counts |
| E04a | AC point, 4 sq mm dedicated circuit with 20 A DP starter/socket | no | `ac` |
| E04b | AC provision only (conduit, box, drain sleeve) | no | `ac_provision` |
| E04c | Geyser point, 2.5 sq mm dedicated, 16-20 A DP switch with indicator | no | `geyser` |
| E04d | Kitchen dedicated appliance point (hob / oven / dishwasher) | no | appliance points |
| E05a | Main DB, TPN or SPN, with incomer, RCCB groups and MCBs as scheduled | no | 1 |
| E05b | Sub DB per upper floor | no | levels - 1 |
| E05c | RCCB 30 mA 2P (40 A) / RCBO | no | `rccb_groups` |
| E05d | SPD Type 2 (or Type 1+2), 1P+N / 3P+N, with backup MCB | set | 1 |
| E06a | Meter board, weatherproof, with main switch | no | 1 |
| E06b | Consumer mains meter board to main DB (size by demand) in conduit / armoured underground | m | route length |
| E06c | Sub-main to each SDB | m | route length |
| E06d | KSEB service connection charge (per kW slab, section 1.4) + security deposit | ls | KSEB kW |
| E07a | Earth pit, GI pipe/plate electrode with chamber and backfill | no | `pits` |
| E07b | Earth conductor, 8 SWG Cu / GI strip, pit to DB and inter-pit | m | route |
| E07c | Equipotential bonding (geysers, pipes, solar structure) | ls | 1 |
| E08a | EV charging point complete (3.3 kW: 4 sq mm, RCBO Type A, industrial socket; 7.4 kW: 6 sq mm, wallbox by owner) | no | `ev` |
| E08b | EV conduit provision only (25 mm with pull wire, DB way reserved) | m | route |
| E09 | Two-way switching pair | no | `twoway` |
| E10 | Inverter wiring: separate UPS section, neutral bar, changeover/bypass, 16 A point | ls | 1 |
| E11 | Pump point with DOL starter, level controller and float sensors, underground conduit | no | 1 |
| E12 | Outdoor / gate lighting point incl. underground 25 mm conduit and IP65 fitting | no | outdoor points |
| E13 | Outdoor IP55 socket | no | counts |
| E14 | Data point, Cat6 home-run in separate conduit, faceplate | no | `data` + APs |
| E15 | TV / DTH coax point (RG6) | no | `tv` |
| E16 | CCTV conduit + Cat6 to eave point | no | `cctv` |
| E17 | Video door phone / bell conduit gate to house | m | route |
| E18 | ELV cabinet with patch panel and power | no | 1 |
| E19 | Ceiling fan hook (12 mm MS U-rod) and fan box cast in slab | no | `fan` |
| E20 | Lightning protection: air terminals, down conductor, test joint, dedicated pit | set | if `lps` |
| E21 | Rooftop solar provision: 2 x 25 mm conduits terrace to DB, ACDB space, earth | ls | 1 |
| E22 | Rooftop solar PV system on-grid, net of subsidy shown separately | kWp | `services.solar_kw` |
| E23 | Light fittings (LED), fans (BLDC option), exhaust fans | no | counts |
| E24 | Testing, commissioning, completion certificate and as-built drawings | ls | 1 |
| E25 | Generator / phase-selector changeover (optional) | no | services |

### 13.11 Text changes to the role and the skill (for the coordinator to apply)

- `mep-layouts/SKILL.md` sizing basis: lighting circuits "up to 10 points **or 800 W**, at least two per house";
  state the two load bases (KSEB connected load vs design load); "every circuit behind a 30 mA RCD (CEA Reg. 44)";
  add `services.electrical_tier`, `services.ev`, `services.solar_kw`, `services.inverter_va`.
- `electrical-engineer.md` review list: add Inspectorate triggers (15 m, DG 10 kVA, solar 50 kWp), KMBR Rule
  77/78/29(12) triggers, bathroom zone check, RCD grouping and neutral segregation for the inverter section,
  SPD type selection, test checklist of section 11, and the 5 kW borderline review.

---

## 14. Items not verified from a primary source

1. **Kerala Electricity Supply Code 2014** (reg. 8 voltage/load limits, connected-load definition and plug-point
   convention, meter location, test-report clause, transformer threshold) and its 2015-2024 amendments -
   KSEB-hosted PDFs could not be opened. The 5 kW single-phase line is confirmed only by the KSEB FAQ and the
   2005 Code; the 100 kVA LT ceiling only by the 2005 Code and a PSC answer key.
2. KSEB dimensional standards for **meter board position/height** and **service wire sizes and maximum length**
   (only the 35 m weatherproof allowance in the online procedure was seen).
3. The per-kW **service connection charges** effective 12 Oct 2026 - from a trade summary whose
   domestic/non-domestic labels look unreliable; read the KSERC order (OP 34/2026).
4. **IS 732:2019** text: voltage-drop limits (3 % / 5 %), cable current ratings (Annex T), bathroom zone
   dimensions and IP ratings, SPD clause 5.3.5, RCD trip-time values. Bathroom zones here are the IEC
   60364-7-701 ones.
5. **SP 30:2023 (NEC 2023)** and **NBC 2016 Part 8 Section 2**: the diversity table and points tables are from
   secondary sources and the 2011 edition; residential lux values from NBC/SP 72 not read.
6. **IS 4648 revision** is a preliminary BIS draft (ETD 20 (26516), comments closed 9 Oct 2024); its point
   tables and the "8 points or 1000 W" lighting limit may change.
7. **CEA 2023 final text**: read from a slide-hosted copy and the 2022 draft; regulation numbers differ between
   the two (EV: draft 122-128, final 123-128; solar: draft 134-139, final 121). The RCD Type A wording for EV
   and the IP ratings for solar were seen only in the draft.
8. **KSERC RE Regulations 2025** final text: net-metering ceilings and the grid support charge are from press
   reports; battery/storage conditions, single-phase inverter cap, transformer cap and settlement rules in the
   final text were not read.
9. **Ministry of Power EV charging guidelines 2024** (file not retrievable) and any Kerala notification of the
   number of EV points under KMBR Rule 29(12).
10. Whether KMBR Rule 77's 400 sq m single-family trigger survives the 2025 amendment; KPBR equivalents.
11. Kerala rules on **lift licensing** and the exact list of schemes needing prior **scheme approval** from the
    Electrical Inspectorate.
12. **IS/IEC 62305-2 risk assessment** inputs for Kerala (ground flash density by district) - only press
    reporting of the CUSAT hotspot study was found.
13. **SPD selection** values (IEC 60364-5-534 / IS 732) and AFDD product standard reference.
14. **Costs**: no Kerala PWD/CPWD schedule rate, wire coil price list or Kerala per-point material rate was
    retrieved; the electrician day-wage figure found looks too low; the repo's rates remain placeholders.
15. Appliance wattages (BLDC fan 28-35 W, AC input power by tonnage) are trade values, not BEE-table values.
16. Solar roof-area rule (8-10 sq m/kWp) and ELV separation distances are trade figures.

---

## 15. Sources

| Id | Title | URL | Clause / table used |
|---|---|---|---|
| S1 | KSEB - Frequently Asked Questions (new connections) | https://kseb.in/index.php/sbufaq/eyJpdiI6IlYzZUcwTy9EMWcwQVRqZS80WERQN3c9PSIsInZhbHVlIjoia0xieVBORGNZSkF2UWZEbk9LUEY1dz09IiwibWFjIjoiY2VkMjQ0NjNkMWY2OTFmMTEyMTU3MzY3Nzc0ZDg4ZmQ2MzZhYzVjZGNkNzdjNzg2NzU1OTJkOWNkYTRhOTc1ZCIsInRhZyI6IiJ9 | single-phase up to 5000 W; meter rent |
| S2 | KSEB Web Self Service - Getting a domestic connection | https://wss.kseb.in/selfservices/ncs | documents, 200 m + 35 m, fee |
| S2a | KSEB WSS - forms list (LT Test cum Completion Certificate) | https://wss.kseb.in/selfservices/ncForms | forms |
| S2b | KSEB WSS - connected load change / other services | https://wss.kseb.in/selfservices/otherServices | completion certificate + test report, load sketch |
| S3 | Kerala Electricity Supply Code 2005 (Indian Kanoon copy) | https://future.indiankanoon.org/doc/64023817/ | cl. 2(1)(l), 4(5), 8(5) |
| S4 | "Electricity law made simple" (2010 article on the 2005 Code) | https://www.lawyersclubindia.com/articles/electricity-law-made-simple-2912.asp | high-rise 50 kVA |
| S5 | KSEB Tariff Revision Circular 2025-2027 (third-party mirror) | https://anwarbio.github.io/kseb-bill-calculator/Tariff%20Revision%20Circular%202025-2027-17429697391004759589.pdf | LT-I tables, ToD, LT-X |
| S6 | SolarQuarter - KSERC approves per-kW / per-kVA charges for new connections from 12 Oct 2026 | https://solarquarter.com/2026/09/24/kserc-approves-standardized-per-kw-and-per-kva-charges-for-new-connections-from-october-12-in-kerala/ | charges |
| S7 | Govt of Kerala G.O.(P) No. 4/2023/Power, 18.09.2023 (S.R.O. 1026/2023) | https://jameskutty.info/dept/go_4_23.pdf | Reg. 32/34/38/45 thresholds |
| S7a | Govt of Kerala G.O.(P) No. 22/2013/PD (S.R.O. 424/2013) - earlier notification | https://jameskutty.info/dept/rules_kerala.pdf | history |
| S8 | Kerala State Electricity Licensing Board Rules 2020 | https://www.legitquest.com/act/kerala-state-electricity-licensing-board-rules-2020/E0EB | r. 2, 11-14, 27-30 |
| S9 | Govt of Kerala G.O.(P) No. 3/2023/Power, 17.06.2023 (solar > 50 kWp inspection) | https://jameskutty.info/dept/solargo.pdf | amendment |
| S10 | Kerala PSC - answer key, "Functions of Electrical Inspectorate" paper | https://keralapsc.gov.in/sites/default/files/2022-11/functions_of_electrical_inspectorate.pdf | secondary |
| S12 | CEA (Measures relating to Safety and Electric Supply) Regulations 2023 - notification page | https://cea.nic.in/notification/central-electricity-authority-measures-relating-to-safety-and-electric-supply-regulations-2023/?lang=en | - |
| S12a | CEA Draft Safety Regulations 2022 (for comments) | https://cea.nic.in/wp-content/uploads/regulations_cpt/2022/06/Draft_Safety_Regulations_2022_for_public_comments.pdf | Reg. 17, 18, 35, 38, 39, 43-45, 62 |
| S12b | same draft - EV and solar chapters | (same URL) | Reg. 122-128, 134-139 |
| S12c | CEA Safety Regulations 2023 final (slide-hosted copy) - EV / solar chapters | https://www.slideshare.net/slideshow/cea-safety-regulations-2023pdf/264347006 | Reg. 121, 123-128 |
| S12d | same copy - general provisions | (same URL) | Reg. 15-18, 37, 38, 43, 44 |
| S13 | BIS preliminary draft, "Guide for Electrical Layouts in Residential Buildings", revision of IS 4648, Doc ETD 20 (26516) P | https://services.bis.gov.in/tmp/PETD25426516_09092024_1.pdf | cl. 5.5, 6.2, 9.2; Tables 2-4 |
| S14 | CPWD General Specifications for Electrical Works, Part I Internal, 2013 | https://dgll.nic.in/sites/default/files/2023-06/CPWD%20%E0%A4%95%E0%A5%87%20General%20Specifications%20for%20Electrical%20Works%20%28Part-1%20Internal%29%202013_compressed.pdf | cl. 3.5, 3.10-3.21, 4.2, Table I, ch. 8, ch. 16, App. G |
| S15 | KSERC (Renewable Energy and Net Metering) Regulations 2020 | https://ekiran.kseb.in/public/documents/KSEB_Regulations_2020.pdf | reg. 13-16, 20-21 |
| S15a | KSEB Solar Rooftop Portal FAQs | https://ekiran.kseb.in/public/faqs | capacity, meters, yield |
| S16 | Bharat Skills (DGT) - Electrician Trade Theory, Week 26 (wiring estimation; quotes NEC/BIS tables) | https://blendedlearning.bharatskills.gov.in/pluginfile.php/29860/mod_resource/content/1/Electrician%20TT%2C%20Week%20-%2026.pdf | sub-circuit rules, point tables, assumed loads |
| S17 | IS 3043:1987 Code of practice for earthing | https://law.resource.org/pub/in/bis/S05/is.3043.1987.pdf | cl. 8.5-8.8, 9.2, 12.2, 18, Table 4, 7, 9 |
| S18 | Electrical Notes - demand / diversity factor quick reference | https://electricalnotesinenglish.blogspot.com/2020/10/demand-diversity-factor-value-quick.html | household diversity table (attributed to NBC) |
| S19 | InfraLens - IS 732 digest | https://infralens.in/code/IS-732 | secondary |
| S20 | Kerala Municipality Building (Amendment) Rules 2025, S.R.O. 1240/2025 | https://buildingpermit.lsgkerala.gov.in/Content/Rules/KBR2025.pdf | r. 22(5), 29(12), 42, 76, 77 Table 19 |
| S20a | Kerala Municipality Building Rules 2019 (with 2020 amendments) | https://buildingpermit.lsgkerala.gov.in/Content/Rules/2019_kmbr.pdf | r. 29(12), 77, 78, 80-81 |
| S21 | SP 30:2011 National Electrical Code (Part 1 Sections 15-17) | https://law.resource.org/pub/in/bis/S05/is.sp.30.2011.pdf | Sec. 15 cl. 9, 12; Sec. 16 |
| S22 | InfraLens - NBC 2016 Part 8 digest | https://infralens.in/code/NBC-2016-Part-8-2016 | secondary |
| S23 | Houseyog - electrical switchboard height chart (2026) | https://www.houseyog.com/blog/electrical-switchboard-height-in-india-standard-placement-for-switches-sockets/ | trade heights |
| S24 | ev.care - EV home charging electrical wiring (India) | https://ev.care/blog/ev-home-charging-electrical-wiring-india | cable sizes, RCD type |
| S25 | Studio Matrx - home backup power guide | https://www.studiomatrx.org/guides/home-backup-power-guide-india | inverter practice |
| S26 | Studio Matrx - home ELV systems / structured cabling guides | https://www.studiomatrx.org/guides/home-elv-systems-guide-india ; https://www.studiomatrx.org/guides/structured-cabling-home-networking-india | ELV practice |
| S27 | Onmanorama - thunderstorms and lightning in Kerala (15 Oct 2026) | https://www.onmanorama.com/news/kerala/2026/10/15/northeast-monsoon-understanding-thunderstorms-and-lightning-in-kerala-live.html | hotspot districts |
| S28 | IS 3646 (Part 1):1992 Interior illumination | https://law.resource.org/pub/in/bis/S05/is.3646.1.1992.pdf | Table 1 |
| S29 | BioEnergy Times - KSERC notifies RE Regulations 2025 | https://bioenergytimes.com/kerala-state-electricity-regulatory-commission-notifies-kserc-regulations-2025/ | limits, grid support charge |
| S30 | SolarQuarter - KSERC draft RE Regulations 2025 | https://solarquarter.com/2025/07/07/kserc-introduces-new-renewable-energy-regulations-for-2025-with-focus-on-metering-storage-and-decentralized-power-in-kerala/ | draft position |
| S31 | PIB - PM Surya Ghar: Muft Bijli Yojana | https://pib.gov.in/PressReleasePage.aspx?PRID=2010674 | subsidy slabs |
| S32 | Ministry of Power - EV charging infrastructure guidelines 2024 (BEE copy, not retrievable) | https://beeindia.gov.in/sites/default/files/Guidelines%20and%20Standards%20for%20EVCI%20dated%2017-09-2024_compressed.pdf | not read |
| S33 | K. Jasons - cost of electrical items (Kerala) | https://kjasons.com/?p=2630 | per-point labour |
| S34 | Houseyog - electrical wiring cost per sq ft in India (2026) | https://www.houseyog.com/blog/electrical-wiring-cost-per-sq-ft-in-india-complete-guide/ | per sq ft |
| S35 | InfraLens - construction cost, Kochi 2026 | https://www.infralens.in/knowledge/construction-cost-kochi-kerala-2026 | electrical share, wage |
| S36 | GreentechLead - rooftop solar in Kerala 2026 | https://greentechlead.com/?p=56151 | system prices, yield |
| S37 | Bluebird Solar - solar panel price in Kerala 2026 | https://bluebirdsolar.com/blogs/all/solar-panel-price-in-kerala | system prices |

Not opened (blocked or paid), to consult directly: Kerala Electricity Supply Code 2014 and amendments
(`wss.kseb.in/selfservices/ncForms` lists them), IS 732:2019, SP 30:2023, NBC 2016 Part 8, IS 3043:2018,
IS/IEC 62305, IS 12640, IS/IEC 60898-1, IS 694, IS 17017, KSERC RE Regulations 2025 (kserc.org).
