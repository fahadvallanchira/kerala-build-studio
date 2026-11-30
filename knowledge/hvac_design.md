# HVAC, ventilation, thermal comfort and passive cooling for Kerala homes and small buildings

Research date: 2026-11-20. Purpose: make `scripts/kbs/mep.py` (HVAC part), the `hvac-fire-engineer` role and the
`mep-layouts` skill more accurate. Everything here is preliminary-design guidance, not a substitute for an ISHRAE
heat-load calculation or a licensed engineer.

**Evidence labels used throughout**

| Label | Meaning |
|---|---|
| **[P]** | Primary regulation / standard / gazette / peer-reviewed measurement, read in this session |
| **[P*]** | Primary document, but read through OCR or a partial extract - re-check the number in the original |
| **[S]** | Secondary source (trade article, manufacturer page, compiled table that cites a code) |
| **[R]** | Industry rule of thumb |
| **[D]** | Derived here by calculation from the cited inputs (method shown) |
| **[U]** | Unverified - from general engineering knowledge, no source read in this session |

Headline corrections to what the repo currently says are collected in section 10.1.

---

## 1. Kerala climate design conditions

### 1.1 Outdoor design temperatures

| Station | Cooling DB / MCWB (0.4 %) | 1 % | 2 % | Humid design WB / MCDB (0.4 %) | Source |
|---|---|---|---|---|---|
| Thiruvananthapuram (8.5 N, 64 m) | 33.2 / 27.4 C | 32.7 / 26.2 | 32.3 / 25.7 | 27.7 / 31.6 C | ISHRAE handbook Table 1.2 (values in F, converted) [P*] |
| Thiruvananthapuram | 33.9 / 26.0 | 33.4 / 26.1 | 32.9 / 25.9 | monsoon 27.7 / 32.4 | IS 7896:2001 Table 1 (OCR, decimals restored) [P*] |
| Thiruvananthapuram | 34.2 / 26.2 | - | - | - | ASHRAE 2021 station data as compiled by LoadLens [S] |
| Kozhikode | 35.2 / 28.2 | - | - | - | same compilation; short record period [S] |
| Kochi | about 35 / 28 | - | - | - | same compilation; flagged there as an estimate, no station within 75 km [S] |
| Mangaluru (nearest northern coast proxy) | 34.4 / 24.9 (ASHRAE 2021) ; 33.9 / 24.4 (IS 7896) | | | monsoon 27.1 / 31.0 | [S] / [P*] |

IS 7896 lists only Thiruvananthapuram among Kerala stations (58 stations in all); Kochi and Kozhikode are absent [P*].

**Recommended script defaults [D]**

| Zone | Outdoor design | Indoor design | dT sensible | dW (kg/kg) |
|---|---|---|---|---|
| Coast and midland (below about 100 m) | 34 C DB, humidity ratio about 0.0214 (equals 30 C DB / 27 C WB monsoon air, or 35.2 / 28.2) | 25 C, 55 % RH (w = 0.0109) | 9 K | 0.0105 |
| Midland interior / Palakkad gap | 37 C DB | 25 C, 55 % | 12 K | 0.009 |
| Highland 600-1000 m (Wayanad plateau, Idukki mid slopes) | 30 C DB | 25 C, 55 % | 5 K | 0.004 |
| High range above 1200 m (Munnar class) | cooling not normally needed | - | - | - |

Humidity ratios were computed here from the DB/WB pairs with standard psychrometric equations: 33.2/27.4 -> 0.0207;
31.6/27.7 -> 0.0220; 35.2/28.2 -> 0.0213; indoor 25 C/55 % -> 0.0109 [D]. The latent difference stays near
0.010-0.011 kg/kg for most of the year on the coast, including the monsoon when sensible load is small - this is the
reason dehumidification, not temperature, governs comfort from June to November.

### 1.2 Monthly normals (1991-2020)

| Month | Kochi max / min C, RH % | Kozhikode max / min C, RH % (17:30) | Thiruvananthapuram max / min C |
|---|---|---|---|
| Jan | 31.9 / 23.1, 70 | 33.0 / 23.1, 64 | 31.5 / 22.2 |
| Mar | 32.9 / 25.4, 74 | 34.2 / 25.7, 68 | 32.6 / 24.1 |
| Apr | 33.2 / 25.6, 76 | 34.4 / 26.5, 70 | 32.6 / 24.9 |
| May | 32.5 / 25.5, 80 | 33.7 / 26.3, 74 | 31.6 / 24.7 |
| Jul | 29.9 / 23.7, 88 | 29.6 / 23.8, 87 | 29.2 / 23.1 |
| Oct | 30.8 / 24.0, 83 | 31.8 / 24.4, 78 | 29.9 / 23.3 |
| Dec | 31.8 / 23.3, 72 | 32.9 / 23.2, 66 | 31.0 / 22.6 |
| Annual rain | about 3015 mm | about 3012 mm | about 1830 mm |

Sources: Kochi - Climatestotravel 1991-2020 averages [S]; Kozhikode - IMD 1991-2020 normals as tabulated on Wikipedia
[S of P]; Thiruvananthapuram - Wikipedia "Geography of Thiruvananthapuram" table, whose source field is blank [S, weak].
Record highs at Kozhikode are 39.1-39.2 C in April-May [S of P].

Key patterns
- Diurnal range on the coast is small: about 5-8 K at Thiruvananthapuram by month (ISHRAE Table 1.3, 9.2-14.6 F) [P*];
  7-10 K from the normals above. A Kerala roof study describes the state as above 25 C with 70-90 % RH and a 5-8 K
  diurnal range [P, Joshima et al. 2021]. Night flushing therefore gives little; air movement and shading matter more.
- Hottest months are March-May (and December-February afternoons are still 31-33 C with strong sun on south walls).
- Midland interior is harsher: a monitored site at Nilambur (Malappuram) recorded 28-41 C outdoors and 32-95 % RH
  between mid-February and mid-May, a 13 K swing [P, Dili et al. 2010].
- Highlands: Wayanad station data for 2026 show minimum about 21 C and maxima a little above 30 C in September, with a
  34.4 C peak in April [S, Down To Earth 2026]. Munnar-class high ranges (about 1500 m) are cool enough that heating,
  condensation and damp are the design issues rather than cooling [U]. A lapse of roughly 6 K per 1000 m is a usable
  first estimate when no station data exist [U].

### 1.3 Sun at Kerala latitudes [D]

Noon solar altitude = 90 - |latitude - declination|.

| Latitude | 21 Jun | Equinox | 21 Dec | Sun passes overhead |
|---|---|---|---|---|
| 8.5 N (Thiruvananthapuram) | 75.0 from north | 81.5 from south | 58.0 from south | about 12 Apr and 31 Aug |
| 10.0 N (Kochi) | 76.5 from north | 80.0 from south | 56.5 from south | about 16 Apr and 27 Aug |
| 11.25 N (Kozhikode) | 77.8 from north | 78.8 from south | 55.3 from south | about 20 Apr and 23 Aug |
| 12.5 N (Kasaragod) | 79.0 from north | 77.5 from south | 54.0 from south | about 24 Apr and 19 Aug |

Consequences: the sun is north of the building from roughly mid-April to late August, so north walls and windows need
a (shallow) shade; the roof takes the largest load in the hottest months; east and west receive low sun all year
(altitude about 44 degrees three hours from noon, 29 degrees four hours from noon at the equinox).

### 1.4 Wind

- June-September: strong south-westerly to westerly monsoon flow that overrides the sea breeze [P, J. Earth Syst.
  Sci. 115(5) 2006 sea-breeze paper, citing west-coast observations].
- November-April: sea breeze (onshore, from the west) by day and land breeze (from the east) at night are the working
  winds on the coast [P, same]. October-February synoptic flow is north-easterly.
- Mean wind at Kochi is only about 6.5-9 km/h (1.8-2.5 m/s) in every month [S, Climatestotravel]; inland and in
  built-up plots it is lower. Design for low wind: do not rely on wind alone, always pair openings with ceiling fans.
- Practical orientation: openings on the west/south-west and east/north-east faces for through flow; because west is
  also the worst solar face, west openings should sit behind a verandah, deep roof overhang or screens.

---

## 2. Cooling-load calculation for homes

### 2.1 Envelope properties

**Walls (U in W/m2K)**

| Construction | U | Source |
|---|---|---|
| 115 brick, plastered both sides (internal partition) | 3.0 | SP 41 Table 8 [P*] |
| 230 (22.5 cm) burnt brick, plastered | 2.1 (SP 41: 2.13); measured 1.67 | SP 41 Table 8 [P*]; Shakti/GKSPL wall test [P] |
| 200 mm masonry in burnt clay brick, range by brick density | 1.34-2.56 | Shakti/GKSPL material tests [P] |
| 200 mm solid concrete block, plastered | 1.9-2.2 (dense "concrete brick" 2.9) | same [P] |
| 200 mm hollow dense concrete block (2 cores) | 3.0 | SP 41 Table 8 [P*] |
| 200 mm AAC block | 0.7 | Shakti/GKSPL [P] |
| 200 mm CSEB | 1.8-2.1 | same [P] |
| 230 rat-trap bond brick | 1.67 | same [P] |
| 225 cavity brick wall | 1.7 | SP 41 Table 8 [P*] |
| 230 brick + 25 mm EPS | 0.85 | SP 41 Table 8 [P*] |
| 230 laterite block, plastered | about 1.8-2.2 (treat as brick, 2.0) | [U] - no measured value found |

Default for the script: `brick230` 2.1, `laterite230` 2.0, `solidblock200` 2.2, `hollowblock200` 3.0, `aac200` 0.7.

**Roofs**

| Construction | U | Source |
|---|---|---|
| 100 RCC slab, bare | 3.6 | SP 41 Table 9 [P*] |
| 150 RCC slab + plaster | 3.57 | SP 41 Appendix A [P*] |
| 100 RCC + 100 lime concrete | 2.8 | SP 41 Table 9 [P*] |
| RCC + brick-bat coba + tile (weathering course) | 2.3 | Gopalakrishnan et al. 2026 base case [P] |
| RCC + 25 mm PUF over deck | 0.76 | same [P] |
| RCC + 50 mm PUF over deck | 0.43 | same [P] |
| 150 RCC + 50 EPS + 40 brick tile | 0.57 | SP 41 Appendix A [P*] |
| 150 RCC + false ceiling with air space | about 1.1 | SP 41 Appendix A (worked example inconsistent, 0.9-1.1) [P*] |
| Mangalore tile on rafters, no ceiling | 4.1 | SP 41 Fig. 4C [P*] |
| Mangalore tile on truss + flat ceiling board, ventilated attic | about 2.0 | [U] estimate |
| Same with 50 mm mineral wool on the ceiling | about 0.6 | [U] estimate |

Code targets for context: ENS roof maximum 1.2 W/m2K (ENS 2018 cl. 3.3.2; ENS 2024 cl. 5.2.1.3) [P]; ECBC 2017
warm-humid roof 0.33 and wall 0.40 for commercial buildings (Tables 4-4, 4-7) [P]; SP 41 recommended roof U no more
than 0.58 for air-conditioned spaces [P*]. A bare or weathering-course RCC roof is 2-3 times the ENS limit.

**Glazing**

| Glass | U (W/m2K) | SHGC (shading coefficient) | Source |
|---|---|---|---|
| 3-5 mm clear single | 5.2-5.8 | 0.82-0.86 (SC about 0.95-1.0) | SP 41 Table 15 (U 5.23, shade factor 1.0) [P*]; SHGC [U] |
| Tinted / heat-absorbing single | 4.7-5.7 | 0.55-0.65 (SP 41 shade factor 0.45) | [P*] / [U] |
| Reflective single | 5.0-5.7 | 0.25-0.45 | [U] |
| Clear + light internal blind or curtain | - | multiply solar gain by 0.65-0.70 (SP 41 gives 0.35-0.40 shade factor, optimistic) | [P*] / [R] |
| Low-e double glazed unit | under 3.0 | under 0.27 achievable | ECBC 2017 Table 4-10 targets [P] |
| ENS minimum VLT | 0.27 at WWR up to 0.30 | | ENS Table 2 / Table 9 [P] |

### 2.2 Temperature differences and solar factors for the simplified method

These are **[D]** values built from a sol-air estimate for 10 N, indoor 25 C, outdoor 34 C peak, medium-weight
construction, medium colour (absorptance about 0.6), and cross-checked as noted. They play the role of CLTD values.

| Facing | Wall equivalent dT (K) | Peak solar through clear glass, SHGF (W/m2) | ENS orientation factor (lat < 23.5 N) [P] |
|---|---|---|---|
| N | 8 | 150 | 0.659 |
| NE | 10 | 380 | 0.906 |
| E | 12 | 500 | 1.155 |
| SE | 11 | 420 | 1.125 |
| S | 10 | 350 (December-February governs; about 120 in April) | 0.966 |
| SW | 13 | 420 | 1.124 |
| W | 15 | 500 | 1.156 |
| NW | 12 | 380 | 0.908 |

Cross-checks: ISHRAE handbook Table 1.10 gives peak gain through ordinary glass at 10 N of about 490 W/m2 facing east
(June) and about 765 W/m2 horizontal [P*]; SP 41 Table 13 lists about 510 (E), 445 (W), 216 (S), 176 (N) W/m2 for
unshaded glass [P*]. The ENS orientation factors give the same ranking (E and W about 1.75 times N).

Wall colour factor: light-coloured wall 0.78-0.80 of the dark value (SP 41 Table 11) [P*]. Use 0.85 for light, 1.0
medium, 1.15 dark relative to the table above.

Roof equivalent dT (flat or low slope, K) [D]:

| Roof surface state | dT |
|---|---|
| Grey concrete / dark tile, exposed | 28 |
| Weathering-course clay tile (red/brown) | 24 |
| White cool-roof coating or white tile (maintained) | 14 |
| Fully shaded by a ventilated second roof (truss + sheet/tile, PV array) | 11 |
| Pitched clay tile over ventilated attic with ceiling | 22 on the ceiling U-value |

Cross-check: SP 41 gives peak heat gain = 0.46 x TPI; bare 100 RCC has TPI 184, so about 85 W/m2 into a 30 C room,
i.e. about 100 W/m2 into a 25 C room [P*]; this method gives 3.6 x 28 = 101 W/m2. SP 41 light-roof factor 0.75 and
shaded-roof factor 0.32 [P*] are consistent with the 14 K and 11 K rows.

For rooms used mainly at night (bedrooms) multiply roof gain by 0.85, not less: a 100-150 RCC slab has a 4-6 h time
constant and keeps radiating into the evening [P* for time constant; factor is D].

### 2.3 Internal and air loads

| Item | Value | Source |
|---|---|---|
| Person seated / resting | 67 W sensible + 35 W latent (230 / 120 Btu/h) | ISHRAE handbook Table 1.24 [P*] |
| Person, light office work | 72 W sensible + 60 W latent (245 / 205 Btu/h) | same [P*] |
| Script values | bedroom 70 S + 45 L; living/office 75 S + 55 L | [D] |
| LED lighting | 3-5 W/m2 (use 4) | [R] |
| Bedroom plug loads | 80 W | [R] |
| Living room (TV, set-top box, router) | 250 W | [R] |
| Home office, per workstation | 150-200 W (desktop about 73 W + monitor about 90 W average) | ISHRAE Table 1.30 [P*] |
| Sensible air load | 0.335 x m3/h x dT (W) | [D]; SP 41 uses the equivalent constant [P*] |
| Latent air load | 817 x m3/h x dW (W) | [D]; SP 41: Q = latent W / (814 x dW) [P*] |
| Infiltration, closed room with ordinary joinery | 0.5-1.0 ACH (use 0.7 bedrooms, 1.0 living rooms with frequent door use) | [R] |
| Partition to non-conditioned room | U 3.0 x 4 K = 12 W/m2 of partition | U from SP 41 [P*]; 4 K is [D] |
| Floor or ceiling to non-conditioned storey | 2.5 x 4 K = 10 W/m2 | [D] |
| Safety factor | 10 % on the total | [R] |

The latent share matters: for a 36 m3 bedroom at 0.7 ACH the infiltration latent load is 817 x 25 x 0.0105 = about
215 W against only about 75 W sensible [D]. Sensible heat ratios of 0.80-0.90 result for bedrooms and about 0.8 for
occupied living rooms.

### 2.4 Resulting ranges (computed with the routine in section 10.2) [D]

| Case | Design load | W/m2 | sq ft per TR | SHR |
|---|---|---|---|---|
| 12 m2 bedroom, intermediate floor, N + E walls, shaded windows | 2.4 kW | 198 | 190 | 0.86 |
| 12 m2 bedroom, top floor, bare RCC roof, W + S walls | 3.8 kW | 316 | 120 | 0.91 |
| Same room with 50 mm XPS + cool tile | 2.7 kW | 221 | 170 | 0.87 |
| 16 m2 bedroom, top floor, weathering-course roof, E + S | 3.8 kW | 240 | 158 | 0.89 |
| 24 m2 living, ground floor, N + W, 5 people | 4.6 kW | 192 | 197 | 0.79 |
| 24 m2 living, top floor, bare roof, 6 m2 unshaded west glass | 9.8 kW | 408 | 93 | 0.90 |
| 10 m2 study, intermediate floor, one E wall | 2.1 kW | 212 | 180 | 0.88 |

So a defensible band for Kerala rooms is **about 190-240 W/m2 for shaded intermediate-floor rooms and 240-320 W/m2
under an uninsulated roof**, rising past 400 W/m2 with large unshaded west glass. The repo's present formula (110 W/m2
+ glazing + people + 35 W/m2 roof) lands at about 150-215 W/m2: acceptable for shaded mid-floor rooms, low for the top
floor because 35 W/m2 is roughly one-third of the gain through a bare slab.

### 2.5 Rules of thumb used by Kerala dealers and their limits [R]

| Rule | Equivalent | Comment |
|---|---|---|
| 1 TR per 120-150 sq ft, ordinary room | 250-315 W/m2 | Matches the calculated top-floor band; oversizes shaded mid-floor rooms by 20-40 % |
| 1 TR per 100 sq ft, top floor or west-facing | 380 W/m2 | Only justified for a bare roof plus large unshaded glass |
| "up to 110 sq ft 1.0 TR, up to 160-180 sq ft 1.5 TR, above 2.0 TR" | product-page claims (for example a 1.5 TR unit advertised for up to 160 sq ft) | Ignores floor level, roof and glass |

Limits: these rules ignore height above 3 m, occupancy above two or three people, kitchens open to the room, roof
insulation, and they are quoted on nominal tonnage although many "1.5 ton" Indian units are rated near 5.0 kW rather
than 5.3 kW [U - check the BEE label]. Never use them for double-height rooms, halls, shops, clinics or offices.

### 2.6 Dehumidification and the oversizing problem

- An air conditioner removes moisture only while the coil is cold and running. A unit that satisfies the thermostat in
  a few minutes leaves the room cool but clammy; a US field/simulation study found the cooling system alone met only
  about half to 70 % of the peak moisture load in humid climates [S, Energy Vanguard summarising NREL work].
- High-efficiency equipment tends to run a warmer coil; older units put 25-30 % of capacity into latent cooling,
  some modern ones under 10 % [S, same]. Lower fan speed improves moisture removal [S].
- Peak latent load does not coincide with peak sensible load (it arrives in the cool, wet hours) [S]. In Kerala this
  is the monsoon night: outdoor 24-26 C at 90-95 % RH, almost no sensible load.
- Design response [D/R]: size to the calculated load (do not round up twice); prefer inverter units, which can turn
  down to 25-40 % of rated output and keep the coil running; use "dry" mode or a 24-26 C set-point with low fan in the
  monsoon; do not exceed the calculated load by more than about 15 % with a fixed-speed unit or about 30 % with an
  inverter; keep indoor RH under 60 % (EPA: below 60 %, ideally 30-50 %) [P, US EPA mould course].

---

## 3. Equipment

### 3.1 Capacities

| Nominal | Rated cooling (typical label range) | Use in the script |
|---|---|---|
| 0.8 TR | 2.6-2.8 kW | 2.7 kW |
| 1.0 TR | 3.4-3.6 kW | 3.5 kW |
| 1.5 TR | 5.0-5.3 kW | 5.1 kW |
| 2.0 TR | 6.0-7.0 kW | 6.3 kW |
| 2.5-3.0 TR (tower, cassette, ductable) | 8.5-10.5 kW | 3.517 kW per TR |

1 TR = 3.517 kW exactly; the label ranges are [U] and must be confirmed on the BEE label of the chosen model. BEE's
room-AC programme covers units up to 10.5 kW; a separate schedule covers light commercial units from 10.5 to 18 kW
[P, BEE Schedule 24].

### 3.2 BEE star labelling (ISEER)

| Star | Split AC, 1 Jul 2022 - 31 Dec 2025 | Split AC, 1 Jan 2026 - 31 Dec 2027 | Split AC, 1 Jan 2028 - 31 Dec 2029 |
|---|---|---|---|
| 1 | 3.30-3.49 | 3.50-3.79 | 3.80-4.29 |
| 2 | 3.50-3.79 | 3.80-4.29 | 4.30-4.69 |
| 3 | 3.80-4.39 | 4.30-4.99 | 4.70-5.19 |
| 4 | 4.40-4.99 | 5.00-5.59 | 5.20-5.79 |
| 5 | 5.00 and above | 5.60 and above | 5.80 and above |
| Evidence | [S] | thresholds [S]; period [P] | [P] |

- The 2028-2029 column and the 1 Jan 2026 - 31 Dec 2027 validity of the current split-AC table come from the Ministry
  of Power gazette notification S.O. 3984(E) of 28 Aug 2025 [P]. Window (unitary) units: the current table runs
  1 Jan 2026 - 31 Dec 2029 [P, via the legal-update summary of the same notification].
- The 2026-2027 threshold values were found only in trade sources (VSC Times; an Onida article also gives 5.6 for
  5-star) and one other trade page disagrees (5.2 for 5-star) - treat as **not verified against the gazette**.
- The January 2026 revision moved models down by about one star and makers quoted about 10 % better efficiency for
  the new 5-star, with 5-10 % price rises [S, Business Standard / Business Today, Dec 2025].
- The label's annual energy figure assumes 1600 operating hours over a 24-43 C bin profile, tested to IS 1391 [P, BEE
  schedule text]. Kerala's operating profile (lower peak, longer season, high humidity) differs, so label kWh is a
  comparison tool, not a bill forecast.
- ENS 2024 minimum for covered residential projects: split units at least 3-star; ceiling fans at least 3-star [P].

### 3.3 Choosing the type

| Situation | Type | Basis |
|---|---|---|
| Individual bedrooms, studies, small living rooms | Wall-mounted inverter split, cooling only | [R] - no heating season on the coast and midland |
| High-range sites (Munnar class) | Usually none; if any, heat-pump ("hot and cold") split for damp, cold nights | [U] |
| Living/dining over about 30 m2 or L-shaped, false ceiling available | 4-way cassette or two wall units at opposite ends | [R] |
| Room without an external wall, or concealed look wanted | Slim ducted split with a return path and access panel | [R] |
| 5 or more indoor units, limited facade/terrace space for outdoor units, long pipe runs | VRF / multi-split, engineer-designed | [R] |
| Clinic, shop, office, hall | Calculated load; cassette or ducted; fresh air by design | section 7 |
| Inverter vs fixed speed | Inverter always for bedrooms (part-load and moisture control); fixed speed only for rarely used rooms | section 2.6 |
| Refrigerant | R32 is the norm for current inverter splits; R410A in older/VRF equipment; R290 in a few models | [S/U]; R32 and R290 are flammable - see section 9 |

### 3.4 Installation rules for wall-mounted splits

Numbers below are from one manufacturer's R32 installation manual (Daikin FTXC/RXC series, 2.5-6.0 kW) [P for that
model] plus trade practice [R]. Always read the manual of the selected model.

| Item | Value | Evidence |
|---|---|---|
| Indoor unit clearance to ceiling | at least 75 mm (manual); allow 150 mm for filter and cover access | [P] / [R] |
| Indoor unit side clearance | at least 50 mm | [P] |
| Indoor unit mounting height | underside about 2.1-2.3 m above floor; R32 floor-area table is based on 1.8 m minimum | [R] / [P] |
| Throw | along the long axis of the room; not directly at the bed head or a desk; not above a door that stays open | [R] |
| Wall sleeve | 65 mm core hole, falling to the outside | [P] |
| Refrigerant pipe length | minimum 3 m; maximum 20 m (2.5-3.5 kW) or 30 m (5-6 kW); factory charge covers 7.5 m; extra charge 17 g per m beyond | [P] |
| Height difference indoor to outdoor | up to 15 m for that series; many Indian models allow less (often 7-10 m) | [P] / [U] |
| Script design target | route length 5 m or less normal, flag above 10 m, fail above 15 m; level difference flag above 7 m | [D] |
| Pipe sizes | liquid 6.35 mm; gas 9.52 mm (to 3.5 kW) or 12.7 mm (5-6 kW) | [P] |
| Condensate | continuous fall, no traps or dips; 16-20 mm PVC to a floor trap, rain-water pipe gully or planter - never onto a neighbour's wall or a walkway | [P] for fall / [R] |
| Outdoor unit clearances | small units: at least 100 mm behind, 50 mm to side walls, 500 mm on the service side; 5-6 kW class: 300 mm behind, about 1000 mm free discharge, 300-500 mm sides; more if an obstacle is taller than half the unit | [P*] - assignment of the A/B/C/D figures to faces should be re-read |
| Outdoor unit position | shaded, free discharge, not blowing onto a neighbour's window or into a closed light well; reachable without scaffolding; on anti-vibration pads | [R] |
| R32 minimum room area | 0.3-2.8 m2 for 0.6-1.7 kg charge at 1.8 m mounting - never a constraint for habitable rooms | [P] |
| Electrical | 230 V single phase; 16 A breaker and 1.5 mm2 cable to 3.5 kW; 20 A and 2.5 mm2 for 5-6 kW (manual). Indian practice: dedicated circuit, 2.5 mm2 Cu up to 1.5 TR, 4 mm2 for 2 TR, isolator beside the indoor unit, RCCB upstream | [P] / [R] |
| Stabiliser | not needed for inverter models with a wide operating-voltage range on a healthy supply; provide where the feeder regularly drops out of the stated range | [U] |
| Noise | bedrooms: indoor unit low-fan rating under about 30 dB(A); outdoor unit away from bedroom windows and the boundary | [R/U] |
| Coastal sites | copper coil with factory anti-corrosion (hydrophilic "blue fin" / epoxy "gold fin") coating; wash the coil with fresh water regularly; shelter from direct sea wind; avoid aluminium micro-channel coils near the shore | [S, Voltas]; shore-distance thresholds [U] |

---

## 4. Natural ventilation and comfort

### 4.1 Opening-area requirements

| Requirement | Value | Source |
|---|---|---|
| ENS minimum openable window-to-floor ratio, warm-humid | 16.66 % of carpet area (composite 12.5, hot-dry 10, temperate 12.5, cold 8.33) | ENS 2018 Table 1; ENS 2024 Table 8 [P] |
| ENS guidance | 5-20 air changes/h indicates good natural ventilation; split the openable area across different external walls | ENS 2024 annexure [P] |
| NBC lighting and ventilation of rooms | openings (frames included, doors excluded) at least one-tenth of floor area in dry-hot climate and one-sixth in wet-hot climate; no part of a room counted as lit beyond 7.5 m from the opening | reported by secondary sources as NBC Part 3 / Part 8 text [S] |
| IS 3362 | minimum 3 air changes/h for living rooms and bedrooms, about 6 for a family kitchen, 6 for bathrooms and WCs | IS 3362:1977 cl. 4.3 [P] |
| KMBR 2019 Rule 41 | "sufficient" openings, no numeric fraction; 7.5 m depth rule; verandah up to 3 m wide counts as open air | see section 7 [P*] |

The one-sixth target in `mep.py` is therefore correct in size but mis-attributed: cite **ENS Table 1 (WFRop 16.66 %)**,
and note it applies to **openable** area. The script currently counts the full window area. Openable fractions [U,
recalled from ENS guidance - verify]: side-hung casement about 0.9; two-track slider 0.5; three-track slider 0.67;
louvre 0.8; fixed light 0. A room with sliding windows at 17 % glazed area has only about 8.5 % openable.

### 4.2 Cross-ventilation rules (IS 3362:1977 [P] unless noted)

- Inlets on the windward side at low level, outlets on the leeward side; openings only near the ceiling ventilate the
  space above people's heads (cl. 6.1).
- Sill at about 85 % of the occupied-plane height: about 0.5 m for a bed, 0.65 m for seating; ordinary 0.9 m sills
  lose air speed at body level (cl. 6.1.1 and Appendix A).
- Greatest flow per unit area when inlet and outlet are about equal (cl. 6.3). With steady wind, an inlet of 30-50 %
  of the total favours speed in the room (cl. 6.4).
- Total openings of 20-30 % of floor area give an indoor air speed of about 30 % of the outdoor wind; 40 % is the
  ceiling under ideal conditions (cl. 6.3.1). A single window on one wall yields only about 10 % (two windows on that
  wall about 15 %) (Appendix A-4.1) - so a room with one external wall is poorly ventilated however large the window.
- For a one-wall room, use two separated windows (cl. 6.6); diagonal placement on adjacent or opposite walls works
  best (cl. 6.7). Building orientation within about 30-45 degrees of the wind still works (A-2.1).
- A verandah open on three sides raises room air speed by about 15 %; a chajja over the window can cut it by about
  20 % (Appendix A tables) - louvred or slotted sunshades avoid the penalty.
- Stack effect is small in ordinary houses when wind is present (cl. 5.1.1). It is worth designing only with real
  height: stair wells, double-height spaces and courtyards with protected high-level outlets (ridge vents, gable
  louvres, clerestory) at least 3-4 m above the inlets [R].
- Room depth: single-sided ventilation is effective to roughly 2-2.5 times the ceiling height (about 6-7 m);
  cross-ventilation to about 5 times (about 14 m) [R/U - CIBSE-style rule, not from an Indian code].

### 4.3 Courtyards and the vernacular evidence

A monitored 300-year-old courtyard house at Nilambur held indoor air at 31-35 C while the outdoor air ranged 28-41 C
(decrement about 0.30), with steady air movement of about 0.5 m/s, and the lower courtyard ran about 8 K below the
outdoor maximum; a nearby modern house (200 brick, 100 RCC roof) reached 37 C indoors with mean radiant temperature
1.5-5.5 K higher [P, Dili, Naseer and Zacharia Varghese 2010]. The working elements were the tiled roof over a
ventilated attic with timber ceiling, deep shaded verandahs and the courtyard as a constant air path.

### 4.4 Adaptive comfort for Kerala (IMAC)

IMAC [P, Manu et al. 2016]:
- Naturally ventilated: neutral operative temperature = 0.54 x (30-day outdoor running mean) + 12.83; 90 %
  acceptability within plus or minus 2.4 K (80 %: 4.1 K); valid for running means of 12.5-31 C.
- Mixed mode: neutral = 0.28 x running mean + 17.87; 90 % band plus or minus 3.5 K; valid 13-38.5 C.

| Outdoor 30-day mean | NV neutral | NV 90 % band | Mixed-mode neutral | MM 90 % band |
|---|---|---|---|---|
| 27 C (monsoon, Jul-Sep) | 27.4 | 25.0-29.8 | 25.4 | 21.9-28.9 |
| 28 C (Oct-Feb) | 28.0 | 25.6-30.4 | 25.7 | 22.2-29.2 |
| 29.4 C (April, Kochi) | 28.7 | 26.3-31.1 | 26.1 | 22.6-29.6 |

[D] from the equations and the Kochi normals. Implication: a shaded, ventilated room that stays under about 30-31 C
operative with a fan is "comfortable" by IMAC for most of the year; a room under a bare slab at 34-37 C is not.
Air speed extends the band: SP 41 lists a reduction in the tropical summer index of about 1.4 K at 0.5 m/s, 2.0 K at
1.0 m/s and 2.5 K at 1.5 m/s [P*]. Set AC bedrooms to 25-26 C with the fan on low rather than 22 C without it.

### 4.5 Ceiling fans

| Item | Value | Source |
|---|---|---|
| Blade height | at least 2.4 m above floor (formula (3H + W)/4 for best effect) and at least 0.3 m below the ceiling | NBC as quoted by a compiled table [S] |
| Required fan capacity | about 55 x D m3/min, D = longer room side in m | NBC as quoted [S] |
| Spacing between fans | about 2.5 m for 1200 mm, 3.0 m for 1400 mm | NBC as quoted [S] |
| BEE minimum air delivery | 900 mm: 130; 1050: 150; 1200: 210; 1400: 245; 1500: 270 m3/min | BEE / IS 374:2019 via Bijli Bachao [S] |
| BEE 5-star service value | at least 6.0 m3/min per W for 1200-1500 mm (at least 5.1 for 900-1050 mm); 1-star starts at 4.0 for 1200 mm | same [S] |
| Typical input power | 5-star BLDC about 28-35 W; ordinary induction fan about 70-75 W | [S/U] |
| ENS 2024 | at least 3-star fans in covered projects | [P] |

Count and sweep by room size (from the NBC-attributed table [S], simplified for a script):

| Room (shorter x longer side) | Fans x sweep |
|---|---|
| up to 3 x 3 m (toilets excluded; small study, pooja) | 1 x 900-1050 mm |
| up to 3 x 4 or 4 x 4 m | 1 x 1200 mm |
| up to 4 x 5 or 5 x 5 m | 1 x 1400 mm |
| 3-5 m x 6-8 m | 2 x 1200 mm (2 x 1400 when the short side is 5 m) |
| 6-8 m x 6-8 m | 4 x 1200 mm |
| beyond | one fan per 12-16 m2, spaced 2.5-3 m |

With 2.9-3.0 m clear height a standard 250-300 mm down-rod gives about 2.5-2.6 m blade height. Rooms under 2.6 m clear
need a low-profile fan or wall fans [R].

---

## 5. Mechanical ventilation

### 5.1 Rates

| Space | Rate | Source |
|---|---|---|
| Bathroom / toilet | 6-10 ACH | NBC cl. 5.2.2.1 / CPWD as quoted in a compiled table [S]; IS 3362 gives 6 ACH [P] |
| Bathroom, ASHRAE 62.2 | 25 L/s (50 cfm, 85 m3/h) on demand, or 10 L/s (20 cfm) continuous | ASHRAE 62.2 as summarised by US DOE [S of P] |
| Internal / windowless bathroom | 10-15 ACH, ducted to outside, mandatory mechanical exhaust | [S] indicative |
| Domestic kitchen | about 6 ACH by window (IS 3362) [P]; 47 L/s (100 cfm, 170 m3/h) hood on demand or 5 ACH continuous (ASHRAE 62.2) [S of P]; 15-20 ACH with the exhaust fan running for Indian frying [R] |
| Utility / laundry / drying area | 15-30 ACH listed for utility rooms; laundries 10-30 | compiled NBC/CPWD table [S] |
| Store, dressing room | half the living-room ventilation by opening | NBC as quoted [S] |
| Whole-dwelling fresh air (closed, air-conditioned) | 0.15 L/s per m2 floor + 3.5 L/s per person (bedrooms + 1) | ASHRAE 62.2 formula (0.03 cfm/ft2 + 7.5 cfm x (BR + 1)) [S of P] |
| Assembly room | 28 m3 fresh air per seat per hour | KMBR 2019 Rule 44(6) [P*] |

### 5.2 Exhaust-fan sizes (free-air figures, typical axial domestic fans) [S, compiled table; check the maker's data]

| Sweep | Free-air flow | Power | Use |
|---|---|---|---|
| 150 mm | about 270 m3/h | about 24 W | toilet up to about 5 m2 (needs 60-110 m3/h at 10 ACH) - ample even at half flow behind a louvre |
| 200 mm | about 500 m3/h | about 28 W | large bathroom, small kitchen, store |
| 250 mm | about 800 m3/h | about 36 W | kitchen 8-12 m2 (needs 400-540 m3/h at 15-20 ACH for a 27 m3 room [D]), utility |
| 300 mm | about 1150-1700 m3/h | about 50 W | big kitchen / work area, common toilets |

Rule for the script [D]: required flow = volume x ACH; choose the smallest fan whose free-air flow x 0.6 (grille,
louvre, insect mesh and wind derating) meets it.

### 5.3 Kitchen chimney (hood)

| Item | Guidance | Source |
|---|---|---|
| Width | equal to or slightly wider than the hob: 60 cm for 2-burner, 75 cm for 3-burner, 90 cm for 4-5 burner | Kaff, Glen guides [S] |
| Rated suction | 1000-1250 m3/h small kitchens, 1250-1450 medium, 1450+ large or open; about 1200 for everyday Indian cooking, 1400-1600 for heavy frying; add 200-300 for open-plan | same [S] |
| Why so far above the 10-15 ACH volume need (270-400 m3/h for a 27 m3 kitchen) | ducts and bends cut delivered flow sharply | Kaff [S] |
| Mounting height | 65-75 cm above a gas hob | Kaff [S] |
| Duct | the outlet size of the hood (commonly 150 mm), smooth-wall, shortest route, fewest bends, discharging outdoors with a cowl and flap | Kaff [S]; limit of about 3-4 m and two bends is [R/U] |
| Ducted vs recirculating | ducted for Indian cooking; recirculating leaves heat and moisture in the room | Kaff [S] |
| Make-up air | a hood delivering 600 m3/h needs about 0.08 m2 of free inlet at 2 m/s - an open window/louvre on another wall; ENS suggests an extra louvre opening beside the kitchen window | [D]; ENS 2024 annexure [P] |

Plan implication: put the hob on or next to an external wall so the duct is under 2-3 m; the script should flag a hob
wall with no external face.

### 5.4 Fresh air in air-conditioned bedrooms [D]

A sleeping adult emits roughly 13 L of CO2 per hour [U]. Two people in a closed 36 m3 bedroom:

| Outdoor air | Steady CO2 |
|---|---|
| 0.3 ACH (11 m3/h, tight aluminium sliders, door closed) | about 2800 ppm |
| 0.5 ACH (18 m3/h) | about 1850 ppm |
| 1.0 ACH (36 m3/h) | about 1150 ppm |
| ASHRAE 62.2-style rate for the room (about 32 m3/h) | about 1250 ppm |

A split unit only recirculates. Options: a 10-15 mm door undercut plus a trickle vent or a ventilator left slightly
open; a small filtered fresh-air fan (about 30 m3/h per double bedroom); or a split with a fresh-air feature. The
energy cost of 30 m3/h on the coast is about 90 W sensible + 255 W latent, which is why it must be small and deliberate
rather than an open window. Published studies report elevated overnight CO2 in closed split-AC bedrooms in Singapore
and Hong Kong (titles found; papers not read in this session) [U].

### 5.5 Monsoon mould prevention

- Keep indoor RH below 60 % where possible and dry wet materials within 24-48 hours [P, US EPA].
- Vent clothes dryers outdoors; slope AC drain pans and pipes to drain [P, US EPA].
- Kerala specifics [R]: an exhaust fan in every toilet and the kitchen run on a timer or humidity switch; a covered
  drying yard/utility with louvres on two sides (or a 200-250 mm exhaust) so washing is not dried in bedrooms;
  ventilated wardrobes and stores (louvred shutters, no wardrobe directly on a rain-wetted west or south wall);
  do not cool rooms below about 24 C in the monsoon - cold wall and glass surfaces sit under the outdoor dew point
  (often 25-26 C) and collect condensation on the outside face and at leaks; close windows when the AC or dry mode
  runs; a dehumidifier (10-20 L/day) for book stores, instrument rooms and closed-up houses.

---

## 6. Passive measures and their measured or modelled effect

| Measure | Quantified effect | Source |
|---|---|---|
| Cool (reflective) roof finish | roof surface up to about 13.5 K cooler; indoor air typically 2-5 K lower than under a conventional roof (pilots: about 2 K Hyderabad, about 4.5 K at 1 pm Ahmedabad) | NRDC / ASCI cool-roof brief 2018 [S of field pilots] |
| Cool roof, energy | cooling energy down 10-19 % on uncoated concrete roofs (13-14 kWh/m2 roof per year); 14-26 % on dark roofs | same [S] |
| White finish alone (absorptance 0.26 vs 0.75) | roof conduction gain down 37-51 % | Gopalakrishnan et al. 2026, simulation, Chennai for warm-humid [P] |
| 50 mm PUF/XPS over deck | peak roof gain down about 82-83 % (U 2.32 to 0.43) | same [P] |
| Insulation + white finish | roof heat transfer down 89-92 % | same [P] |
| Over-deck vs under-deck insulation | over-deck 15-35 % better; returns diminish beyond 50 mm | same [P] |
| Clay (Mangalore-pattern) tile covering on RCC | best of five coverings monitored in Kerala, but no covering alone gave acceptable summer comfort under RCC | Joshima, Naseer and Lakshmi Prabha 2021 [P] |
| Shaded roof (second roof, PV array) | SP 41 shading correction about 0.32 on the roof index | SP 41 Table 11 [P*] |
| Light-coloured wall | about 0.78-0.80 of dark-wall gain | SP 41 Table 11 [P*] |
| Extra ceiling height | about 0.3 K lower air temperature per extra 30 cm (single storey); SP 41 suggests about 2.7 m as adequate in warm-humid zones | SP 41 [P*] |
| Tiled roof + ventilated attic + courtyard | indoor swing 4 K against 13 K outside; MRT 1.5-5.5 K lower than a modern RCC house | Dili et al. 2010 [P] |
| ECBC cool-roof definition | initial solar reflectance at least 0.70 and emittance at least 0.75 for slopes under 20 degrees (ECBC 2017 cl. 4.3.1.1); the NRDC brief quotes the older 0.6 / 0.9 values | [P] / [S] |

### 6.1 Shading depth by orientation

ENS external shading factor for an overhang at latitudes below 23.5 N (ENS 2018 Table 11 = ENS 2024 Table 51) [P].
PF = horizontal projection / height from window sill to the underside of the overhang. Lower ESF = less solar gain.

| PF | N | NE / NW | E / W | SE / SW | S |
|---|---|---|---|---|---|
| under 0.10 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 0.10-0.19 | 0.931 | 0.924 | 0.922 | 0.910 | 0.896 |
| 0.20-0.29 | 0.888 | 0.864 | 0.855 | 0.834 | 0.816 |
| 0.30-0.39 | 0.860 | 0.818 | 0.797 | 0.771 | 0.754 |
| 0.40-0.49 | 0.838 | 0.782 | 0.747 | 0.721 | 0.708 |
| 0.50-0.59 | 0.820 | 0.755 | 0.705 | 0.682 | 0.675 |
| 0.60-0.69 | 0.806 | 0.734 | 0.670 | 0.651 | 0.653 |
| 0.70-0.79 | 0.793 | 0.718 | 0.641 | 0.628 | 0.638 |
| 0.80-0.89 | 0.783 | 0.706 | 0.616 | 0.610 | 0.628 |
| 0.90-0.99 | 0.775 | 0.696 | 0.596 | 0.596 | 0.621 |
| 1.0 and over | 0.768 | 0.688 | 0.579 | 0.585 | 0.616 |

Combined with side fins: ESF total = ESF overhang x ESF side fins; equivalent SHGC = glass SHGC x ESF total [P].

Geometric targets at 10 N [D]:

| Facing | What the sun does | Overhang needed for full noon shade of a window of height H (sill to soffit) | Practical target |
|---|---|---|---|
| S | low-angle sun November-February (noon altitude 56.5 degrees on 21 Dec) | 0.66 H (0.62 H at 8.5 N, 0.73 H at 12.5 N) | PF at least 0.6: 0.75 m over a 1.2 m window |
| N | sun on the north mid-April to late August, very high (76.5 degrees on 21 Jun) | 0.24 H | PF at least 0.25: a 0.3-0.45 m chajja |
| E, W | altitude about 44 degrees three hours from noon, 29 degrees four hours from noon | 1.0 H to 1.8 H - not achievable with a chajja | PF at least 1.0 by verandah or roof eave (ESF still 0.58), plus vertical fins / screens / external blinds; keep west glass small |
| NE, NW, SE, SW | mixed | - | PF at least 0.6 plus a fin on the low-sun side |

A common rule quoted for 8-20 N is a chajja of about 0.4 x window height [S, Studio Matrx guide]; it suits north and
(marginally) south, not east or west. SP 41 recommends horizontal devices for south, combined vertical and horizontal
for east/west, and egg-crate for the diagonal faces in the southern region [P*].

### 6.2 Other passive items

- Roof first: at Kerala latitudes the roof receives the largest solar load in the hottest months. Order of merit for a
  flat RCC roof: shaded and ventilated second roof (truss + tile/sheet, also keeps monsoon rain off the slab) or
  50 mm XPS over-deck + light tile; then cool coating/white tile; then weathering course alone.
- Sloped RCC with tile cladding looks traditional but behaves like a concrete roof unless there is an air gap and
  ventilation between tile and slab [P, Joshima et al. finding that coverings alone were insufficient].
- Walls: shade before insulating - verandahs and 0.75-1.0 m eaves keep rain and sun off walls. AAC or hollow clay block
  on the west wall reduces U from about 2.1 to 0.7-1.0. Thermal mass does not help much where the diurnal range is
  5-8 K; it helps in the midland interior with 10-13 K swings [D].
- Glazing: prefer clear glass with external shading for naturally ventilated rooms (daylight, VLT at least 0.27);
  reflective or low-e glass only where shading is impossible or the room is always air-conditioned.
- Landscaping: trees on the west and south-west for wall and ground shading; permeable, planted ground rather than
  paving near openings (KMBR already asks that half the open space be unpaved or permeable - Rule 26(8) [P*]).
- RETV: ENS formula for warm-humid: RETV = [5.15 x sum(A opaque x U x w) + 1.31 x sum(A glazed x U x w) +
  65.21 x sum(A glazed x SHGC eq x w)] / envelope area (roof excluded), limit 15 W/m2 [P, ENS 2018 Eq. 4 and Table 3;
  ENS 2024 Table 48]. The script has every input needed to report it.

---

## 7. Rules and code triggers in Kerala

| Topic | Position found | Evidence |
|---|---|---|
| KSECBC | Kerala Energy Conservation and Sustainable Building Code Rules 2025, S.R.O. 374/2025, gazette of 1 Apr 2025, supersede the 2017 rules (S.R.O. 237/2017). Apply to **commercial-purpose** buildings with connected load of 100 kW or more **or** contract demand of 120 kVA or more; warm-humid requirements of the code apply; design, construction and completion certificates by empanelled energy auditors; local-body secretaries must enforce and report | KSECBC Rules 2025 text on the EMC site [P] |
| KMBR hook to KSECBC | KMBR 2019 Rule 5(5): groups A2, B, C, D, E, F, H with 100 kW / 120 kVA / 500 m2 air-conditioned area must comply; Rule 17(19) energy auditor duties; Rule 41(7) lighting/ventilation per KSECBC for those buildings | KMBR 2019 text on the LSGD site [P*]; whether the 2025 KMBR amendment changed the 500 m2 limb was not checked |
| Houses (A1) | Not covered by KSECBC | [P] |
| Eco Niwas Samhita in Kerala | ENS 2018 (envelope) scope is residential plots of 500 m2 or more; EMC prepared a draft Kerala notification and sought comments; **no evidence of a notified, in-force Kerala ENS was found**. ENS 2024 (BEE) scope: 100 kW / 120 kVA, with a 3000 m2 plot footnote | The Hindu via inkl (undated) [S]; EMC ECBC page [P]; ENS texts [P] |
| ENS envelope numbers | WFRop at least 16.66 %; VLT at least 0.27 (WWR up to 0.30); roof U at most 1.2; RETV at most 15 W/m2 | [P] |
| KMBR 2019 Rule 41 | habitable rooms need sufficient openings or artificial light/ventilation (no fraction stated); nothing beyond 7.5 m from an opening counts as lit; verandah up to 3 m wide opening on 3 m of open space counts as external air; kitchen ventilated as a habitable room with a flue unless smokeless; bathrooms/latrines must have one wall on open space, open verandah or air shaft (Table 18: up to 3 storeys 1.08 m2 with 0.9 m minimum width; up to 6 storeys 2.4 m2 / 1.2 m; up to 10 storeys 3.0 m2 / 1.5 m; above 5.0 m2 / 2.0 m) | [P*] |
| KMBR 2019 Rule 48 | single-family residential buildings are exempt from Chapter V (which contains Rules 32-47: room heights, bathroom sizes, lighting, ventilation, air shafts) | [P*] - confirm against the 2025 amendment |
| KMBR room heights | non-residential rooms 3.0 m, 2.4 m if air-conditioned (Rule 33); bathrooms 2.2 m (Rule 34) | [P*] |
| KMBR Rule 26 | every habitable room must abut an exterior or interior open space; interior open space at least 2.4 m wide where it is the only one; mandatory open spaces to be kept free of structures such as generator and AC plant rooms (26(10)); Table 5 projections of cornice/roof/weather shade into a yard: none if the yard is under 0.6 m, 0.30 m for 0.6 to under 1.0 m, 0.60 m for 1.0 to under 1.5 m, 0.75 m for 1.5 m and over; no door or window on a yard under 1.0 m (ventilators above 2.1 m allowed if the yard is at least 0.6 m) | [P*] |
| NBC | NBC 2016 (SP 7:2016) was reported withdrawn on 30 Apr 2026 and replaced by SP 7:2026 "National Building Construction Standards 2026" | [S] - consultancy and guide pages; BIS text not read |
| BEE labels | mandatory star label for room ACs and ceiling fans; current tables in section 3.2 and 4.5 | [P]/[S] |

Working conclusion for the tool: for an ordinary single-family house in Kerala none of the ventilation, envelope or
equipment numbers above is a permit condition. They are good-practice checks and should be reported as such
("advisory - ENS / IS 3362"), never as "complies with KMBR". For non-A1 buildings the Rule 41 items and the
KSECBC thresholds become real triggers.

---

## 8. Costs and energy (2025-2026)

| Item | Figure | Source |
|---|---|---|
| 1.0 TR 5-star inverter split | Rs 32,000-38,000 | ProNearMe 2026 price guide [S] |
| 1.5 TR inverter 3-star | Rs 35,000-42,000 | same [S] |
| 1.5 TR inverter 5-star | Rs 38,000-46,000 value tier; 46,000-58,000 premium | same [S] |
| 2.0 TR 5-star inverter | Rs 52,000-68,000 | same [S] |
| Standard installation, 1-1.5 TR | Rs 1,500-2,800 labour; Rs 4,500-9,500 all-in typical with materials | ProNearMe installation guide [S] |
| Copper pipe | 1/4 in Rs 350-450/m; 3/8 in 520-680; 1/2 in 680-850; 5/8 in 920-1,100 | same [S] |
| Pipe insulation / UV wrap | Rs 85-140/m / Rs 45-75/m | same [S] |
| Drain pipe 16 mm PVC | Rs 35-55/m | same [S] |
| Outdoor bracket (1.5 TR) | Rs 650-950 MS angle; 1,100-1,650 powder coated; 1,800-2,400 GI | same [S] |
| Core hole / sleeve | Rs 250 first hole, 150-400 each extra; sleeve and grommet 250-450 | same [S] |
| Dedicated 16 A MCB point | Rs 450-850 (socket upgrade 800-2,500) | same [S] |
| Market movement | January 2026 label change: 5-10 % price rise, largely offsetting the September 2025 GST cut on room ACs | Business Standard [S] |
| Installed cost per TR for the BOQ | about Rs 30,000-43,000 per TR for 5-star inverter splits including a normal installation (1.5 TR at Rs 45,000-65,000) [D] - the repo's Rs 36,000/TR placeholder sits inside this band |

**KSEB LT domestic energy charges, 1 Apr 2025 - 31 Mar 2027** (KSERC order of 5 Dec 2024, as tabulated by a tariff
guide [S]): telescopic to 250 units/month - Rs 3.35 (0-50), 4.25 (51-100), 5.35 (101-150), 7.20 (151-200), 8.50
(201-250); above 250 units one flat rate on all units - Rs 6.75 (251-300), 7.60 (301-350), 7.95 (351-400), 8.25
(401-500), 9.20 (above 500). Time-of-day billing for three-phase homes above 250 units: 90 % of the rate 06-18 h,
125 % 18-22 h, 100 % 22-06 h. Evening AC use is therefore billed at the peak multiplier.

**Running cost [D]** - average input power is roughly rated cooling / ISEER when the room is correctly sized:

| 1.5 TR unit (5.1 kW) | Approx. average input | Cost per hour at Rs 8.25 | Per month at 8 h/day |
|---|---|---|---|
| 5-star 2026 (ISEER 5.6) | 0.9-1.1 kW | Rs 7.5-9 | Rs 1,800-2,200 |
| 3-star 2026 (ISEER 4.3) | 1.2-1.4 kW | Rs 10-11.5 | Rs 2,400-2,800 |
| 1-star / old fixed speed (ISEER 3.5) | 1.45-1.7 kW | Rs 12-14 | Rs 2,900-3,400 |

Trade figures agree: about 1.0-1.2 kWh per hour for a 1.5 TR 5-star inverter and 1.4-1.7 kWh for a 3-star fixed-speed
unit [S]. Crossing a slab boundary (for example 250 or 300 units) re-prices every unit, so the marginal cost of AC
hours can be much higher than the table.

**Payback of roof measures [D, inputs from sections 2 and 6]** for 30 m2 of roof over air-conditioned rooms:

| Measure | Indicative cost | Saving | Simple payback |
|---|---|---|---|
| Lime wash / white lime paint, renewed yearly | about Rs 0.5 per sq ft per coat [S, NRDC] | 13-14 kWh/m2/yr x 30 m2 = about 400 kWh = Rs 3,300/yr [S for kWh] | immediate |
| Proprietary cool-roof coating | Rs 25 per sq ft all-in in a 2014 study (about Rs 270/m2; allow Rs 350-500/m2 today [U]) | same Rs 3,300/yr | 3-5 years |
| 50 mm XPS over deck + screed + light tile | about Rs 900-1,400/m2 [U - no priced source found] | peak roof gain down about 1.3 kW; about 350-450 kWh/yr = Rs 3,000-3,700 | 8-14 years on energy alone; usually justified because it also lets a 1.5 TR room drop to 1.0 TR (about Rs 8,000-12,000 saved per room) and makes non-AC use comfortable |

---

## 9. Fire and life-safety items linked to HVAC in small buildings

| Item | Guidance | Evidence |
|---|---|---|
| R32 / R290 refrigerant | mildly flammable / flammable; leak plus a spark from loose wiring or brazing is a documented ignition route; recover the charge before any hot work; minimum-room-area tables in the manual | CTI safety advisory after a May 2026 Delhi house fire [S]; Daikin manual [P] |
| Wrong or contaminated refrigerant top-up, no evacuation | cause of compressor rupture; use trained technicians and keep the service record | same advisory [S] |
| AC wiring | dedicated circuit per unit, copper conductor sized to the manual, tight terminations, MCB sized to the cable, RCCB (30 mA) upstream, no extension boards or shared sockets; outdoor isolator weather-protected | [R] + advisory [S]; cable sizes from the manual [P] |
| Outdoor units | keep combustibles, waste and stored items away; do not enclose in an unventilated cupboard or closed shaft; clean coils; switch off at the MCB on burning smell or unusual noise | advisory [S] |
| Kitchen LPG | cylinder upright at floor level in a ventilated position on an external wall, not below ground level; low-level ventilation opening (LPG is heavier than air) plus the high-level exhaust; hose as short as possible (about 2 m maximum) and visible; cylinder and hob in the same room; close the valve when unused; LPG detector near the installation | Mumbai fire-brigade codified conditions for single-cylinder installations, which cite IS 6044 Part 1 (written for commercial premises - applied here as good practice) [S of P] |
| Kitchen flue | KMBR Rule 41(4) asks for a flue or approved smokeless installation in kitchens of regulated buildings | [P*] |
| Chimney duct | metal or fire-rated duct, not PVC flexible hose near the hob; grease filters cleaned; no duct termination into a shaft shared with habitable-room windows | [R/U] |
| Smoke | split units do not move smoke between rooms; ducted and cassette systems with shared return plenums do - in small non-residential buildings keep the return path within the fire compartment and stop fans on alarm | [U]; NBC Part 4 text not read |
| Inverter / battery / EV points | ventilated location for batteries; not under the stair that is the only escape | existing repo guidance [R] |
| Bedrooms with fixed grilles and AC (closed windows) | one openable escape section per bedroom; smoke alarm in the stair/landing | existing repo guidance [R] |

NBC 2016 Part 4 itself was not read in this session; the role file's instruction to leave fire systems to the fire
consultant for NOC buildings stays as it is.

---

## 10. Proposed changes to this repository

### 10.1 Corrections to current statements

| Where | Now | Change to |
|---|---|---|
| `mep.py` assumptions, SKILL.md | "Window area target 1/6 ... (NBC 2016 Part 8 guidance)" | "Openable window area at least 16.66 % of floor area - Eco Niwas Samhita Table 1 (warm-humid); advisory for houses; IS 3362 air-change targets" |
| `mep.py` ventilation check | uses full `width x height` of windows and ventilators | multiply by an openable fraction by window type; report glazed % and openable % separately |
| `mep.py` cross-ventilation | "windows on two different faces" | keep, but add: single-face rooms need two separated windows; report inlet/outlet balance; internal door to a through-path counts only as "borrowed" |
| `mep.py` cooling load | 110 W/m2 + 250/120 W per m2 glass + 120 W/person + 35 W/m2 top floor | routine in 10.2 (roof gain by construction, 30-100 W/m2; glazing by facing and shading; partitions; latent) |
| `mep.py` unit choice | `tr * 1.05`, sizes 0.8-3.0, 3517 W/TR | compare load in kW with rated kW (2.7 / 3.5 / 5.1 / 6.3) and apply the oversize rule in 10.3 |
| `WATT["ac"]` 1500 W for every unit | | input power by size: 0.8 TR 0.8 kW; 1.0 TR 1.0 kW; 1.5 TR 1.5 kW; 2.0 TR 2.0 kW (maximum input, for circuit sizing) |
| Assumption "Toilets: 150 mm exhaust fan (about 10 air changes/h)" | | size by volume x ACH with 0.6 derating (10.4) |
| Role file | "roof heat: insulation, reflective tile or ventilated second roof" | add the ranked list and numbers of 10.7 |
| Any text saying a house "meets" ventilation rules | | KMBR 2019 Rule 48 exempts single-family houses from Chapter V; report as advisory |

### 10.2 Replacement room-by-room cooling-load routine

Inputs already derivable from `plan.json`: room polygon (area), level height, level id (top or not), room walls with
`facing` and length and whether external, openings per wall (width, height, type), room type, `roof.type`.
New optional keys (all with defaults so old plans still run):

| Key | Values | Default |
|---|---|---|
| `services.hvac.zone` | `coast`, `midland_interior`, `highland` | `coast` |
| `services.hvac.wall` | `brick230`, `laterite230`, `solidblock200`, `hollowblock200`, `aac200` | `brick230` |
| `services.hvac.wall_colour` | `light`, `medium`, `dark` | `light` |
| `services.hvac.roof` | `rcc_bare`, `rcc_cool`, `rcc_weathering_tile`, `rcc_xps50`, `rcc_xps50_cool`, `rcc_shaded`, `tile_truss_ceiling`, `tile_truss_ceiling_ins` | `rcc_weathering_tile` for flat roofs, `tile_truss_ceiling` for pitched |
| `services.hvac.glass` | `clear`, `tinted`, `reflective`, `dgu_lowe` | `clear` |
| `services.hvac.window_type` | `casement`, `slider2`, `slider3`, `louvre` | `slider2` |
| `openings[].shade` | projection of chajja/eave above the window in m | 0.45 (0.6 if `roof.overhang` exists) |
| `openings[].shade_gap` | soffit height above window head, m | 0.15 |
| `services.hvac.occupancy.<room id>` | people | by type (table below) |

Coefficient tables:

```python
ZONE = {  # dT sensible K, dW kg/kg
    "coast": (9.0, 0.0105), "midland_interior": (12.0, 0.0090), "highland": (5.0, 0.0040)}
WALL_U = {"brick230": 2.1, "laterite230": 2.0, "solidblock200": 2.2, "hollowblock200": 3.0, "aac200": 0.7}
COLOUR = {"light": 0.85, "medium": 1.0, "dark": 1.15}
WALL_DT = {"N": 8, "NE": 10, "E": 12, "SE": 11, "S": 10, "SW": 13, "W": 15, "NW": 12}   # at dT = 9; add (dT - 9)
SHGF = {"N": 150, "NE": 380, "E": 500, "SE": 420, "S": 350, "SW": 420, "W": 500, "NW": 380}   # W/m2 clear glass
GLASS = {"clear": (5.7, 0.95), "tinted": (5.7, 0.70), "reflective": (5.5, 0.45), "dgu_lowe": (2.8, 0.32)}  # U, shading coeff
ROOF = {  # U, equivalent dT
    "rcc_bare": (3.6, 28), "rcc_cool": (3.6, 14), "rcc_weathering_tile": (2.5, 24), "rcc_xps50": (0.57, 24),
    "rcc_xps50_cool": (0.57, 14), "rcc_shaded": (3.6, 11), "tile_truss_ceiling": (2.0, 22),
    "tile_truss_ceiling_ins": (0.6, 22)}
ESF = ENS overhang table of section 6.1, looked up by PF band and facing
OCC = {"master_bedroom": 2, "bedroom": 2, "living": 5, "family": 4, "dining": 5, "office": 2, "home_theatre": 6}
PEOPLE = {"bed": (70, 45), "day": (75, 55)}          # sensible, latent W per person
PLUG = {"bedroom": 80, "master_bedroom": 80, "living": 250, "family": 250, "office": 200, "dining": 100}
ACH = {"bed": 0.7, "day": 1.0}
```

Routine:

```python
def room_cooling_load(room, ctx):
    A, H = area(room), level_height(room)                     # m2, m (clear height; use floor-to-floor - 0.15)
    dT, dW = ZONE[ctx.zone]
    kind = "bed" if "bed" in room.type else "day"
    q = {}
    # 1 external walls
    q["walls"] = sum(WALL_U[ctx.wall] * (w.len * H - glazed_area(w))
                     * (WALL_DT[w.facing] + dT - 9) * COLOUR[ctx.colour]
                     for w in external_walls(room))
    # 2 glazing: conduction + solar
    Ug, SC = GLASS[ctx.glass]
    q["glass_cond"] = sum(Ug * o.area * dT for o in windows(room))
    q["glass_solar"] = sum(o.area * SHGF[o.facing] * SC
                           * ESF[pf_band(o.shade / (o.height + o.shade_gap))][o.facing]
                           * 0.80                                # storage / frame factor
                           for o in windows(room))
    # 3 roof (only if nothing roofed above this room)
    if roof_exposed(room):
        U, dTr = ROOF[ctx.roof]
        q["roof"] = A * U * dTr * (0.85 if kind == "bed" else 1.0)
    # 4 partitions and floors to unconditioned space
    q["partitions"] = sum(w.len * H * 3.0 * 4 for w in internal_walls(room) if not conditioned_beyond(w))
    q["floor_ceiling"] = A * 2.5 * 4 * n_unconditioned_storeys_adjacent(room)   # 0, 1 or 2; ground slab counts 0
    # 5 internal
    n = ctx.occupancy.get(room.id, OCC.get(room.type, 2))
    ps, pl = PEOPLE[kind]
    q["people_s"] = n * ps
    q["light_plug"] = 4 * A + PLUG.get(room.type, 100)
    # 6 air
    V = A * H
    q["infil_s"] = 0.335 * ACH[kind] * V * dT
    sensible = sum(q.values())
    latent = n * pl + 817 * ACH[kind] * V * dW
    total = 1.10 * (sensible + latent)
    return {"breakdown": q, "sensible_w": sensible, "latent_w": latent, "total_w": total,
            "w_per_m2": total / A, "shr": sensible / (sensible + latent)}
```

Notes: `roof_exposed` must be evaluated per room (a first-floor room under an open terrace is exposed even when a
stair head-room exists above part of the floor). A ground-floor slab is treated as neutral. Diagonal facings should be
supported because `site.plot` may be rotated.

**Worked example** - master bedroom, top floor, 4.2 x 3.6 m (15.1 m2), height 3.0 m; external walls W 4.2 m and
S 3.6 m in medium-coloured (factor 1.0) 230 brick; windows W 1.5 x 1.2 m and S 1.2 x 1.2 m,
clear glass, 0.6 m chajja (PF 0.5); flat RCC roof with weathering-course tile; 7.8 m of partitions to unconditioned
rooms; unconditioned floor below; 2 people; coast.

| Component | Calculation | W |
|---|---|---|
| Walls | W: 2.1 x (12.6 - 1.8) x 15 = 340; S: 2.1 x (10.8 - 1.44) x 10 = 197 | 537 |
| Glass conduction | 5.7 x 3.24 x 9 | 166 |
| Glass solar | W: 1.8 x 500 x 0.95 x 0.705 x 0.8 = 482; S: 1.44 x 350 x 0.95 x 0.675 x 0.8 = 259 | 741 |
| Roof | 15.12 x 2.5 x 24 x 0.85 | 771 |
| Partitions + floor | 7.8 x 3.0 x 3.0 x 4 = 281; 15.12 x 2.5 x 4 = 151 | 432 |
| People sensible | 2 x 70 | 140 |
| Lights + plug | 4 x 15.12 + 80 | 140 |
| Infiltration sensible | 0.335 x 0.7 x 45.4 x 9 | 96 |
| **Sensible** | | **3023** |
| Latent | 2 x 45 + 817 x 0.7 x 45.4 x 0.0105 = 90 + 272 | 362 |
| **Total x 1.10** | | **3724 W = 246 W/m2 = 1.06 TR, SHR 0.89** |

Present formula for the same room: 15.12 x 110 + 3.24 x 250 + 240 + 15.12 x 35 = 3242 W (214 W/m2, 0.92 TR -> picks
1.0 TR, which would be about 6 % short on a design afternoon). With the new routine the selection rule (10.3) gives
1.5 TR inverter, and the report should add: "50 mm over-deck insulation would cut the roof gain from 771 W to about
176 W, total about 3.07 kW, allowing a 1.0 TR unit."

### 10.3 AC selection and placement rules

Selection:

```python
UNITS = [(0.8, 2.7, 0.8), (1.0, 3.5, 1.0), (1.5, 5.1, 1.5), (2.0, 6.3, 2.0)]   # TR, rated kW, max input kW
def select(total_w):
    kw = total_w / 1000
    if kw > 6.3 * 1.05:                      # beyond a single 2 TR wall unit
        return split_into_two(kw) if kw <= 12.6 else "cassette/ducted - engineer design"
    for tr, cap, pin in UNITS:
        if cap >= 0.95 * kw:                 # inverter units deliver about 10 % over rating
            return tr, cap, pin, cap / kw    # last value = sizing ratio
```

| Check | Rule | Message |
|---|---|---|
| Sizing ratio above 1.30 | flag | "oversized for moisture control - use the smaller unit or verify load" |
| Sizing ratio 0.95-1.0 | note | "marginal on design afternoons; acceptable for bedrooms used at night" |
| Load above 6.6 kW in one room | two units at opposite ends, or cassette | |
| W/m2 above 300 | advisory | "reduce the load first: roof / west glass" with the two largest breakdown items named |
| 5 or more indoor units, or outdoor positions unavailable | advisory | "consider multi-split / VRF - engineer design" |
| Room type not in `AC_TYPES`, or occupancy other than A1 | advisory | "area method not valid - ISHRAE heat-load calculation required" |

Indoor unit wall choice (score each candidate wall, pick the highest):

| Criterion | Score |
|---|---|
| External wall (shortest pipe run) | +3 |
| Wall is a short wall of the room, so the unit throws along the long axis | +2 |
| Facing N or E (outdoor unit in shade) | +1; W or SW -1 |
| Wall has at least 1.0 m clear length with no window or door within the unit width (0.8-1.1 m) + 0.15 m each side | required |
| Wall above the bed head (bed position unknown: assume the longest windowless wall) | -2 |
| Unit directly above a door, or facing the door within 2 m | -1 |
| Outdoor side is a required yard narrower than (unit depth 0.35 m + bracket 0.1 m + 0.6 m access), or under the Table 5 projection allowance | not allowed for a wall-bracket outdoor unit |
| Outdoor side is a neighbour's side yard under 1.5 m | -2 (noise and hot discharge) |
| Internal wall adjoining a wet shaft, balcony or terrace | allowed, +1 |

Heights and positions: indoor unit z = min(2.3, clear height - 0.45) m to the unit centre, at least 0.15 m below the
ceiling or beam soffit; AC electrical point 0.3 m to the side at the same height; sleeve 65 mm, 0.05 m below the unit
back plate, sloping out; outdoor unit preferred positions in order: (1) terrace or roof slab on a 150 mm plinth,
(2) balcony or service ledge at floor level, (3) wall bracket with bottom at least 2.1 m above ground on the ground
floor (clear of people and flooding) and reachable from a window or ledge on upper floors, (4) ground pad 150 mm high
outside the mandatory open space. Never inside the minimum setback as a ground-mounted object; a bracketed unit is to
be treated like a weather-shade projection and reported "REVIEW - confirm with the LSG" (interpretation, see 11).

Pipe run check: length = horizontal Manhattan distance between units + level difference + 1.0 m; OK up to 5 m
(normally inside the standard kit), "extra pipe" 5-10 m (add to BOQ), "review - extra charge" 10-15 m, "not allowed"
above 15 m or level difference above 7 m unless the chosen model's manual permits. Condensate: nearest floor trap,
balcony drain or rain-water gully at a lower level with continuous fall of at least 1:100; flag any run longer than
6 m or one that would need to cross a door opening.

### 10.4 Exhaust and chimney sizing

```python
EXH = [(150, 270, 24), (200, 500, 28), (250, 800, 36), (300, 1150, 50)]     # mm, free-air m3/h, W
ACH_REQ = {"toilet": 10, "bath": 10, "powder": 10, "kitchen": 15, "work_area": 15, "utility": 15,
           "laundry": 15, "store": 3}
def exhaust(room):
    need = volume(room) * ACH_REQ[room.type] * (1.5 if not has_openable_window(room) else 1.0)
    for d, flow, w in EXH:
        if flow * 0.6 >= need: return d, flow, w, need
    return "ducted/inline fan - engineer", need
```

- Toilets: fan high on the external wall or ventilator, as far from the door as possible so air sweeps the room; door
  undercut 10-15 mm or a louvre of about 0.02 m2 for make-up; windowless toilets need a duct to outside or a KMBR
  Table 18 shaft, with a back-draught flap.
- Kitchen: chimney width = hob width rounded up to 60 / 75 / 90 cm (default 2-burner 60, 3-burner 75, 4-burner 90);
  rated suction 1200 m3/h default, 1400-1600 for open kitchens; duct 150 mm, compute run from the hob wall to the
  nearest external face: OK up to 3 m and two bends, flag beyond; discharge at least 1.0 m from any openable window
  and not into a required 1.0 m side yard facing a neighbour's window; plus one 200-250 mm exhaust fan sized as above;
  make-up air opening at least 0.08 m2 on a different wall, low level; LPG low-level vent.
- Utility/drying area: two-sided louvres or a 200-250 mm exhaust; dryer vented outdoors.
- Air-conditioned bedrooms: advisory fresh-air provision (door undercut + trickle vent, or about 30 m3/h fan) with
  the CO2 table of 5.4.

### 10.5 Ceiling-fan rule

```python
def fans(room):                                   # a = shorter side, b = longer side of the bounding box, m
    a, b = sorted(bbox_sides(room))
    if room.type in TOILET_TYPES or area(room) < 3.5: return 0, None
    if b <= 3.0:                    n, sweep = 1, 1050 if area(room) > 6 else 900
    elif b <= 4.2 and a <= 4.2:     n, sweep = 1, 1200
    elif b <= 5.2:                  n, sweep = 1, 1400
    elif a <= 5.2:                  n = math.ceil(b / 4.0); sweep = 1400 if a > 4.2 else 1200
    else:                           n = math.ceil(a / 4.0) * math.ceil(b / 4.0); sweep = 1200
    return n, sweep
```

Placement: centres on the grid of n cells, at least sweep/2 + 0.45 m from any wall, blade plane at clear height - 0.3 m
but not below 2.4 m (flag rooms with clear height under 2.7 m: low-profile fan), not directly under a light point, and
not within the indoor-unit throw closer than 1.5 m. BOQ: BLDC 5-star, 30 W (replace the 60 W in `WATT["fan"]` with 35 W
for BLDC, keep 75 W if ordinary fans are specified). Covered sit-outs and verandahs get one fan per 12 m2.

### 10.6 Natural-ventilation and shading checks the script can compute

| Check | Formula | Pass / advisory threshold | Basis |
|---|---|---|---|
| Glazed ratio | sum(window w x h) / floor area | info | - |
| Openable ratio (WFRop) | sum(w x h x openable fraction) / floor area | at least 16.66 % habitable rooms and kitchen | ENS Table 1 [P] |
| Toilet opening | any openable ventilator of at least 0.3 m2 on open air, else mechanical exhaust required | pass/"exhaust mandatory" | [S] |
| Faces with openings | count distinct facings | 2 or more = cross-ventilated; 1 face with two windows at least 1.5 m apart = "single-sided, improved"; 1 window = "poor" | IS 3362 cl. 6.6, A-4.1 [P] |
| Inlet/outlet balance | smaller face openable area / larger | at least 0.5 good; below 0.25 flag | IS 3362 cl. 6.3-6.4 [P] |
| Wind alignment | at least one opening on W, SW or S and one on E, NE or N | info "catches sea breeze / monsoon flow" | section 1.4 |
| Room depth | deepest point to nearest opening | at most 7.5 m (KMBR Rule 41(2)); single-sided depth at most 2.5 x height; cross-ventilated at most 5 x height | [P*] / [R] |
| Sill height | `sill` of the main windows | bedrooms and living rooms at most 0.75 m preferred; above 0.9 m advisory | IS 3362 cl. 6.1.1 [P] |
| Estimated air changes at 1.5 m/s wind | Q = 0.6 x A smaller x (0.25 x 1.5 m/s) x 3600 for cross-ventilated; 0.025 x A x 1.5 x 3600 single-sided; ACH = Q / V | at least 5 advisory good, below 3 poor | IS 3362 Q = KAV with indoor speed fractions [P], constants [D] |
| Internal rooms | no external wall | must have a courtyard/shaft of at least 2.4 m (habitable) or mechanical ventilation | KMBR Rule 26(7), 41 [P*] |
| Overhang adequacy | PF = shade / (height + gap) per window | N at least 0.25; S at least 0.6; E/W at least 1.0 or flagged "needs fins/verandah/screen"; diagonals at least 0.6 | section 6.1 [D] |
| West and east glass | glazed area on E + W / floor area | above 8 % advisory unless PF at least 1.0 | [D] |
| Equivalent SHGC and RETV | ENS formula with the wall U, glass and ESF tables | RETV at most 15 W/m2 (advisory for houses) | ENS [P] |
| IMAC note | print the neutral temperature and 90 % band for the zone | info | [P] |

Suggested report columns: Room, Floor m2, Glazed %, Openable %, Target 16.66 %, Faces, Cross-vent class, Est. ACH,
Deepest point m, Overhang status per facing, Action.

### 10.7 Roof-heat recommendations to print for every top-floor room

| Roof found | Message |
|---|---|
| `rcc_bare` | "Roof gain about 100 W/m2. Minimum: white cool-roof finish (about -50 %). Better: 50 mm XPS over deck + light tile (about -85 %) or a ventilated second roof. Expect 3-5 K lower ceiling temperature." |
| `rcc_weathering_tile` | "Roof gain about 60 W/m2, U about 2.5 against the ENS limit of 1.2. Add 50 mm over-deck insulation or shade the slab (truss roof / PV)." |
| `rcc_cool` | "Keep the coating clean and recoat every 2-3 years; consider insulation over bedrooms." |
| `rcc_xps50*`, `rcc_shaded`, `tile_truss_ceiling_ins` | "Meets ENS roof U of 1.2 or shaded - no action." |
| `tile_truss_ceiling` | "Ventilate the attic at ridge and eaves and add 50 mm insulation on the ceiling." |
| Sloped RCC with tile cladding | "Behaves as concrete; provide battens and an air gap or insulate." |

Also print the tonnage with and without the improvement for each top-floor AC room (re-run the routine with
`rcc_xps50_cool`) so the client sees the trade-off.

### 10.8 Validation checks (fail = stop and report; warn = note in `engineers_review.md`)

| Check | Level |
|---|---|
| Every AC room load between 120 and 450 W/m2; outside this range re-inspect inputs | warn |
| Sum of selected capacity / sum of loads between 0.95 and 1.30 | warn |
| SHR between 0.70 and 0.95 | warn |
| Every toilet and kitchen has an exhaust point on an external wall or a noted duct route | fail |
| Every AC room has a wall meeting the indoor-unit clear-length rule | warn |
| No outdoor unit point lies inside a mandatory open space at ground level, and none in a yard narrower than 1.0 m | fail -> relocate |
| Pipe length and lift within limits (10.3) | warn / fail |
| Condensate route exists with fall | warn |
| Fan blade height at least 2.4 m and ceiling gap at least 0.3 m | warn |
| Openable ratio at least 16.66 % for habitable rooms; cross-vent class not "poor" for bedrooms and living rooms | warn (advisory) |
| Connected load recomputed with per-size AC input power; three-phase trigger re-evaluated | info |
| Occupancy not A1, or any room above 40 m2 air-conditioned, or total above 10 TR | "area method not adequate - ISHRAE calculation" |
| Total connected load at least 100 kW or contract demand at least 120 kVA in a commercial-purpose building | "KSECBC 2025 applies - energy auditor" |
| Zone `highland` | suppress AC defaults unless `services.ac_rooms` is given; add damp/condensation note |
| Unit tests | regression on the worked example (3724 W plus or minus 1 %), ESF lookup, fan table, exhaust sizing |

### 10.9 Additions to the HVAC BOQ (`rates/kerala_rates.csv`, group D)

| Code | Item | Unit | Indicative rate (Rs) | Basis |
|---|---|---|---|---|
| H01a-d | Inverter split AC 5-star, 0.8 / 1.0 / 1.5 / 2.0 TR, supplied | no | 30,000 / 35,000 / 46,000 / 60,000 | section 8 [S] |
| H03 | Standard installation per unit (labour, 3 m pipe kit, vacuum, commissioning) | no | 2,500 | [S] |
| H04 | Extra refrigerant piping pair, insulated and UV-wrapped (1/4 + 3/8 or 1/2 in) | m | 1,100-1,500 | [S] |
| H05 | Condensate drain 20 mm PVC with clamps | m | 60 | [S] adjusted |
| H06 | Core cutting 65 mm with PVC sleeve and sealant | no | 500 | [S] |
| H07 | Outdoor unit bracket, hot-dip galvanised or powder coated, with vibration pads | no | 1,800 | [S] |
| H08 | Outdoor unit RCC/steel plinth on terrace | no | 1,200 | [U] |
| H09 | Dedicated AC circuit: 20 A DP isolator, 2.5 or 4 sq mm Cu, MCB | no | uses E04 | existing |
| H02a-c | Exhaust fan 150 / 200 / 250 mm with louvre shutter and bird mesh | no | 2,200 / 2,800 / 3,500 | existing H02 as mid value |
| H10 | Kitchen chimney 60 / 75 / 90 cm, 1200+ m3/h, ducted | no | 12,000 / 16,000 / 22,000 | [U] |
| H11 | Chimney duct 150 mm aluminium/GI with cowl and flap | m | 600 | [U] |
| H12 | Fresh-air trickle vent / filtered inlet fan for AC bedroom | no | 1,500-6,000 | [U] |
| H13 | Cool-roof coating (two coats, SRI at least 78-100) | sq m | 350-500 | [S 2014 figure escalated, U] |
| H14 | Over-deck insulation 50 mm XPS + screed + light tile | sq m | 900-1,400 | [U] |
| H15 | Attic insulation 50 mm mineral wool over ceiling | sq m | 350-500 | [U] |
| H16 | Dehumidifier 12-20 L/day (optional) | no | 12,000-20,000 | [U] |
| I06 | Ceiling fan BLDC 5-star by sweep 900-1050 / 1200 / 1400 mm | no | 3,200 / 4,200 / 5,000 | existing I06 as mid value |
| - | Coastal sites (within a few km of the sea): anti-corrosion coil treatment / marine-grade fixings | no | +8-10 % on H01 | [U] |

All rates marked [U] must be replaced with dealer quotes before use, in line with the "placeholder" convention already
used in the rates file.

---

## 11. Items not verified from a primary source

1. **NBC 2016 Part 8 Section 1 and Section 3 text** (window-area fractions by climate, air-change table cl. 5.2.2.1,
   ceiling-fan table, fan mounting formula) - only secondary reproductions were read. NBC 2016 is reported withdrawn
   from 30 Apr 2026 in favour of SP 7:2026; the new text and clause numbers were not read.
2. **BEE split-AC star thresholds for 1 Jan 2026 - 31 Dec 2027** (3.5 / 3.8 / 4.3 / 5.0 / 5.6) - trade sources only,
   and one trade page conflicts. The period and the 2028-2029 table are from the gazette.
3. **Kochi and Kozhikode design conditions** - no ISHRAE or IS 7896 station row was read; Kochi figure is an estimate.
   ISHRAE weather files themselves were not opened. IS 7896 values came through OCR.
4. **IMD normals for Thiruvananthapuram** (table source blank) and **Munnar / Idukki** climate (page not accessible).
5. **Prevailing wind roses** for Kerala stations - only qualitative statements and mean speeds found.
6. **Wall and roof equivalent temperature differences and SHGF values** in section 2.2 are derived estimates
   cross-checked against two tables; the ISHRAE CLTD tables (Section 16) were not extracted. Calibrate against one
   full ISHRAE/Carrier E20 calculation before releasing the routine.
7. **Laterite wall U-value; tile-on-truss-with-ceiling U-values; hollow-block U for current Kerala blocks** - estimates.
8. **Glass SHGC values** other than the SP 41 shade factors.
9. **ENS openable-area fractions by window type** (0.9 / 0.5 / 0.67) - recalled, not re-read.
10. **Rated kW of Indian "0.8 / 1.0 / 1.5 / 2.0 ton" units**, typical BLDC fan wattage, indoor/outdoor noise levels,
    stabiliser advice, pipe limits of Indian-market models (the manual read is a European Daikin R32 series).
11. **Outdoor-unit clearance letters (A/B/C/D)** in the manual extract were not unambiguous.
12. **IS 3792, IS 1391 Part 2, IS 2312, ISHRAE Standard 10001, ASHRAE 55 / 62.1 texts** - not read. ASHRAE 62.2
    figures come from a US DOE summary. IS 6044 guidance came through a municipal fire-brigade checklist.
13. **Kerala ENS status** - draft stage per an undated news item; no gazette notification found. The KMBR 2025
    amendment was not re-read for Rules 5(5), 26(10), 41, 48 and Table 5; rule numbers are from the 2019 text.
14. **Treating a wall-bracket outdoor unit as a "projection" under KMBR Table 5** is an interpretation, not a rule read.
15. **Costs**: chimney, duct, XPS, attic insulation, dehumidifier and plinth rates are unsourced; AC prices are from
    one price-guide site; KSEB tariff is from a third-party tabulation of the KSERC order.
16. **CO2 in split-AC bedrooms** - calculated here; the Singapore and Hong Kong field studies were located but not read.
17. **Energy Management Centre Kerala "Guidelines for Energy Efficiency of Buildings in Kerala"** - link found on the
    EMC page (Google Drive) but not opened.
18. The web-search allowance for this session ran out before a VRF-versus-split cost comparison and a few
    confirmations (items 2, 3, 13) could be searched again.

---

## 12. Sources

**Primary regulations, standards and gazettes**
- Eco Niwas Samhita 2018, Part I Building Envelope (BEE) - cl. 2.4, 3.1.3 Table 1, 3.2.2 Table 2, 3.3.2, 3.4.2-3.4.3 Eq. 4 and Table 3, Annexure 6 Table 9, Annexure 7 Tables 10-15, Annexure 8 - https://policy.asiapacificenergy.org/sites/default/files/Eco-Niwas%20Samhita%202018%20%28Energy%20Conservation%20Building%20Code%20for%20Residential%20Buildings%29.pdf
- Eco Niwas Samhita 2024 (BEE) - cl. 2.2, 5.2.1.1 Table 8, 5.2.1.2 Table 9, 5.2.1.3, 5.2.1.4, 5.2.3.2, Tables 48, 49, 51, 61 - https://www.beeindia.gov.in/sites/default/files/BEE_ENS_2024.pdf
- Energy Conservation Building Code 2017 (BEE) - section 2, cl. 4.3.1.1, Tables 4-4 to 4-13 - https://datacenters.lbl.gov/sites/default/files/ECBC_22June2017_printed_Nov2019%20Final1%20%284%29.pdf
- Kerala Energy Conservation and Sustainable Building Code Rules 2025, S.R.O. 374/2025 - Rules 2-6, 11-13 - https://keralaenergy.gov.in/wp-content/uploads/2023/06/KSECBC-2025.pdf
- Energy Management Centre Kerala, ECBC page - https://keralaenergy.gov.in/?p=2377
- Kerala Municipality Building Rules 2019 (LSGD copy with 2020 amendment) - Rules 5(5), 17(19), 26 and Tables 4-5, 32-34, 41 and Table 18, 44, 45, 48 - https://buildingpermit.lsgkerala.gov.in/Content/Rules/2019_kmbr.pdf
- Ministry of Power notification S.O. 3984(E), 28 Aug 2025 (room air-conditioner star table 2028-2029 and validity periods) - https://egazette.gov.in/WriteReadData/2025/265874.pdf
- BEE Schedule 24, light commercial air conditioners (test method IS 1391 Part 2, 1600 h basis) - https://beeindia.gov.in/sites/default/files/Schedule_24_LCAC.pdf
- IS 3362:1977 Code of practice for natural ventilation of residential buildings - cl. 4.1-4.3, 5.1.1, 6.1-6.9, Appendix A - https://law.resource.org/pub/in/bis/S03/is.3362.1977.pdf
- IS 7896:2001 Data for outside design conditions for air-conditioning - Table 1 - https://law.resource.org/pub/in/bis/S08/is.7896.2001.pdf
- SP 41 (S&T):1987 Handbook on functional requirements of buildings - Part 1 cl. 1.3.3, 2.4.2 Table 6, 3.4-3.5 Table 10; Part 2 Tables 1, 8, 9, 10, 11, 13, 15, 16, Appendix A - https://law.resource.org/pub/in/bis/S03/is.sp.41.1987.pdf
- ISHRAE handbook (compact data book copy) - Tables 1.2, 1.3, 1.8, 1.10, 1.20-1.24, 1.30 - https://www.avisethi.com/ishrae-compact.pdf
- Daikin R32 split series installation manual FTXC/RXC 25-60 - https://www.daikin.ch/content/dam/document-library/installation-manuals/ac/split/FTXC25-60A,RXC25-60A_R08019045616_Installation%20manual.pdf
- US EPA mould course, chapter 2 - https://www.epa.gov/mold/mold-course-chapter-2

**Peer-reviewed and research reports**
- Manu, Shukla, Rawal, Thomas, de Dear, "Field studies of thermal comfort across multiple climate zones for the subcontinent: India Model for Adaptive Comfort (IMAC)", Building and Environment 2016 - https://opus.cloud1.lib.uts.edu.au/bitstream/10453/41878/1/Manu%20et%20al%20Thomas%20-%20Adaptive%20Model%20India%201-s2.0-S0360132315302171-main.pdf
- Dili, Naseer, Zacharia Varghese, "Passive environment control system of Kerala vernacular residential architecture ...", Energy and Buildings 2010 - https://www.academia.edu/1105360/
- Joshima, Naseer, Lakshmi Prabha, "Assessing the real-time thermal performance of reinforced cement concrete roof during summer - a study in the warm humid climate of Kerala", J. Building Engineering 41 (2021) - https://www.sciencedirect.com/science/article/abs/pii/S2352710221005933
- Gopalakrishnan et al., "Parametric investigation of climate-responsive roof design strategies for buildings in India", Eng 7(3) 119 (2026) - https://www.mdpi.com/2673-4117/7/3/119
- Shakti Foundation / GKSPL, "Thermal performance of walling material and wall technology" (Tables 3.2-4.1; Part 1 Table 3) - https://shaktifoundation.in/wp-content/uploads/2022/01/Thermal-performance-of-Walling-Material-and-Wall-Technology-1.pdf
- NRDC / ASCI / IIPH-G, "Cool roofs: protecting local communities and saving energy", issue brief May 2018 - https://www.nrdc.org/sites/default/files/ib_-_cool_roofs_-_hyd_workshop.pdf
- "A numerical study of sea breeze circulation observed at a tropical site ...", J. Earth System Science 115(5) 2006 - https://www.ias.ac.in/article/fulltext/jess/115/05/0557-0574
- US DOE Building America, ASHRAE 62.2 summary - https://www.energy.gov/sites/default/files/2014/12/f19/ba_innovations_2014_ASHRAE%2062_2.pdf

**Secondary and trade sources (rules of thumb, prices, compiled tables)**
- LoadLens, ASHRAE 2021 design conditions compilation - https://loadlens.net/design-conditions.html
- Climatestotravel, Kochi 1991-2020 averages - https://www.climatestotravel.com/climate/india/kochi
- Wikipedia, Kozhikode climate table (IMD 1991-2020) - https://en.wikipedia.org/wiki/Kozhikode ; Geography of Thiruvananthapuram - https://en.wikipedia.org/wiki/Geography_of_Thiruvananthapuram
- Down To Earth, Wayanad warming report (2026) - https://www.downtoearth.org.in/climate-change/wayanad-is-losing-its-cool-indias-closely-watched-western-ghats-hill-district-is-getting-warmer
- IEA policy database, Kerala Energy Conservation (Building Code) Rules - https://www.iea.org/policies/7493-kerala-energy-conservation-building-code-rules
- The Hindu via inkl, Kerala set to adopt Eco Niwas Samhita - https://www.inkl.com/news/kerala-set-to-adopt-eco-niwas-samhita-for-residential-buildings
- Adept Integrated, Kerala ECSBC rules note - https://adeptintegrated.com/energy-conservation-building-rules-in-kerala/
- Agile Regulatory, NBC 2016 replaced by SP 7:2026 - https://www.agileregulatory.com/latest-updates/bis-update-2026-national-building-code-2016-replaced-by-sp-7-2026
- Studio Matrx guides: NBC window requirements - https://www.studiomatrx.org/guides/nbc-window-requirements-india ; bathroom ventilation - https://www.studiomatrx.org/guides/bathroom-ventilation-standards-india ; passive design by climate zone - https://www.studiomatrx.org/guides/passive-design-india-climate-zones
- The Constructor, lighting and ventilation requirements of rooms - https://theconstructor.org/building/lighting-and-ventilation-requirements-of-rooms/5118/
- Electrical Notes, thumb rules for ventilation and ceiling fans (NBC-attributed tables) - https://electricalsnotes.com/2019/11/02/electrical-thumb-rules-ventilation-ceiling-fan/
- Bijli Bachao, BEE star rating standards for ceiling fans - https://www.bijlibachao.com/fans/new-beee-star-rating-standards-ceiling-fans.html
- VSC Times, BEE star ratings for air conditioners 2026 - https://vsctimes.com/bee-star-ratings-air-conditioners/
- Onida, 2026 BEE standards article - https://onida.com/blog/energy-efficiency-breakthrough-how-the-2026-bee-standards-deliver-superior-energy-savings-and-faster-cost-recovery-for-consumers/
- Desi Utility, BEE star rating 2026 guide (conflicting table) - https://desiutility.com/blog/bee-star-rating-2026-guide
- Complinity legal update on S.O. 3984(E) - https://complinity.com/legal-update/ministry-of-power-issues-notification-for-amendments-in-bureau-of-energy-efficiency-star-rating-period-for-air-conditioners--20000/
- Business Standard, BEE norms and prices, 31 Dec 2025 - https://www.business-standard.com/industry/news/bee-new-star-ratings-to-push-ac-prices-up-10-pc-refrigerators-by-5-pc-from-jan-125123100931_1.html ; Business Today - https://www.businesstoday.in/amp/india/story/5-star-acs-refrigerators-to-get-costlier-from-january-2026-heres-why-508978-2025-12-31
- ProNearMe, AC installation cost 2026 - https://www.pronearme.in/articles/ac-installation-cost-breakdown-india-2026 ; 1.5 ton AC price range - https://www.pronearme.in/articles/1-5-ton-ac-price-range-india
- FGE Solar, KSEB tariff slabs (KSERC order of 5 Dec 2024) - https://fgesolar.in/blog/govt/kseb-tariff-slabs-kerala
- Kaff, choosing a kitchen chimney - https://kaff.in/articles/how-to-choose-the-right-kitchen-chimney ; Glen, chimney size guide - https://glenindia.com/blogs/news/choose-right-kitchen-chimney-size-india
- Voltas, anti-corrosive coatings - https://www.voltas.com/blogs/articles/why-anti-corrosive-coatings-are-essential-for-long-lasting-ac-units
- Energy Vanguard, dehumidification loads - https://www.energyvanguard.com/blog/demystifying-dehumidification-loads/
- ETV Bharat, CTI air-conditioner safety advisory (29 May 2026) - https://www.etvbharat.com/en/bharat/cti-issues-ac-safety-advisory-after-delhi-fire-tragedy-urges-immediate-inspections-enn26052902987
- Municipal Corporation of Greater Mumbai, codified fire-safety requirements for a single LPG cylinder (cites IS 6044 Part 1) - https://portal.mcgm.gov.in/irj/go/km/docs/documents/CBA/Health/CFO%20Codified%20Conditions/1%20Codified%20Requirements%20for%20SINGLE%20LPG%20CYLINDER.pdf
