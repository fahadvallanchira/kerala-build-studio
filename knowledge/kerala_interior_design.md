# Kerala interior design - research notes and proposals for Kerala Build Studio

Researched 2026-11-20 (web search + page fetches). Audience: the `interior-designer` role, `scripts/kbs/interiors.py`,
`blender/kbs_studio.py`, `07_interiors/design.json`, and the interior section of the BOQ.

**How to read this file**

- `[S12]` = source number in the list at the end. Everything is paraphrased; dimensions were converted to mm by me where
  the source used inches/feet/cm.
- `[practice]` = common Indian/Kerala site practice or my own synthesis, **not** tied to a fetched page. Treat as a
  sensible default, not as evidence.
- `[uncertain]` = weak, single-source, marketing-blog, or conflicting evidence. Confirm before it drives a client figure.
- Nothing here is a code requirement. KMBR/NBC clauses were **not** verified in this research (see section 8). Several
  guides warn that NBC 2016 has been superseded by SP 7:2026 [S17][S26][S52] - I could not read that text.
- Source quality: Onmanorama home features and firm/manufacturer pages are Kerala-specific. A large share of the
  dimension tables come from one Indian guide site (Studio Matrx) and from national brand blogs; they agree well with
  each other but are not Kerala-specific. Coohom articles are content marketing and are marked `[uncertain]`.

---

## 1. Furniture layout rules, room by room

### 1.0 Universal clearances

| Item | Minimum | Comfortable | Source |
|---|---|---|---|
| Main walkway / corridor | 900 | 1000-1200 | [S2] |
| Secondary single-file path | 600 | 700-750 | [S2] |
| Clear space around loose furniture | 600 | - | [S28] |
| In front of a wardrobe | 750 | 900 | [S2] |
| Hinged shutter swing to allow for | 450-600 | - | [S8] |
| Door leaf swing arc | leaf width (750-1000) kept empty | - | [practice] |

### 1.1 Living room (formal living) and family living

Kerala houses of 1,750-4,300 sq ft in recent features almost always have **two** seating rooms: a formal living near
the sit-out, and a family living (TV) near the dining; two-storey houses add an upper living/lounge with a second TV
and a balcony [S33][S34][S36][S38]. The formal living often has the showpiece (double height, chandelier, feature
wall); the TV wall is frequently in the *family* living, not the formal one [S34][S36]. `[practice]` If only one
living room exists, it carries the TV.

Sofa sizes (overall, mm):

| Piece | Length | Depth | Height | Source |
|---|---|---|---|---|
| 1-seater / armchair | 810-1020 | 750-1000 | 810-970 | [S41][S28] |
| 2-seater | 1270-1650 | 760-910 | 810-970 | [S41] |
| 3-seater | 1830-2290 (typ. ~2100) | 810-1000 | 760-1020 | [S40][S41][S28] |
| 4-seater | 2410-2790 | 860-1020 | 860-1020 | [S41] |
| L-shape, long arm | 2410-2920 | 760-970 | - | [S41] |
| L-shape, short arm | 1520-1910 | 760-970 | - | [S41] |
| Wooden-frame set (Kerala teak "sofa set") | 1 str 810-1020, 2 str 1270-1570, 3 str 1830-2130 | - | - | [S41] |
| Seat height | 420 (400-450) | | | [S2] |
| Coffee table | 900-1000 x 450-600, top 400-450 high | | | [S28][S2] |
| Sofa front to coffee table | 400-450 | | | [S2] |
| Side table | 500-750 square/round | | | [S28] |

Choosing the arrangement `[practice]`, consistent with the features above:

- **3+1+1 or 3+2** (U or L around a centre table): formal living, traditional and fusion homes, wooden-frame sets.
  Needs a room about 3.6 x 4.2 m or larger.
- **L-shaped lounger**: family living and compact/contemporary homes; recent Kerala features describe a single
  L-shaped lounger facing a slim TV unit [S33]. Works from about 3.0 x 3.6 m.
- **3-seater + 1 or 2 accent chairs**: rooms under ~11 sq m.

TV wall:

| Item | Value | Source |
|---|---|---|
| Viewing distance, 4K | at least ~1.2 x screen diagonal | [S42] |
| Viewing distance, Full HD | 1.5-2.5 x screen diagonal | [S42] |
| Alternative rule | 1.5-2.5 x screen *width* | [S2] |
| TV centre height (wall-mounted) | 1000-1100 above floor (seated eye line) | [S2] |
| TV unit (low console) | 1000-2000 long, 400-500 deep, 500-750 high | [S28] (source figures inconsistent; `[uncertain]`) |
| Floating console `[practice]` | 1500-2400 long, 350-450 deep, top at 450-500, underside 250-300 above floor | [practice] |

Working table for the script (screen diagonal -> width, and distance band = 1.2x to 2.5x diagonal; computed by me from
the rules in [S42]):

| TV | Screen width (mm) | Distance band (mm) | Typical Kerala room |
|---|---|---|---|
| 43" | 950 | 1300-2700 | bedroom, upper lounge |
| 55" | 1220 | 1700-3500 | family living 3.3-4.0 m deep |
| 65" | 1440 | 2000-4100 | living 4.0 m+ |
| 75" | 1660 | 2300-4750 | large living / home theatre |

Rules: TV on a wall without windows (glare) and not opposite a large window `[practice]`; main sofa faces it square
on; nobody's back to the entrance door if avoidable `[practice]`; keep 900 circulation behind or beside the seating
group [S2]; do not put a sofa in front of an inward-opening door [S41].

### 1.2 Dining

| Seats | Rectangular top | Round top dia. | Comfortable room | Source |
|---|---|---|---|---|
| 4 | 1200 x 750 | 900-1050 | 2700 x 2400 | [S24] |
| 6 | 1650 x 900 (shop sizes 1500-1800 x 900) | 1200-1350 | 3300 x 2700 | [S24] |
| 8 | 2100 x 1000 | 1500+ | 3900 x 3000 | [S24] |

- Edge length per diner ~600; table top 750 (730-780); chair seat 450 [S24][S2].
- Clearance from table edge: 760 against a wall with no traffic; 900 to pull out and sit; 1050 to walk behind a
  seated person; 1150-1200 when carrying dishes [S24]. Tight minimum to pull a chair: 750 [S2].
- A six-seater is the Kerala default in the houses reviewed, usually custom-made in wood [S33][S34][S35].
- Bench on the wall side saves ~300 of clearance `[practice]`.
- **Crockery unit**: freestanding 1800-2000 high; width under 1200 for rooms below ~9 sq m, up to 1500 for 9-14 sq m,
  full wall above that; keep 450-600 between unit and table (more if it is a route) [S56]. Depth not given by the
  source; `[practice]` 350-450. A recessed buffet alcove ~450 deep is the cheap way to get a serving ledge [S24].
- **Wash basin near dining (Kerala habit)**: recent Kerala features list a wash space/wash station beside the dining
  in house after house [S33][S38], and one tropical-modern feature treats the wash counter as a coloured feature
  [S31]. Guidance: put it in a niche or corner beside the dining, screened by a partition if in view [S12]; counter at
  about 760-900 above floor [S12]; basin at least 400-500 wide [S12]; keep ~1200 clear where it is also a passage
  [S12]; stone counter (granite/quartz/marble), cabinet below hiding the trap, concealed supply planned at
  construction [S12]. `[practice]` Typical Kerala wash counter: 900-1200 long x 450-550 deep, counter-top or
  under-counter basin, mirror with backlight, towel ring, a floor trap, tiled or stone dado to 1200. Never visible
  axially from the main door; common-toilet door opens off the wash niche, not off the dining itself.
- Pendant over the table: underside 750-850 above the table top at a ~3.0 m ceiling; raise ~75 for each extra 300 of
  ceiling; fitting width half to two-thirds of the table width; linear or twin pendants over long tables [S24].
  **Kerala conflict:** a ceiling fan is also wanted over the dining - see 4.4.

### 1.3 Bedrooms

Bed/mattress sizes used in India (not standardised - check the actual product) [S16]:

| Bed | Mattress W x L | Minimum room | Note |
|---|---|---|---|
| Single | 910 x 1900 | 2.4 x 2.4 m | |
| Double | 1220 x 1900 | 2.7 x 2.7 m | |
| Queen | 1520 x 1980 (also 2030) | 3.0 x 3.0 m | most common in children's/guest rooms |
| King | 1830 x 1980 (also 1900, 2130) | 3.0 x 3.7 m | master bedroom default |

- Frame adds 20-60 per side (100+ for upholstered platform beds); headboard adds 50-150 to the length [S16].
  Script footprint: queen 1650 x 2100, king 1950 x 2100 `[practice]` derived from [S16]. The current script's
  1.5/1.8 x 2.05 is the mattress, slightly small as a frame.
- Clearances: main side 700-750 (600 tight); second side 600-750 (450-500 tight); foot to wall or wardrobe 700-900
  (600 tight); storage bed drawers need 450-600 of floor [S16]. [S2] gives 600 minimum each side and 750 at the foot.
- Side tables 450-600 wide (400 tight) [S16]; mattress top 550-600 above floor [S2].
- Master bedrooms in recent Kerala features: 12x14 ft (3.66 x 4.27 m) and 18x13 ft (5.5 x 4.0 m) with wardrobe,
  dressing area, study station and attached bath [S33][S38].

Wardrobes:

| Item | Value | Source |
|---|---|---|
| Carcass depth, hinged | 600 (about 550 clear) | [S8] |
| Carcass depth, sliding | ~650 | [S8] |
| Main height | ~2100 (7 ft) | [S8][S43] |
| Loft above | 450-600 high up to the slab, 600 deep | [S8] |
| Hinged shutter width | 450-600 each (keep at or below 600 for the hinges) | [S8][S43] |
| Sliding shutter width | 900-1200 each; sliding needs a run of at least ~1800 | [S8][S43] |
| Preferred continuous wall run | 2400 or more | [S8] |
| Long-hang bay | 900-1200 wide, rod ~2000 | [S8] |
| Double hang | rods at ~1000 and ~1950 | [S8] |
| Shelves | 300-450 deep, 300-350 apart; saree shelves ~450 deep | [S8] |
| Drawers | 500 deep, at 400-1000 height | [S8] |
| Walk-in, one side | ~1.5 x 2.1 m, 900 aisle | [S8] |
| Walk-in, two sides | ~2.4 x 2.4 m, 1000-1100 aisle | [S8] |

- Length per person: no source gives a per-person rule; one gives a couple baseline of 14-22 running feet of hanging
  across levels, 10-16 shelf compartments and 6-10 drawers [S8]. `[practice]` Rule for the script: **1.2 m of
  full-height wardrobe per adult, 0.9 m per child, minimum 1.8 m in any bedroom, 2.4-3.0 m in the master**, plus loft.
- Hinged vs sliding: hinged shows the whole interior but needs 450-600 swing plus standing room; sliding needs no
  swing but shows half at a time and is ~50 deeper [S8]. `[practice]` Use sliding when the clear space in front of
  the wardrobe is under 900; hinged otherwise (cheaper, fewer track problems in humid air).
- Leave a ventilation gap behind the carcass and avoid tight contact with external or damp walls [S8][S26][S46].
- Dresser `[practice]`: 600-900 wide x 400-450 deep, top at 750, mirror to 1800; usually at the wardrobe end or in the
  dressing passage to the bathroom; never with the mirror facing the bed foot (common vastu request `[uncertain]`).
- Study table: 1000-1200 wide for laptop + monitor, 1200-1400 for two screens; 600-750 deep (450-500 console depth
  is the floor); 720-750 high; window to the side of the screen, not in front or behind [S44].
- Bay-window seat: Kerala features show window-seat alcoves in bedrooms, family living and the upper lounge
  [S34][S38]. The source consulted gives no numbers, only seat-with-storage types and a cost of about Rs 25,000 to
  1.5 lakh [S45]. `[practice]` Seat 450 high including cushion, 450-600 deep (750+ to lounge), 1200-2100 long, 75-100
  foam, stone or timber top, drawers or lift-up lid.

### 1.4 Kitchen (Kerala pattern: show kitchen + work area)

Observed pattern in 2026 Kerala features: an **open pantry / breakfast counter** facing the dining, a **main
(modular) kitchen**, and a **work area / working kitchen** behind it for the heavy daily cooking; in one house the
working kitchen is larger than the 10x10 ft main kitchen, and another lists three zones (open pantry with induction
hob, main kitchen, heavy-duty work area) [S33][S34][S35][S38]. A Kerala daily notes that many homes run a wood-fired
hearth alongside gas, so the modular kitchen is kept compact [S1]. `[practice]` The work area takes the second sink,
grinder/mixie, fish cleaning, firewood or biogas stove, washing machine and the service door; a store room and a
servant/common toilet often open off it.

| Item | Value | Source |
|---|---|---|
| Counter height (finished) | 850-900; Kerala daily: 85-90 cm; other guides 810-915 | [S1][S50][S2][S9] |
| Counter depth | 600 (base carcass 560-580, 20-40 overhang) | [S50][S9] |
| Plinth / kickboard | 100-150 high, recessed 50-75 | [S50] |
| Wall cabinet | 600-720 high, 300-350 deep | [S50] |
| Counter to wall cabinet | 450-600 | [S50][S9] |
| Above the hob | no wall cabinet; chimney instead, >= 600 clear | [S50] |
| Chimney above hob | 650-760 (26-30 in) | [S23] |
| Chimney width | 600 for 2-4 burners, 900 for 3-5; at least hob width | [S23] |
| Chimney suction | 400-1000 m3/h; heavy frying 1000-1200 m3/h | [S23][S22] |
| Duct | 150 dia; run <= ~3.6 m, <= 2 bends; core hole ~150 at ~2.1 m | [S23][S50] |
| Tall unit | 2100-2400 high, 560-600 deep, 600 wide module | [S50] |
| Aisle, one cook | 1000 minimum, 1050-1200 better | [S2][S50] |
| Aisle, two cooks / parallel | 1200-1400 | [S2] |
| Work triangle | each leg 1200-2700, total 4000-8000, no through traffic | [S50] |
| Kerala daily's rule | hob, fridge, sink each within about 1.5 m | [S1] |
| Sink to hob | 1200-1500 apart | [S22] `[uncertain]` |
| Hob cut-out (4 burner) | 560 x 490 | [S50] |
| Gas cylinder base unit | ventilated, >= 600 x 600 | [S50] |
| Island / breakfast counter, dining side | 900-1050 high (900-1100) | [S2] |

Minimum room by layout: straight 3.0 x 1.5 m; parallel 3.0 x 1.8 m; L 2.4 x 2.4 m; U 3.0 x 2.4 m; peninsula
3.0 x 3.0 m; island 3.6 x 3.6 m [S50].

Positions `[practice]` unless cited:

- Hob on an external wall (shortest duct), not under a window; many Kerala clients ask for the cook to face east and
  the kitchen in the south-east or north-east [S1].
- Sink under the window, 1200-1500 from the hob [S22]; dishwasher/drainer beside it.
- Fridge at the dining end of the run so family use does not cross the cook; tall unit (oven/microwave/pantry)
  next to the fridge at one end, never in the middle of a run.
- 300 minimum landing each side of the hob and 450-600 beside the sink `[practice]` (the guides fetched do not give
  landing sizes).
- Breakfast counter `[practice]`: 1050-1100 high x 350-450 deep with 250-300 knee overhang and 600 per stool, or a
  750-high table-height extension; stools 650 (for 900 counter) or 750 (for 1050).
- Work area `[practice]`: counter 600 deep at 800-850 (a lower 750-800 stretch for grinding and kneading),
  double-bowl or deep single sink, grinder niche with a 16 A socket, washing machine bay 650 x 650, open stainless
  or WPC shelves for large vessels (uruli, cheenachatti, pressure cookers: 400-450 deep shelves), grilled openings
  for cross-ventilation. Grills on windward and leeward sides, powder-coated MS or SS 304/316, bars 120-150 apart
  [S22] `[uncertain]`.
- Counter stone: granite (black is the Kerala default), quartz, full-body vitrified slab [S1][S25][S35][S38].

### 1.5 Bathrooms

| Item | Value | Source |
|---|---|---|
| WC bay width | >= 760 | [S17] |
| Clear in front of WC | >= 600 | [S17] |
| Walkway between fixtures and partition | 700-750 | [S17] |
| Basin / vanity width | 600-700 | [S17] |
| Shower (wet zone) | 900 x 900 minimum, 900 x 1200 comfortable | [S17] |
| Glass partition | 1800-2000 high, 8-10 mm toughened; or 900-1000 dwarf wall + glass | [S17] |
| Floor falls | wet 1:50 to the drain; dry 1:100 to a small trap | [S17] |
| Kerb at glass line | 0-12 upstand or flush linear drain | [S17] |
| Door | 600-750 leaf, opening into the dry zone | [S17] |
| Sample workable plan | 2400 x 1800 | [S17] |
| Too small for a fixed screen | under ~1.2 x 1.5 m | [S17] |
| Floor tile slip rating | wet R11+, dry R10+ | [S17][S52] |

- Order from the door: basin (dry) -> WC -> shower (wet) at the far end, window/ventilator over the wet end
  `[practice]`. Vanity `[practice]`: 600-900 wide x 450-500 deep, top at 800-850, wall-hung with 200-250 clear below;
  WPC or marine-ply carcass [S3].
- Bathroom ceilings: moisture-resistant gypsum, fibre-cement or calcium-silicate board; ordinary gypsum sags in
  sustained high humidity [S26][S4].

### 1.6 Pooja room / prayer unit

| Type | Size | Source |
|---|---|---|
| Enclosed room, 2-3 people | 1.5 x 2.1 m (5 x 7 ft); suits homes above ~1,500 sq ft | [S18] |
| Room for elaborate rituals | 2.7 x 2.7 m with ~1.2 m around the centre | [S18] |
| Alcove / niche depth | 380-450 | [S18] |
| Wall shelf mandir | 200-250 deep, 300-450 wide | [S18] |
| Standalone unit | 750-1500 wide; needs ~1050 of blank wall | [S18] |
| Idol base height | 800-900 for standing prayer; idols above navel level | [S18] |
| Platform for seated prayer | ~450 clear above the platform | [S18] |
| Door | 750 x 2100; ceiling ~2.6 m with false ceiling | [S18] |
| Kerala examples | 1.5 x 1.2 m alcove; 0.9 x 0.9 m shrine; under-stair niche | [S51] `[uncertain]` |

Kerala character: teak/jackwood or teak-veneer unit, brass bells, nilavilakku on a low plinth, carved panel or CNC
jali with warm backlight, red-oxide or stone floor, laterite backdrop [S5][S51]. North-east location, not in a
bedroom (vastu custom) [S18]. Christian and Muslim homes replace this with a prayer niche/altar shelf or a prayer
room with clear floor - a colonial-style Angamaly house places a prayer area off the foyer behind a timber and
fluted-glass screen [S37]. Ventilate for lamp and incense smoke; keep flame clear of shutters [S18].

### 1.7 Foyer and shoe storage

No Kerala-specific dimension source was reachable. `[practice]`: shoe cabinet 300-350 deep (400 for angled
pull-outs), 900-1200 long, 900-1100 high with a counter, or full-height 2100; seat 450 high x 350-400 deep x 600-900
long beside it; mirror and key ledge. In Kerala footwear is left at the sit-out, so a second low rack or bench with
shoe drawer belongs **outside** at the sit-out; umbrella stand/hooks at the door (the work area is also used for
drying umbrellas [S22]). A screen (timber slats, CNC jali, fluted glass) between the foyer and the living or prayer
area is the usual privacy device [S14][S37].

### 1.8 Stair and under-stair

- Kerala features show MS-stringer stairs with teak treads beside a textured wall with a pendant in the well [S33],
  cast-iron or carved timber balustrades [S37][S31], and oxide-finished treads [S31].
- Under-stair uses: closed storage with drawers, shoe/coat store, study nook, reading seat, washing-machine utility,
  powder room, dressing corner [S53]; pooja niche [S51]; pebble court or planter at the stair foot [S14].
  `[practice]` In Kerala the dining wash basin and the common toilet are very often tucked under or beside the stair.
- `[practice]` Headroom: seating/desk needs 1500+ clear, standing use (basin, WC) 2000+, storage anything.

### 1.9 Upper family lounge

Second TV, a lounger sofa, and a balcony door; often overlooks the double-height living across an open bookshelf or
railing; bay-window seats [S33][S34][S36]. Rules as 1.1 with a 43-55" TV. `[practice]` Add a study/library wall and a
pantry counter (kettle, small fridge) when the kitchen is far below.

### 1.10 Home office

Desk 1000-1400 x 600-750 x 720-750 high; screen at arm's length (500-700), window to the side; ambient plus a task
lamp [S44]. `[practice]` 900 clear behind the chair (750 minimum), closed storage 400 deep, a guest chair in rooms
above 9 sq m, plain wall behind the chair for video calls.

### 1.11 Balcony

`[practice]` Two chairs and a 450-600 table need about 1.5 x 1.2 m clear; outdoor-grade (teak, cane/rattan,
powder-coated aluminium) furniture; planters at the parapet; R11+ tile [S52]; clothes drying goes to the utility
terrace instead - one Kerala feature uses a covered roof deck under the truss for drying and storage, which also
shades the slab [S38].

### 1.12 Sit-out (poomukham) and charupadi

- The charupadi is a built-in timber seat along the verandah edge with a contoured, slatted, outward-leaning backrest;
  half-back and full-height versions exist; traditionally teak, with carved brackets; it can also line an inner
  courtyard edge [S39]. The source gives no dimensions.
- `[practice] [uncertain]` Modelling proportions: seat 400-450 high, 400-450 deep, backrest 400-500 high leaning out
  10-20 degrees, baluster slats at 100-150 centres, run between verandah pillars. Verify against a carpenter's
  template before issuing a drawing.
- Contemporary sit-outs: two cane or teak easy chairs with a small table, or a rattan swing [S31]; leather-finish
  black granite floor [S31]; brass bell at the door [S13].

### 1.13 Courtyard (nadumuttam)

- Recent houses keep a courtyard as the organising space: semi-open plan around it, dining and family living opening
  to it through sliding or folding glass [S34][S35][S38].
- Rain control is always addressed: toughened-glass pergola roof, metal grill plus glass, or a motorised shutter
  over the opening [S34][S35][S38].
- Floor: terracotta tile, river pebbles with pavers, or artificial grass; plants, a water bowl or fountain, an idol
  or sculpture as the axial focus [S34][S35][S38][S14][S31].
- `[practice]` Typical size 2.4 x 2.4 to 3.6 x 3.6 m, floor 150-300 below the surrounding floor with a 300-450 wide
  sitting ledge; drain with a trap if open to sky.

---

## 2. Style families seen in Kerala

Colours are approximate sRGB hex chosen by me to match the descriptions; they are a starting palette, not measured.

### 2.1 Contemporary / minimal (the mainstream modular look)

- Palette: light neutral base (warm white `#F2EEE6`, greige `#CFC8BC`), one earthy accent wall - terracotta
  `#B4633C` or olive `#6B7A4B` [S13][S14]; mid-oak laminate `#B08A5E`, charcoal `#4A3A2E`.
- Materials: laminate or acrylic shutters on plywood/HDHMR, back-painted glass, quartz or granite, two- or three-tone
  wardrobe fronts with a mirror panel, lacquered-glass sliders [S13].
- Signature: floating TV unit with back panel, niche shelves, one accent wall, decorative grille/semi-partition
  between living and dining or dining and kitchen [S14], indoor plants.
- Ceiling/lighting: gypsum false ceiling with warm profile lights and recessed downlights; most room lighting moved
  into the false ceiling [S4][S33].
- Accent walls: fluted/slatted timber-look panels, textured paint, wallpaper behind the bed [S33].
- Floor: 600x1200 or 800x1600 vitrified in matt/satin; wood-look tile in bedrooms [S52].

### 2.2 Tropical modern (currently the most published Kerala style)

- Palette: off-white polished plaster `#EFEBE2`, exposed-concrete grey `#B9B5AC`, laterite red-brown `#A8502F`,
  teak `#8A5A36`, deep leaf green `#4F6B4A`, black metal `#2B2B2D`.
- Materials: laterite or brick cladding, exposed concrete ceiling, Kadapa/kota stone, leather-finish granite,
  terrazzo, oxide floors, athangudi tile insets, timber louvres [S31][S34].
- Signature: interior courtyards visible from most rooms, double-height living or dining, sliding glass to patios,
  bay-window seats, brick or laterite accent wall behind the TV, custom ash/teak dining table, rattan and cane
  [S31][S33][S34].
- Ceiling/lighting: little or no false ceiling in main rooms; pendants dropped in double heights; daylight via
  courtyards and clerestories [S31][S34].
- Kitchen: WPC and laminate cabinets with quartz, work area behind [S34].

### 2.3 Traditional Kerala (tharavadu / nalukettu vocabulary)

- Palette: lime white/cream `#F3ECD9`, red-oxide `#9C3B2A`, terracotta `#B5673F`, dark teak `#6B4226`, brass
  `#B5893C`, mustard `#C9A227`, banana-leaf green [S5].
- Materials: teak, jackwood (plavu), anjili, mahogany; clay tile; laterite; brass and bronze [S5][S1].
- Signature: charupadi at the sit-out [S39]; carved pillars, including salvaged timber or stone pillars reused
  [S31]; nadumuttam [S35]; timber-boarded ceiling [S35]; nilavilakku, para, mural painting [S35][S5]; wooden swing
  (aattukattil); four-poster or carved bed; cane-back chairs; open shelves for brass and copper vessels [S5][S13].
- Ceiling/lighting: timber ceiling or exposed rafters instead of gypsum; brass hanging lamps, cane or wooden
  pendants, warm 2700 K sources [S5].
- Floor: red or black oxide, terracotta, athangudi; glossy porcelain looks wrong here [S5].
- Curtains: white/beige cotton and linen; timber louvred shutters [S5].

### 2.4 Fusion (traditional elements in a modern shell)

- A flat or truss-and-tile roof house with a nadumuttam, antique-finish custom furniture, timber ceiling in the
  formal living only, and a fully modular three-zone kitchen [S35]; modern rooms with one heritage piece (swing,
  trunk, writing desk, dinner wagon), hand-carved shutters, Kerala mural or patterned wallpaper in the corridor
  [S13].
- Palette: contemporary base plus teak, brass and one deep colour (peacock teal `#2F5D62`, oxide red, or mustard).
- Floors: vitrified in general areas with athangudi or terracotta insets in the courtyard, pooja and sit-out
  [S31][S35].

### 2.5 Colonial (Indo-European verandah bungalow)

- Signature: wide wrap-around verandah, arches, double-height living/dining with panelled clerestory windows,
  cast-iron stair railing, brass handles with enamel, teak kitchen shutters, timber and fluted-glass screen,
  chandelier, folding-sliding doors to the lawn [S37].
- Palette `[practice]`: white/ivory walls `#F5F2EA`, dark-stained teak `#5A3A22`, sage or bottle green `#7F9A8C` /
  `#3F5F4A`, chequered or patterned cement tile, antique brass `#A9844A`.
- Ceiling: high, plain or timber-boarded with cornice; ceiling fans on long down-rods; no cove bands `[practice]`.

### 2.6 Luxury (large Malabar/Thrissur/Gulf-returnee houses)

- Signature: double-height living with a crystal chandelier, glass partition between formal and family zones,
  timber wall panelling in bedrooms, gold-tone metal trims, natural stone, white kitchen with timber, upper lounge
  overlooking the void, layered lighting [S36].
- Palette: warm white `#EFEAE2`, beige marble `#EDE7DC`, walnut veneer `#6E5038`, champagne gold `#C2A46B`, charcoal.
- Floor: Italian marble or marble-look large slabs (800x1600, 1200x1200, 1600x3200) [S52]; real marble etches with
  lemon and turmeric, so marble-look porcelain is the practical substitute [S52].
- Ceiling: multi-level gypsum with coves, veneer or timber trims [S4][S13].

### 2.7 Cross-style reference

| Element | What is common | Source |
|---|---|---|
| Vitrified sizes | 600x600 and 800x800 (safe, budget); 800x1600, 1200x1200, 1600x3200 large format; 600x1200 very common in Kerala showrooms `[practice]` | [S52] |
| Floor finish | matt/satin/anti-skid replacing high gloss; matt in kitchens and wet-prone areas | [S52][S20] |
| Tile buying | 10 % extra for cutting; 1-2 tile types across the house; watch size variation in unbranded tile | [S20] |
| Stone | granite Rs 50-250/sq ft, kota/tandur 30-80, Italian marble 250-1,500+ (material only, national) | [S52] |
| Wood | teak, mahogany, anjili, jackwood solid; veneer over ply as the cheaper route (25-30 % saving in one example) | [S1][S5][S51] |
| Accent walls | single-colour highlight wall; timber panelling; exposed brick/laterite; wallpaper; mural; textured plaster | [S14][S13][S33][S34] |
| Partitions | decorative grilles/CNC jali, timber slats, fluted glass | [S14][S37] |
| Window dressing | sheer + blackout curtains in bedrooms/living; roller or zebra blinds in kitchens, baths, balconies (fabric holds dust and damp) | [S55] |
| Curtain mounting | `[practice]` track in a 150-200 false-ceiling pelmet or rod 150-200 above the lintel, 150-250 past each side, hem 10-15 off the floor, 2x fullness | [practice] |
| Smart features | gate automation, CCTV, smart lighting and curtains | [S13] |

---

## 3. Materials for Kerala humidity and the coast

| Material | Use it for | Avoid it for | Source |
|---|---|---|---|
| BWP / marine plywood (IS 710) | kitchen base units, sink unit, wardrobes on external walls, bathroom storage; one guide says BWP throughout for Kerala/Konkan/Goa | - (cost only) | [S3][S26][S8] |
| BWR plywood (IS 303 type I) | dry-room wardrobes, TV units, lofts, beds | sink/wet units | [S26][S15] |
| MR / commercial plywood | - | damp zones, ground floors | [S26] |
| HDHMR | shutters, routed/fluted panels, TV wall panels, painted finishes | kitchen base carcasses, anywhere with standing water | [S3][S26] |
| MDF (ask hardwood vs softwood) | dry decorative panels only | any damp zone (swells 25-50 %) | [S26][S15] |
| Particle board | - | everything in Kerala | [S26][S46] |
| WPC / "multiwood" (PVC foam board) | sink unit, vanity, bathroom doors/frames, work-area shelving | tall wardrobes and long heavy shelves (creeps) | [S3] |
| Solid teak/mahogany/jackwood | doors, stairs, feature furniture | wide unsealed panels (movement, pests, cost) | [S15][S1] |
| Stainless steel / powder-coated steel kitchen | work-area units, coastal kitchens | - (noise, fewer colours) | [S15][S1] |
| Ferro-cement slabs (25 mm) | kitchen and work-area carcass shelves, a known Kerala budget method | - | [S1] |

72-hour soak thickness swell quoted by one guide: BWP 5-10 %, HDHMR 8-12 %, BWR 10-15 %, MR 15-20 %, MDF 25-50 %,
particle board 35-55 % [S26] `[uncertain: single source]`.

Shutter finishes:

| Finish | Indicative rate | Behaviour in humidity | Use | Source |
|---|---|---|---|---|
| Laminate (1 mm HPL, matt) | Rs 90-180/sq ft of shutter surface; Rs 800-1,400/sq ft finished kitchen shutter | best; PUR edges last ~6-8 yr | hob run, sink run, wardrobes | [S8][S27] |
| Membrane (PVC foil) | Rs 150-280 / Rs 650-1,000 | foil lifts with heat above ~60 C; 2-3 yr edges | cool dry doors only; not within 600 of the hob | [S8][S27] |
| Acrylic | Rs 250-450 / Rs 1,400-2,200 | scratches, fingerprints; 3-5 yr edges | display side, tall units; 300+ from the burner | [S8][S27] |
| PU paint | Rs 350-600 | needs skilled application; `[uncertain]` whites may yellow | bedrooms, living | [S8] |
| Veneer + polish | - | needs sealing all round; natural look | TV wall, pooja, doors | [S13][S51] |

Detailing that matters more than the board:

- 2 mm PVC edge banding on every edge, PUR-bonded rather than EVA; balancing laminate on the back [S26][S27].
- Hardware: stainless or coated; **SS 316 within about 5 km of the sea**, 304 inland; no zinc-plated fittings [S26].
  Powder-coated or stainless grills and metal furniture [S22][S46]. Soft-close branded hinges are the package norm
  [S49].
- ~15 mm ventilation gap behind units on external/wet walls; do not push wardrobes hard against external walls
  [S26][S46][S8].
- Marine silicone at sink and counter joints; 100 raised plinth in utility zones; floor falls 1:60-1:80 [S26].
- Breathable paint on the inside of external walls; no vinyl emulsion on damp walls [S26].
- Moisture-resistant, calcium-silicate or fibre-cement board for ceilings in baths, kitchens and coastal houses [S4][S26].
- Pre-monsoon pest control and annual termite inspection; silica gel/camphor in wardrobes [S46][S32][S8].
- Real timber floors are a poor fit for monsoon humidity; use wood-look tile or SPC [S52].
- Marine ply supply can be tight in Kerala - lock it in early [S15] `[uncertain: 2018 page]`.

---

## 4. Lighting

### 4.1 Layers and targets

| Layer | Fittings | Level | Source |
|---|---|---|---|
| Ambient | downlights, cove, profile | 100-300 lux | [S29] |
| Task | pendants, under-cabinet strip, desk/bed lamps | 300-750 lux | [S29] |
| Accent | spots, picture lights, wall-wash | 3-5x ambient | [S29] |
| Decorative | chandelier, brass lamp, cane pendant | n/a | [S29][S5] |

Lux targets (quoted by a guide as IS 3646-based; I could **not** confirm a residential table in the IS 3646 Part 1
text I fetched, which covers working interiors [S19] - treat as design targets, `[uncertain]` as code values):

| Space | Lux |
|---|---|
| Living, general / reading | 100-200 / 300-500 |
| Dining table | 200-300 |
| Kitchen, general / counter and hob | 200-300 / 300-500 |
| Bedroom, general / bedside | 50-100 / 200-300 |
| Study desk | 300-750 |
| Bathroom, general / mirror | 100-200 / 500-750 |
| Pooja | 100-150 plus accent on the idol |
| Stairs and corridors | 100-150 |
| Inside wardrobe | 200-300 |
| Entrance (outside) | 50-100 |

All from [S29].

### 4.2 Colour temperature and quality

- 2700-3000 K in living, bedrooms, dining, pooja; ~4000 K in kitchen, work area, study and bathrooms; one CCT per
  room for ambient and task [S10][S29]. Coves 2700-3000 K, never 6000-6500 K [S54].
- CRI 90+ in main rooms, 80 acceptable in corridors and stores [S29].
- Mirror light from the sides or a backlit mirror, not only overhead [S29].
- At least 2-3 circuits per main room (ambient / task / accent), dimmable ambient [S29].

### 4.3 Downlights, coves, profiles

| Rule | Value | Source |
|---|---|---|
| Downlight spacing | about half the floor-to-ceiling height | [S10] |
| At ~2.7 m ceiling | 1.0-1.3 m apart, first row 0.6 m from the wall | [S10] |
| At ~3.0 m ceiling | 1.2-1.5 m apart, 0.6-0.9 m from the wall | [S10] |
| At ~3.6 m ceiling | 1.5-1.8 m apart, 0.9 m from the wall | [S10] |
| Task downlights over counters | 0.6-0.9 m apart, over the counter edge | [S10] |
| Typical fitting | 6-15 W, ~500-1,200 lm; wide beam 60-90 degrees at 2.7-3.0 m | [S10] |
| Cove drop (ledge to slab) | 150-250 | [S54] |
| Cove lip above the strip | 50-100 | [S54] |
| Cove ledge width | 75-150 | [S54] |
| Strip setback behind the lip | 40-75 | [S54] |
| Minimum plenum | 75-80 between board and slab | [S4] |
| Profile light | aluminium channel with opal diffuser, continuous run | [S29][S54] |
| Strip power `[practice]` | 10-14 W/m, 120 LEDs/m or COB, 24 V, driver in an accessible spot | [practice]; access point from [S29] |

### 4.4 Fans and false ceilings (critical in Kerala)

| Rule | Value | Source |
|---|---|---|
| Blade height above floor | 2.1 m minimum; 2.4-2.7 m is better | [S30] |
| Blade to ceiling above | 200-250 minimum; rule of thumb 0.2 x sweep | [S30] |
| Blade tip to wall | 450 minimum; 600 for a 1200 fan | [S30] |
| Sweep by room area | up to 7 sq m: 750-900; 7-13 sq m: 900-1050; 13-21 sq m: 1100-1200; 21-37 sq m: 1250-1400 | [S30] |
| Fixing | always to the slab hook / extra bracket, never to the gypsum frame | [S11] |
| Typical plenum | ~200 | [S11] |

Consequences for the generator `[practice]`, reasoned from the numbers above:

1. Slab at 3.0 m, perimeter cove band 200-250 down, centre left at slab level -> fan blades at ~2.65 m with 250+ above
   them. This "island left open" tray is why the perimeter-cove ceiling is the Kerala default: it keeps the fan high.
2. If the whole ceiling is dropped (flat false ceiling), blades end up 250-300 below the board: with a 2.75 m board
   the blades are at ~2.45 m - fine. With a slab below 2.9 m, do **not** drop the fan zone.
3. No downlight inside the fan sweep + 150 (strobing shadow); no pendant within sweep/2 + 300 of the fan centre.
4. Dining: either fan centred and two small pendants at the table ends, or pendant centred and a wall/pedestal fan,
   or two fans flanking a linear pendant on tables of 2.1 m+. The script should pick one explicitly.
5. Long living rooms (over ~5 m): two fans at quarter points rather than one at centre.
6. Bedrooms: fan centred over the bed's lower two-thirds, not over the pillows, and not in front of the AC throw.

---

## 5. Cost benchmarks 2025-2026

Every figure carries its source and date. Kerala-specific figures first. Rs/sq ft x 10.764 = Rs/sq m.

### 5.1 Whole-home interior cost

| Figure | Scope | Source and date |
|---|---|---|
| Rs 400-1,500 / 500-2,500 / 900-4,000 per sq ft (basic / mid / premium) | Kochi, design + execution, aggregator's summary of 5 sources | [S7], prices checked Nov 2026 |
| Rs 5-10 lakh (2BHK), Rs 8-15 lakh (3BHK) | Kerala guide quoted by the aggregator | [S7], 2026, underlying page undated |
| Rs 5-8 / 8-14 / 14+ lakh (2BHK), Rs 8-12 / 12-20 / 20+ lakh (3BHK) by tier | multi-city firm quoted for Kochi | [S7], 2026 |
| from Rs 3.57 lakh (2BHK), Rs 4.23 lakh (3BHK), modular only | national platform's Kochi starting prices | [S7], as on 21 Oct 2026 |
| Rs 8.85 lakh list / Rs 6.37 lakh offer | Kerala firm's "essential woodwork for a 2BHK" package | [S15], page modified 23 Apr 2026 |
| Rs 3-7 lakh (1,000 sq ft flat), Rs 5-10 lakh (2-bed house), Rs 10-30 lakh+ (3,000 sq ft villa) | Kerala blog estimate | [S48], 12 Dec 2023 (older) |
| Materials Rs 500-2,000+/sq ft; design fee Rs 30-200/sq ft or 10-20 % of project | Kerala blog | [S48], 12 Dec 2023 |
| Rs 600-900 / 1,200-1,800 / 1,800-3,000 / 3,000-7,000+ per sq ft (basic/mid/premium/luxury) | national, metro and tier-1 | [S6], 21 May 2026 |
| Rs 1,200-1,800 / 1,800-3,000 / 3,000-6,000+ per sq ft | national | [S58], 24 Mar 2026 |
| Interior decoration ~10 % of the house budget | Kerala daily (rule of thumb) | [S4], Feb 2020 |
| Interiors 25-35 % of construction cost; 10 % contingency | national | [S6], May 2026 |

The Kochi aggregator range is very wide and mixes "modular woodwork only" with full fit-out; the national per-sq-ft
tiers include false ceiling, lighting, paint and loose furniture. `[practice]` For a brief, state which is meant.

### 5.2 Kitchen

| Figure | Scope | Source and date |
|---|---|---|
| Rs 0.8-1.5 lakh budget; 1.5-3 lakh mid; 3-7 lakh+ premium; 10-20 lakh high-end | Kerala modular kitchen | [S21], 16 Jun 2025 |
| Rs 1.85-4 lakh average | Kochi | [S21], 16 Jun 2025 |
| Rs 1.8 lakh (basic laminate) to 6 lakh+ (acrylic on marine ply) | 2.4 x 3.0 m Kerala kitchen | [S25], 20 Jan 2026 `[uncertain]` |
| Rs 2.65 lakh | 2.7 x 2.4 m Kochi kitchen case | [S25], 20 Jan 2026 `[uncertain]` |
| Rs 4.8 lakh | 3.6 x 3.3 m U-shaped Thrissur kitchen case | [S25], 20 Jan 2026 `[uncertain]` |
| Marine plywood ~Rs 700/sq ft; quartz counter ~Rs 1,950/sq ft; accessories Rs 15,000-40,000 each | Kochi case | [S25], 20 Jan 2026 `[uncertain]` |
| Rs 1.25-1.5 lakh (12 rft L), 2.3-3.0 lakh (14 rft L), 5-7 lakh (18 rft U) | national | [S50], 2026 |
| Rs 1,200-1,800 / 2,000-3,000 / 3,000-4,500 / 4,500-12,000+ per sq ft of kitchen floor | national | [S6], May 2026 |
| Modular 20-40 % dearer than carpenter-made | national | [S50], 2026 |
| Correct wet-zone specification adds only Rs 6,000-10,000 per kitchen | national | [S26], 2026 |

Check against the repo: `I01` = Rs 32,000 per running metre. A 14 rft (4.27 m) L-kitchen would be Rs 1.37 lakh -
budget tier per [S50] and the low end of the Kochi average [S21]. The placeholder looks low for a mid-spec kitchen
with a tall unit and accessories.

### 5.3 Wardrobes

| Figure | Scope | Source and date |
|---|---|---|
| Rs 800-1,200 / 1,400-2,000 / 2,000-3,200 / 3,200-8,000+ per sq ft of front | national tiers | [S6], May 2026 |
| Rs 1,400-2,800 per sq ft of front elevation | metro built-in | [S8], 2026 |

No Kerala-specific per-sq-ft wardrobe rate could be read (local rates are posted on Kolo and Instagram, both behind
logins). Repo `I02` = Rs 16,500/sq m = ~Rs 1,533/sq ft, inside the national mid tier.

### 5.4 False ceiling and others

| Figure | Scope | Source and date |
|---|---|---|
| Rs 65-120/sq ft gypsum; grid Rs 50-75; uPVC/PVC Rs 100-180; WPC plank Rs 125 | Kochi supplier listings (approximate, supply+fix not always clear) | [S47], page updated 20 Nov 2026 |
| Rs 55/sq ft false ceiling; Rs 39/sq ft gypsum wall plaster | Kerala daily | [S4], Feb 2020 (historical) |
| Rs 80-150/sq ft | national | [S58], Mar 2026 |
| Rs 120-180/sq ft plain gypsum; Rs 200-300 layered with coves | national | [S6], May 2026 |
| Paint Rs 45-65/sq ft (premium emulsion); Rs 80-150 textures | national | [S6], May 2026 |
| Lighting Rs 30-50 / 100-180 / 250-450 per sq ft (basic/designer/scene) | national | [S6], May 2026 |
| Tile Rs 50-150/sq ft; large-format laying Rs 40-60/sq ft labour | national | [S58][S52], 2026 |
| Bay-window seat with storage Rs 25,000-1.5 lakh | national | [S45], undated |

Repo `I04` = Rs 1,150/sq m = ~Rs 107/sq ft: consistent with the Kochi listings for plain gypsum; a cove ceiling with
LED strip would be nearer Rs 150-250/sq ft by the national figures.

### 5.5 Budget split

Mid-spec 1,500 sq ft 3BHK, Rs 21 lakh, Bangalore example: kitchen 20 %, living and dining 19 %, master bedroom 17 %,
two other bedrooms 22 %, bathrooms 11 %, services and miscellaneous 8 % (source's figures sum to 97 %) [S6], May
2026. `[practice]` Kerala adjustment: add a work-area line (4-6 %) and a wash/pooja/foyer line (3-5 %).

---

## 6. Common mistakes

Climate and material

1. MDF, particle board or MR ply in kitchen bases, vanities and ground-floor wardrobes [S26][S46][S3].
2. HDHMR used as the sink or base carcass; WPC used for tall wardrobes [S3].
3. Wardrobes hard against external walls with no air gap; mould behind [S46][S26].
4. Zinc-plated or SS 304 hardware close to the sea [S26].
5. Membrane or acrylic shutters next to the hob; EVA-glued edges [S27].
6. Plain gypsum in bathrooms/coastal ceilings; ceilings with no access to drivers; pests nesting in the frame [S4][S26][S29].
7. Glossy tile in kitchens, baths, sit-outs [S20][S52]; real marble where turmeric and lemon are used [S52].
8. Copying glass-heavy foreign designs with fixed glazing and no rain shades [S57]; oversized windows with no privacy
   device [S32]; ignoring maintenance and annual termite checks [S32].

Layout

9. Fan dropped too low or hung off the false ceiling; downlights inside the fan sweep [S11][S30].
10. Table clearance under 750-900 so chairs block the route to the kitchen or wash [S24][S2].
11. Bed with one side jammed to the wall in a couple's room; under 600 at the foot in front of a hinged wardrobe [S16].
12. TV opposite a window, or sofa closer than ~1.2x the screen diagonal [S42].
13. Sofa or wardrobe across a door swing; furniture planned after sockets were fixed [S41] `[practice]`.
14. Work triangle legs over 2.7 m, or a route to the work area running through the triangle [S50].
15. Wall cabinet over the hob; chimney under 650 or over 760; duct too long or with many bends [S50][S23].
16. No second sink or grinder point in the work area, so the show kitchen takes the wet work `[practice]`.
17. Wash basin in the line of sight from the entry or the dining table without a screen [S12] `[practice]`.

Lighting and budget

18. One switch per room, mixed colour temperatures, cool-white coves, visible LED dots [S29][S54].
19. Under-lit counters (no under-cabinet strip); overhead-only mirror light [S29].
20. Too many tile types; no 10 % wastage allowance [S20].
21. No 10-15 % contingency for plumbing/electrical changes; comparing quotes without checking ply grade and
    hardwood-vs-softwood MDF [S25][S6][S15].
22. False ceiling everywhere by default - it is optional, costs height, and is hard to keep clean [S4].

---

## 7. Proposals for this repository

Read against the current code: `interiors.py` places bed, headboard, wardrobe, sofa, TV unit, TV, coffee table (at
room centre), a fixed 1.8 x 0.9 six-seater, one or two counters, desk, car and sit-out chairs. It ignores door
positions beyond "wall has a door", never checks clearances, has no hob/sink/fridge, and nothing for toilets, wash,
pooja, foyer, stair, balcony, courtyard. `kbs_studio.py` supports `false_ceiling`, `accent_wall` (`wood_slats`/`none`),
`rug`, `curtains`.

### 7a. Furniture placement rule set

**Geometry inputs to compute once per room** (all available from `plan.json`, `walls`, `openings`):

- `walls[side]`: length, segments free of openings (list of [start, end] along the wall), `is_external`.
- `doors[]`: hinge point, leaf width, swing quadrant (assume swing into the room against the nearer side wall when
  the plan does not say), plus a **door keep-out** = square of leaf width + 100 inside the room.
- `windows[]`: span, sill height. **Window keep-out for tall items** (anything above the sill) = span + 100 each side.
- `entry_door`: the door from circulation/living; `ensuite_door`, `balcony_door` if any.
- `route_graph`: straight 900-wide strips from the entry door to every other door; furniture may not intersect them
  (600 for secondary doors such as a balcony).
- MEP points if present (fan, AC indoor, TV/switch points) - prefer to honour them, else emit a move request.

**Scoring**: for each candidate (wall, position, variant) compute hard checks (inside room, no overlap, no keep-out,
clearances at the *tight* value) and a soft score; keep the best. Fall back to the next smaller variant; if nothing
fits, emit a `warnings[]` entry instead of silently placing.

**Master / bedroom** (order matters)

1. Bed variant by room area: >= 13 sq m king 1950 x 2100; 9.5-13 queen 1650 x 2100; 7.5-9.5 double 1300 x 2000;
   below that single 1000 x 2000 (or two singles for a children's room flag).
2. Headboard wall preference: (a) solid internal wall with no door; (b) wall *not* containing the entry door and not
   the wall directly facing the entry door at bed position (bed should be seen side-on or foot-on, not head-first);
   (c) not under a window if a solid wall exists (if unavoidable, centre on the window and keep sill >= 1100);
   (d) not the wall shared with a toilet wet wall when another exists; (e) AC should be on a side wall, not blowing
   at the head.
3. Position: centred on the free segment; require side clearances >= 600 both sides for double and above (target
   750 on the door side), foot >= 750 (900 if a hinged wardrobe faces the foot). If only one side reaches 600,
   shift to give the entry side 750 and flag `bed_access_one_side`.
4. Side tables 450 x 400 x 500 each side where clearance stays >= 600; one only if not.
5. Wardrobe wall preference: (a) the wall nearest the ensuite/dressing door; (b) wall with the entry door, starting
   from the hinge-side corner behind the door stop (not blocking the leaf); (c) the wall opposite the bed foot only
   if foot clearance stays >= 900 + 600; never on a window wall, avoid external walls when an internal one works
   (humidity), never over an AC or switchboard. Length = max(1.8, 1.2 x adults + 0.9 x children) capped at the free
   segment and 3.0 m; depth 600 hinged, 650 sliding; sliding when front clearance < 900. Height 2100 + loft to
   ceiling-100.
6. Dresser 750 x 450 at the wardrobe end or next to the ensuite door; mirror not facing the bed foot if another spot
   exists.
7. Study table 1200 x 600 on a window-side wall with the window to the user's side; needs 750 behind. Skip in rooms
   under 10 sq m unless `brief` asks.
8. TV (optional, master only) on the wall opposite the headboard, centre at 1100-1200, unit 1200 x 350.
9. Bay-window seat when a window is >= 1500 wide with sill <= 600 and no furniture claimed that wall: 450 high,
   500 deep, window width.
10. Curtains on all windows; rug 1600 x 2300 (queen) or 2000 x 2900 (king) pulled 600 past the foot.

**Living (formal) / family / upper lounge**

1. TV wall (family living, or the only living): longest solid wall with no window and no door, not opposite the
   largest window, visible from the dining if open-plan. Formal living without TV: use the same wall as the
   **feature wall** (panelling, art, console).
2. TV size from depth D between TV wall and the opposite seating wall: seat eye is at D - 100 (unit) - 500 (sofa
   back to eye); pick the largest of 43/55/65/75 whose band (1.2x-2.5x diagonal) contains that distance.
3. TV unit: length = max(1.5 m, 1.5 x screen width) capped at free segment - 300; depth 400; floating at 300, top
   at 500; TV centre at 1050; back panel (slats/fluted/stone) 1.2 x unit length, floor to ceiling.
4. Seating variant by area and style: < 11 sq m: 3-seater 2000 x 900 + one armchair; 11-16: L-shape 2700 x 1700
   (depth 900) *or* 3 + 1 + 1; > 16: 3 + 2 + 1 or L + 2 chairs. Traditional/colonial presets force wooden-frame
   3 + 1 + 1.
5. Main sofa faces the TV wall, centred on the TV axis, back to the opposite wall with 50 gap; if the room is deeper
   than the upper band, float the sofa at the band's upper limit and keep a 900 route behind it.
6. L-shape short arm goes on the side **away** from the entry door and away from the route to the dining; armchairs
   go on the entry side angled 15-20 degrees to the centre table.
7. Coffee table 1000 x 600 x 400 centred on the seating group (not the room), 400-450 from the sofa front.
8. Side table at the open end of the 3-seater; floor lamp in the far corner; console/shoe unit near the entry door
   if the room is the entrance room.
9. Rug: at least under the front legs of all seats; 1600 x 2300 (small), 2000 x 2900, 2400 x 3000.
10. Keep every door route (900) and the sit-out/courtyard sliding door (full width) clear.

**Dining**

1. Seats = occupants rounded up to even, minimum 4, default 6, 8 when occupants >= 7 or room >= 11.7 sq m.
2. Fit test: table + 900 on chair sides + 760 on a dead side + 1050 on any side that is a route. Step down
   8 -> 6 -> 4 -> 4 with bench against the wall until it fits; warn if 4 does not fit.
3. Long axis parallel to the room's long axis; centre on the room minus the kitchen-route strip (shift away from the
   kitchen door by up to 300).
4. Chairs 450 x 500, seat 450: n/2 per long side for 4/6; 8 = 3 + 3 + 1 + 1.
5. Crockery unit 1200-1800 x 400 x 2000 on the solid wall nearest the kitchen door, >= 600 from the table edge
   (900 if it is the route).
6. Wash counter: if the plan has a `wash` room/niche, fill it (counter 900-1200 x 500 at 850, basin, mirror). If
   not, search for a wall segment >= 900 within 3.5 m of the table, adjacent to a toilet or stair wall (plumbing),
   not on the axis from the main entry; else warn `no_wash_near_dining`.
7. Pendant(s) centred on the table at table top + 800 **only if** no fan point lies within 900 of the table centre;
   otherwise two pendants at table quarter points and keep the fan.

**Kitchen**

1. Classify layout from room size (section 1.4 minimums) and free walls: straight, parallel, L, U; peninsula when a
   wall towards the dining is an `opening` >= 1500.
2. Hob: on an external wall segment not under a window, >= 300 from a corner and >= 600 from a door edge; prefer
   the east-facing wall when the brief's `vastu` flag is on.
3. Sink: under the window if one exists, else on the adjacent leg; 1200-1500 from the hob (measured centre to
   centre along the counter), never directly beside it.
4. Fridge 700 x 700 x 1800 at the run end nearest the dining door, door swing clear; tall unit 600 x 600 x 2100
   beside it.
5. Compute the triangle; require each leg 1.2-2.7 m and total 4-8 m, else swap sink/fridge legs; warn if still out.
6. Base units along all assigned legs: depth 600, height 850 (or `design.json` `kitchen.counter_height`),
   plinth 100. Wall units 350 deep x 700 high at 1450-1500 (600 above the counter), omitted over the hob and across
   windows. Chimney 600/900 at hob + 700.
7. Aisle >= 1000 (1200 parallel); if a U leaves < 1000, drop to L.
8. Breakfast counter 1050 high x 400 deep on the dining-side opening with stools at 600 centres.
9. Loft above wall units to the ceiling in "max storage" presets.

**Work area / utility**

Counter 600 x 850 on the longest solid wall; second sink at the window; grinder niche (lower 750 counter, 600 long)
at the end; washing machine 650 bay next to the service door; open shelf rack 1200 x 450 x 1800; optional
smokeless hearth (aduppu) block 1200 x 600 on the external wall under a hood. Keep the door-to-door route 900.

**Toilets**

From door inward: vanity (600-900 x 450 at 850) with mirror -> WC (760 bay, 600 in front) -> shower 900 x 900 /
900 x 1200 at the far/window end with a 1900 glass screen. Door must clear the basin; WC not facing the door if a
side wall position fits.

**Pooja**

Dedicated room: stepped platform 450 deep across the back wall, idol shelf at 850, bell lamp, nilavilakku at centre
front, storage drawer base, double door with jali. No room: wall unit 900 x 400 x 2100 on a north-east wall of
dining/family, not on a toilet wall, not under the stair unless nothing else fits.

**Foyer / sit-out / stair / balcony / courtyard**

- Foyer: shoe cabinet 1000 x 350 x 1000 on the hinge side of the main door + bench 800 x 400 x 450 + mirror.
- Sit-out: traditional/fusion presets -> charupadi along the open edges between pillars; others -> two easy chairs
  at 20 degrees with a 450 table, or a swing if depth >= 2.4 m; low shoe rack by the door; brass lamp or planter.
- Stair: under-flight zone split by headroom: < 1.2 m storage drawers, 1.2-1.9 m seat or pooja niche, > 1.9 m wash
  counter or study.
- Balcony: 2 chairs + table if >= 1.5 x 1.2 m; planters on the parapet; one chair if narrower than 1.2 m.
- Courtyard: sunk floor, pebble bed, 2-4 plants, focal object, ledge seat; glass/pergola cover object.

### 7b. New furniture and fixture types for the Blender builder

Seating and living: `sofa_l` (with chaise side), `armchair`, `wooden_sofa` (teak frame + cushions), `pouffe`,
`side_table`, `floor_lamp`, `tv_back_panel` (variants: `wood_slats`, `fluted`, `stone_slab`, `laterite`, `brick`),
`floating_console`, `bookshelf_open`, `swing` (aattukattil / rattan), `wall_art`, `mural_panel`.

Dining: `dining_table` parametrised 4/6/8 and `round`, `bench`, `crockery_unit` (glass fronts, backlit),
`wash_counter` (stone top, counter basin, backlit mirror), `pendant` (single, twin, linear), `chandelier`.

Bedroom: `bed` variants (platform, upholstered headboard panel wall-to-wall, four-poster), `side_table`,
`wardrobe` variants (`hinged`, `sliding`, `with_loft`, mirror panel), `dresser`, `study_table` with wall shelf,
`bay_seat`, `bunk`/`single` for kids, `tv_wall_small`.

Kitchen: `hob`, `chimney` (+ duct stub), `sink` (single/double + tap), `fridge`, `tall_unit` (oven niche),
`breakfast_counter` + `bar_stool`, `loft`, `open_shelf`, `dado` (tile/glass), `under_cabinet_led`, `grinder`,
`washing_machine`, `utility_rack`, `aduppu` (hearth) for the work area, `gas_cylinder_bay`.

Bath: `shower_glass`, `shower_set`, `wall_hung_wc`, `vanity` variants, `mirror_backlit`, `towel_rail`, `niche`.

Pooja/entry/outdoor: `pooja_unit`, `pooja_platform`, `nilavilakku`, `hanging_bell_lamp`, `jali_screen` (procedural
grid or lattice), `shoe_cabinet`, `foyer_bench`, `charupadi`, `carved_pillar`, `easy_chair` (cane), `planter`,
`pebble_bed`, `courtyard_cover` (glass pergola), `stair_tread_timber`, `balustrade` (glass / MS / timber).

Ceilings and lights: `false_ceiling` modes `perimeter_cove` (current), `tray_with_fan_island`, `flat_with_profile`
(recessed linear emitters), `timber_boarded`, `exposed` (none), `rafters`; `pelmet` for curtain tracks;
`profile_light`, `wall_sconce`, `track_spot`; `fan` variants with down-rod length computed from 4.4 and sweep from
room area; `ac_indoor` kept clear of wardrobes.

Wall and floor finishes: `accent_wall` values `wood_slats`, `fluted_panel`, `paint`, `texture_cement`, `laterite`,
`exposed_brick`, `wallpaper`, `stone_slab`, `mural`, `cnc_jali`, `none`; floor materials `vitrified_600`,
`vitrified_600x1200`, `vitrified_800x1600`, `wood_plank_tile`, `oxide_red`/`oxide_black`/`oxide_green`,
`terracotta`, `athangudi` (patterned), `terrazzo`, `granite_leather`, `marble`; `mat_tile` should accept
rectangular sizes and a gloss value; add `brass`, `cane`, `laterite`, `oxide`, `terrazzo`, `fluted_glass` materials.

Window dressing: `curtains` values `sheer`, `sheer_blackout`, `roman`, `roller`, `zebra`, `wooden_louvre`, `none`.

### 7c. Style presets (design.json fragments)

Colours are **linear RGB 0-1**, converted from the sRGB hex values listed in section 2 / in `_srgb` (conversion done
by script; hex kept for the designer). Keys `palette.*` match the existing template. `accent_wall_color`,
`accent_metal`, `materials`, `defaults` and the extra per-room keys are **proposed** - `kbs_studio.py` ignores them
today. Room keys under `room_types` are meant to be expanded by the script to real room ids.

```json
{
  "style": "kerala_contemporary_warm",
  "exterior": {"roof": "flat", "wall_color": [0.847, 0.823, 0.761], "accent_color": [0.156, 0.098, 0.056], "sunshades": true, "time": "morning"},
  "palette": {
    "wall_int": [0.888, 0.855, 0.791], "ceiling": [0.956, 0.956, 0.939],
    "floor_tile": [0.716, 0.672, 0.591], "floor_wood": [0.381, 0.202, 0.084], "wet_tile": [0.485, 0.509, 0.515],
    "joinery": [0.434, 0.254, 0.112], "joinery_dark": [0.068, 0.042, 0.027],
    "fabric": [0.624, 0.578, 0.503], "fabric_accent": [0.114, 0.205, 0.198],
    "stone": [0.791, 0.768, 0.723], "metal": [0.262, 0.262, 0.270],
    "accent_wall_color": [0.275, 0.195, 0.125], "accent_metal": [0.434, 0.266, 0.095]
  },
  "_srgb": {"wall_int": "#F2EEE6", "floor_tile": "#DCD6CA", "joinery": "#B08A5E", "joinery_dark": "#4A3A2E", "fabric_accent": "#5F7D7B", "stone": "#E6E3DD"},
  "materials": {"floor": "vitrified_600x1200 matt", "bedroom_floor": "wood_plank_tile", "carcass": "BWP ply wet / BWR dry", "shutter": "matt laminate", "counter": "quartz or light granite", "hardware": "SS 304 soft-close", "ceiling": "gypsum, MR board in baths"},
  "room_types": {
    "living": {"false_ceiling": "tray_with_fan_island", "accent_wall": "fluted_panel", "rug": true, "curtains": "sheer_blackout", "seating": "sofa_l"},
    "dining": {"false_ceiling": "flat_with_profile", "accent_wall": "paint", "rug": false, "curtains": "sheer", "pendant": "twin"},
    "master_bedroom": {"false_ceiling": "perimeter_cove", "accent_wall": "wallpaper", "rug": true, "curtains": "sheer_blackout", "wardrobe": "sliding"},
    "bedroom": {"false_ceiling": false, "accent_wall": "paint", "rug": false, "curtains": "sheer_blackout", "wardrobe": "hinged"},
    "kitchen": {"false_ceiling": false, "curtains": "roller", "shutter": "laminate", "breakfast_counter": true}
  }
}
```

```json
{
  "style": "tropical_modern",
  "exterior": {"roof": "flat", "roof_overhang": 0.6, "wall_color": [0.807, 0.768, 0.687], "accent_color": [0.323, 0.068, 0.025], "sunshades": true, "palms": 4, "time": "morning"},
  "palette": {
    "wall_int": [0.863, 0.831, 0.761], "ceiling": [0.922, 0.905, 0.863],
    "floor_tile": [0.485, 0.462, 0.413], "floor_wood": [0.254, 0.102, 0.037], "wet_tile": [0.270, 0.323, 0.296],
    "joinery": [0.254, 0.102, 0.037], "joinery_dark": [0.027, 0.023, 0.020],
    "fabric": [0.687, 0.631, 0.527], "fabric_accent": [0.078, 0.147, 0.068],
    "stone": [0.042, 0.044, 0.045], "metal": [0.024, 0.024, 0.026],
    "accent_wall_color": [0.392, 0.080, 0.028], "accent_metal": [0.024, 0.024, 0.026]
  },
  "_srgb": {"wall_int": "#EFEBE2", "floor_tile": "#B9B5AC", "joinery": "#8A5A36", "fabric_accent": "#4F6B4A", "stone": "#3A3B3C", "accent_wall_color": "#A8502F"},
  "materials": {"floor": "kota / kadapa or grey matt vitrified 800x1600", "bedroom_floor": "terrazzo or oxide", "accent": "laterite or exposed brick", "shutter": "WPC + laminate", "counter": "quartz", "ceiling": "exposed concrete, no gypsum in main rooms", "metal": "black powder-coated"},
  "room_types": {
    "living": {"false_ceiling": false, "accent_wall": "laterite", "rug": true, "curtains": "sheer", "seating": "sofa_l"},
    "family": {"false_ceiling": false, "accent_wall": "exposed_brick", "rug": true, "curtains": "sheer", "bay_seat": true},
    "dining": {"false_ceiling": false, "accent_wall": "none", "rug": false, "curtains": "none", "pendant": "linear"},
    "master_bedroom": {"false_ceiling": false, "accent_wall": "wood_slats", "rug": true, "curtains": "sheer_blackout", "bay_seat": true},
    "bedroom": {"false_ceiling": false, "accent_wall": "paint", "rug": false, "curtains": "sheer_blackout"},
    "kitchen": {"false_ceiling": false, "curtains": "none", "breakfast_counter": true},
    "courtyard": {"floor": "pebble_bed", "cover": "glass_pergola", "plants": 4}
  }
}
```

```json
{
  "style": "traditional_tharavadu",
  "exterior": {"roof": "sloped_tile", "roof_overhang": 0.75, "wall_color": [0.880, 0.823, 0.687], "accent_color": [0.107, 0.042, 0.014], "sunshades": false, "palms": 4, "time": "evening"},
  "palette": {
    "wall_int": [0.896, 0.839, 0.694], "ceiling": [0.922, 0.879, 0.776],
    "floor_tile": [0.332, 0.044, 0.023], "floor_wood": [0.147, 0.054, 0.019], "wet_tile": [0.462, 0.136, 0.050],
    "joinery": [0.195, 0.068, 0.019], "joinery_dark": [0.044, 0.018, 0.007],
    "fabric": [0.847, 0.791, 0.651], "fabric_accent": [0.262, 0.028, 0.017],
    "stone": [0.013, 0.013, 0.014], "metal": [0.462, 0.250, 0.045],
    "accent_wall_color": [0.392, 0.080, 0.028], "accent_metal": [0.462, 0.250, 0.045]
  },
  "_srgb": {"wall_int": "#F3ECD9", "floor_tile": "#9C3B2A", "joinery": "#7A4A26", "fabric_accent": "#8C2F23", "stone": "#1E1E20", "metal": "#B5893C"},
  "materials": {"floor": "oxide_red or terracotta, athangudi insets", "joinery": "teak / jackwood or teak veneer on BWP ply", "counter": "black granite", "ceiling": "timber_boarded in living, plain elsewhere", "metal": "brass"},
  "room_types": {
    "sitout": {"charupadi": true, "carved_pillar": true, "floor": "oxide_red"},
    "living": {"false_ceiling": "timber_boarded", "accent_wall": "mural", "rug": false, "curtains": "sheer", "seating": "wooden_sofa", "swing": true},
    "dining": {"false_ceiling": false, "accent_wall": "none", "rug": false, "curtains": "sheer", "pendant": "brass_lamp"},
    "master_bedroom": {"false_ceiling": false, "accent_wall": "none", "rug": false, "curtains": "sheer", "bed": "four_poster"},
    "bedroom": {"false_ceiling": false, "accent_wall": "none", "rug": false, "curtains": "sheer"},
    "kitchen": {"false_ceiling": false, "curtains": "none", "shutter": "teak_veneer", "open_shelf": true},
    "pooja": {"nilavilakku": true, "accent_wall": "laterite", "jali_door": true},
    "courtyard": {"floor": "terracotta", "cover": "open_or_shutter", "plants": 2}
  }
}
```

```json
{
  "style": "indo_fusion",
  "exterior": {"roof": "sloped_tile", "roof_overhang": 0.6, "wall_color": [0.855, 0.807, 0.716], "accent_color": [0.195, 0.068, 0.023], "sunshades": true, "time": "morning"},
  "palette": {
    "wall_int": [0.880, 0.839, 0.761], "ceiling": [0.939, 0.922, 0.880],
    "floor_tile": [0.687, 0.624, 0.527], "floor_wood": [0.305, 0.136, 0.047], "wet_tile": [0.159, 0.275, 0.254],
    "joinery": [0.305, 0.136, 0.047], "joinery_dark": [0.045, 0.023, 0.013],
    "fabric": [0.694, 0.610, 0.479], "fabric_accent": [0.028, 0.109, 0.122],
    "stone": [0.023, 0.023, 0.025], "metal": [0.434, 0.266, 0.095],
    "accent_wall_color": [0.456, 0.125, 0.045], "accent_metal": [0.434, 0.266, 0.095]
  },
  "_srgb": {"wall_int": "#F1ECE2", "floor_tile": "#D8CFC0", "joinery": "#96673D", "fabric_accent": "#2F5D62", "accent_wall_color": "#B4633C", "metal": "#B08D57"},
  "materials": {"floor": "vitrified_600x1200 matt beige; athangudi in pooja, sit-out, courtyard", "shutter": "teak-tone laminate / veneer on TV and pooja", "counter": "black granite", "ceiling": "gypsum in family and bedrooms, timber trim in living", "metal": "antique brass"},
  "room_types": {
    "sitout": {"charupadi": true},
    "living": {"false_ceiling": "timber_boarded", "accent_wall": "texture_cement", "rug": true, "curtains": "sheer_blackout", "seating": "wooden_sofa"},
    "family": {"false_ceiling": "tray_with_fan_island", "accent_wall": "wood_slats", "rug": true, "curtains": "sheer_blackout", "seating": "sofa_l"},
    "dining": {"false_ceiling": "flat_with_profile", "accent_wall": "cnc_jali", "rug": false, "curtains": "sheer", "pendant": "cane"},
    "master_bedroom": {"false_ceiling": "perimeter_cove", "accent_wall": "wood_slats", "rug": true, "curtains": "sheer_blackout"},
    "kitchen": {"false_ceiling": false, "curtains": "roller", "breakfast_counter": true},
    "pooja": {"nilavilakku": true, "accent_wall": "cnc_jali"}
  }
}
```

```json
{
  "style": "colonial_verandah",
  "exterior": {"roof": "sloped_tile", "roof_overhang": 0.9, "wall_color": [0.905, 0.880, 0.807], "accent_color": [0.050, 0.078, 0.060], "sunshades": false, "time": "morning"},
  "palette": {
    "wall_int": [0.913, 0.888, 0.823], "ceiling": [0.965, 0.956, 0.922],
    "floor_tile": [0.584, 0.539, 0.456], "floor_wood": [0.102, 0.042, 0.016], "wet_tile": [0.723, 0.768, 0.761],
    "joinery": [0.102, 0.042, 0.016], "joinery_dark": [0.023, 0.012, 0.007],
    "fabric": [0.815, 0.768, 0.665], "fabric_accent": [0.050, 0.114, 0.068],
    "stone": [0.815, 0.791, 0.745], "metal": [0.397, 0.231, 0.068],
    "accent_wall_color": [0.212, 0.323, 0.262], "accent_metal": [0.397, 0.231, 0.068]
  },
  "_srgb": {"wall_int": "#F5F2EA", "floor_tile": "#C9C2B4", "joinery": "#5A3A22", "fabric_accent": "#3F5F4A", "accent_wall_color": "#7F9A8C", "metal": "#A9844A"},
  "materials": {"floor": "patterned cement / chequer tile in verandah, matt stone-look inside", "joinery": "dark-stained teak, panelled shutters", "counter": "white quartz or marble-look", "ceiling": "plain with cornice, timber boards in verandah", "metal": "antique brass, cast iron railing"},
  "room_types": {
    "sitout": {"easy_chairs": 2, "floor": "athangudi"},
    "living": {"false_ceiling": false, "accent_wall": "paint", "rug": true, "curtains": "sheer_blackout", "seating": "wooden_sofa", "chandelier": true},
    "dining": {"false_ceiling": false, "accent_wall": "none", "rug": false, "curtains": "sheer", "pendant": "chandelier"},
    "master_bedroom": {"false_ceiling": false, "accent_wall": "paint", "rug": true, "curtains": "sheer_blackout", "bed": "four_poster"},
    "kitchen": {"false_ceiling": false, "curtains": "roman", "shutter": "teak_panelled"},
    "foyer": {"jali_screen": "fluted_glass"}
  }
}
```

```json
{
  "style": "luxe_marble",
  "exterior": {"roof": "flat", "wall_color": [0.871, 0.847, 0.791], "accent_color": [0.068, 0.050, 0.037], "sunshades": true, "time": "evening"},
  "palette": {
    "wall_int": [0.863, 0.823, 0.761], "ceiling": [0.965, 0.956, 0.939],
    "floor_tile": [0.847, 0.799, 0.716], "floor_wood": [0.195, 0.102, 0.048], "wet_tile": [0.694, 0.644, 0.565],
    "joinery": [0.156, 0.080, 0.040], "joinery_dark": [0.019, 0.015, 0.013],
    "fabric": [0.624, 0.565, 0.479], "fabric_accent": [0.068, 0.091, 0.117],
    "stone": [0.888, 0.863, 0.823], "metal": [0.539, 0.371, 0.147],
    "accent_wall_color": [0.107, 0.068, 0.042], "accent_metal": [0.539, 0.371, 0.147]
  },
  "_srgb": {"wall_int": "#EFEAE2", "floor_tile": "#EDE7DC", "joinery": "#6E5038", "fabric_accent": "#4A5560", "stone": "#F2EFEA", "metal": "#C2A46B"},
  "materials": {"floor": "Italian marble or marble-look 800x1600 / 1200x1200 polished", "bedroom_floor": "engineered-look SPC or wood_plank_tile", "shutter": "veneer + PU, acrylic in kitchen away from hob", "counter": "quartz / sintered stone", "ceiling": "multi-level gypsum with coves and veneer trims", "metal": "champagne gold PVD"},
  "room_types": {
    "living": {"false_ceiling": "tray_with_fan_island", "accent_wall": "stone_slab", "rug": true, "curtains": "sheer_blackout", "seating": "sofa_3_2_1", "chandelier": true},
    "family": {"false_ceiling": "flat_with_profile", "accent_wall": "fluted_panel", "rug": true, "curtains": "sheer_blackout", "seating": "sofa_l"},
    "dining": {"false_ceiling": "flat_with_profile", "accent_wall": "wallpaper", "rug": true, "curtains": "sheer", "pendant": "linear", "seats": 8},
    "master_bedroom": {"false_ceiling": "perimeter_cove", "accent_wall": "fluted_panel", "rug": true, "curtains": "sheer_blackout", "wardrobe": "sliding", "bed": "upholstered_wall"},
    "bedroom": {"false_ceiling": "perimeter_cove", "accent_wall": "wallpaper", "rug": true, "curtains": "sheer_blackout"},
    "kitchen": {"false_ceiling": "flat_with_profile", "curtains": "roller", "shutter": "acrylic", "breakfast_counter": true}
  }
}
```

Notes on the presets: (1) in `traditional_tharavadu` the `ceiling` colour stays light because the current builder
paints every slab soffit with it; the timber ceiling should be a per-room mode, not a palette swap. (2) `stone`
drives the kitchen counter two-tone material; dark values give black granite, light values quartz. (3) `metal` is
used for mirrors and fan rods today, so a brass `metal` also tints mirrors - a separate `accent_metal` avoids that.

### 7d. Automatic interior checks

Output `07_interiors/interior_checks.json` with `{id, room, severity (fail/warn/info), measured, required, fix}`.
Tight values fail; comfortable values warn.

| id | Check | Fail below / when | Warn below |
|---|---|---|---|
| `inside_room` | every item footprint inside the room polygon less 20 | any overflow | - |
| `overlap` | no two floor items overlap (rugs excepted) | any | - |
| `door_swing` | door keep-out (leaf + 100 quarter-circle/square) free of items | any intrusion | within 150 |
| `door_route` | strip from each door into the room | < 750 | < 900 |
| `opening_block` | no item above sill height across a window; nothing across a sliding door or opening | any | - |
| `bed_sides` | clear on both long sides (double and larger) | < 450 on either | < 600 |
| `bed_foot` | bed foot to wall/furniture | < 600 | < 750 (900 facing a hinged wardrobe) |
| `wardrobe_front` | clear in front | < 750 hinged / < 600 sliding | < 900 |
| `wardrobe_length` | total length vs occupants (1.2 m adult, 0.9 m child) | < 60 % | < 100 % |
| `tv_distance` | eye to screen vs diagonal | < 1.2x or > 3.0x | > 2.5x |
| `tv_axis` | main sofa centre within 15 degrees of the TV normal | > 30 degrees | > 15 |
| `tv_glare` | window directly opposite the TV | - | yes |
| `sofa_table_gap` | sofa front to coffee table | < 300 | outside 400-450 |
| `dining_clear` | table edge to wall/furniture per side | < 750 chair side | < 900; < 1050 on a route |
| `dining_capacity` | seats vs occupants | seats < occupants - 2 | seats < occupants |
| `wash_near_dining` | wash basin within 4 m path of the table | - | none found |
| `kitchen_aisle` | counter front to opposite counter/wall | < 900 | < 1000 (1200 parallel) |
| `work_triangle` | each leg and total | leg < 0.9 or > 3.3; total > 8.5 | leg outside 1.2-2.7; total outside 4-8 |
| `hob_window` | hob under a window or within 300 of a door edge | yes | - |
| `sink_hob` | centre distance | < 600 | outside 1200-1500 |
| `hob_wall_unit` | wall unit over hob; chimney at hob + 650-760 | wall unit present | chimney outside band |
| `fridge_door` | 700 swing clear | blocked | - |
| `wc_clear` | 760 bay width, 600 in front | less | - |
| `shower_size` | wet zone | < 800 x 800 | < 900 x 900 |
| `bath_door` | door swings into dry zone, clears basin | hits fixture | opens to wet zone |
| `fan_height` | blade above floor | < 2.1 m | < 2.4 m |
| `fan_ceiling_gap` | blade to surface above | < 200 | < 250 |
| `fan_wall` | blade tip to wall/tall furniture | < 450 | < 600 |
| `fan_light` | downlight inside sweep + 150; pendant inside sweep/2 + 300 | pendant clash | downlight clash |
| `fan_over_bed` | fan centre over the bed | - | > 600 from bed centre |
| `fan_size` | sweep vs room area table (4.4) | - | mismatch |
| `downlight_spacing` | spacing vs ceiling height / 2; edge row 600-900 from wall | - | > 1.5x or < 0.6x rule |
| `lux_estimate` | lumens x 0.5 / area vs target table (4.1) | < 50 % of target | < 100 % |
| `ac_clear` | AC not above a wardrobe/door, throw not blocked within 1.5 m | blocked | faces bed head |
| `switch_socket` | sockets behind wardrobes/beds; TV point on the TV wall; kitchen points at hob/fridge/grinder | TV point on wrong wall | others |
| `wet_materials` | carcass spec per zone (BWP/WPC in kitchen base, vanity, work area) | MDF/particle anywhere wet | HDHMR base |
| `coastal_hardware` | site flag `crz` or coast distance < 5 km -> SS 316 | - | 304 specified |
| `pooja_place` | pooja unit on a toilet wall or in a bedroom | - | yes |
| `entry_privacy` | straight sight line from main door to wash basin, WC door or bed | - | yes |

### 7e. Interior BOQ additions

Existing interior codes: I01 kitchen (rm), I02 wardrobes (sqm), I03 TV unit, I04 false ceiling, I05 lights, I06
fans, I07 bed, I08 sofa, I09 dining, I10 desk, I11 vanity, I12 soft furnishings %. Proposed additions (quantities
all derivable from the layout rules above):

| Code | Item | Unit | Quantity rule |
|---|---|---|---|
| I01a | Kitchen base units (BWP carcass, laminate shutter) | rm | base run length |
| I01b | Kitchen wall units | rm | wall run length |
| I01c | Tall unit / pantry | no | count |
| I01d | Counter top (granite / quartz) incl. cut-outs and nosing | sqm | run x 0.62 + breakfast counter |
| I01e | Kitchen dado / backsplash (tile or glass) | sqm | run x 0.6 |
| I01f | Kitchen accessories (baskets, corner unit, bottle pull-out, cutlery) | set | per kitchen by tier |
| I01g | Hob, chimney with ducting, sink with mixer | set | per kitchen |
| I01h | Loft above wall units | sqm | run x loft height |
| I13 | Work-area counter with sink and open shelving (WPC / SS / ferro-cement) | rm | work-area run |
| I14 | Breakfast counter with stools | rm + no | length; stools |
| I02a | Wardrobe loft | sqm | length x loft height |
| I02b | Sliding-shutter extra / mirror shutter | sqm | flagged wardrobes |
| I02c | Wardrobe internals (drawers, hanging, LED) | set | per wardrobe |
| I15 | Dresser unit with mirror | no | count |
| I16 | Headboard wall panel (upholstered / fluted) | sqm | width x 1.2 (or to ceiling) |
| I17 | Crockery unit | sqm | front elevation |
| I18 | Dining wash counter: stone top, basin, mixer, mirror, cabinet | no | count |
| I19 | Pooja unit / pooja room fit-out (veneer, jali door, brass fittings) | no / sqm | count or front area |
| I20 | Foyer shoe cabinet and bench | rm | length |
| I21 | Accent wall treatment (slats, fluted, laterite cladding, stone, wallpaper, texture) | sqm | wall area by type |
| I22 | Partition / jali screen (CNC, timber slat, fluted glass) | sqm | area |
| I04a | False ceiling plain (gypsum / MR board in wet rooms) | sqm | area by type - replace the fixed 40-60 % factors with the actual band or full area from the chosen mode |
| I04b | Cove / tray edge | rm | cove perimeter |
| I04c | Timber or veneer ceiling | sqm | area |
| I05a | LED strip / profile light with driver | rm | cove + profile length |
| I05b | Downlights | no | from the lighting layout |
| I05c | Pendants, chandelier, wall lights | no | by room |
| I05d | Under-cabinet and wardrobe LED | rm | wall unit run; wardrobe count |
| I23 | Curtains (sheer + blackout) with track or pelmet | sqm of fabric / rm of track | window width x 2 fullness x drop |
| I24 | Blinds (roller / zebra / roman) | sqm | window area |
| I25 | Bay-window seat with storage and cushion | rm | length |
| I26 | Study unit with overhead shelf | rm | length |
| I27 | Bookshelf / display unit | sqm | front area |
| I28 | Under-stair storage / unit | sqm | front area |
| I29 | Shower glass partition (8-10 mm toughened) with hardware | sqm | width x 1.9 |
| I30 | Bathroom accessories set, backlit mirror | set | per toilet |
| I31 | Charupadi / sit-out built-in seat (timber) | rm | sit-out open edge |
| I32 | Swing (aattukattil) | no | count |
| I33 | Courtyard finish: pebbles, planters, glass/pergola cover | sqm / ls | courtyard area |
| I34 | Balcony / sit-out loose furniture | set | count |
| I35 | Rugs | no | by room |
| I36 | Wall panelling behind TV (back panel) | sqm | 1.2 x unit length x height |
| I37 | Appliances allowance (fridge, washing machine, oven, purifier) - optional line | ls | on/off |
| I38 | Termite treatment of joinery / pest control before handover | ls | 1 |
| I39 | Interior contingency | % | 10 % [S6] |

Rates: split the single `placeholder` rate into `budget / mid / premium` columns using section 5, each with a source
note and date, and keep them flagged as benchmarks until a Kerala quotation replaces them.

### 7f. Smaller fixes worth making first

1. Coffee table is placed at the room centre; move it to 400-450 in front of the sofa.
2. TV unit is placed on the opposite wall even if that wall has a door or window; test for it.
3. Dining set is always 1.8 x 0.9 for six; size it to the room and occupants.
4. Bed footprint should include the frame; add side tables and the foot clearance test.
5. Kitchen needs hob, sink and fridge objects to make the work triangle checkable.
6. False ceiling quantity should come from the modelled ceiling, not a fixed share of floor area.
7. Fan geometry: rod length is fixed at 300; compute from slab height and ceiling mode (section 4.4), and choose the
   sweep from room area.
8. `accent_wall` defaults to `wood_slats` in every bedroom and living room - make it preset-driven.

---

## 8. What could not be accessed or verified

- **Instagram**: the fetch tool refused instagram.com (not on the session allowlist), and a `site:instagram.com`
  search returned no Instagram pages. No Instagram post, reel or caption was read. No login bypass was attempted.
- **Kolo** (koloapp.in, the Kerala home-building social app that dominates local search results for rates): every
  post URL returned only a WhatsApp-number login screen. Kerala contractor rate posts (wardrobe/kitchen/false ceiling
  per sq ft) therefore remain unread; this is the biggest gap in section 5.
- Pages that failed to load: Wakefit dining-table and sofa guides, Dezeen's Kerala house features.
- **Codes**: NBC 2016 / SP 7:2026 text, IS 4963 / anthropometric tables and KMBR room-size clauses were not read.
  IS 3646 Part 1 was fetched but the residential lux rows could not be confirmed; lux targets come second-hand [S29].
- No source gave: charupadi dimensions, bay-seat dimensions, shoe-cabinet/foyer dimensions for India, kitchen landing
  widths, Kerala-specific wardrobe rate per sq ft, LED strip watts per metre, curtain rod heights. These are marked
  `[practice]` above and should be confirmed with a Kerala interior contractor.
- Cost figures are list/guide prices, not quotations; the Kochi aggregator range is too wide to estimate from
  directly, and two of its five inputs are not Kochi firms [S7].
- I looked at text only: no images were opened, so style descriptions rely on the articles' own words.

---

## 9. Sources

| # | Title | URL |
|---|---|---|
| S1 | Onmanorama - Note these crucial points before designing your modular kitchen (4 Jan 2025) | https://www.onmanorama.com/lifestyle/decor/2025/01/04/note-these-crucial-points-before-designing-your-modular-kitchen.html |
| S2 | Studio Matrx - Furniture ergonomics guide (India) | https://www.studiomatrx.org/guides/furniture-ergonomics-guide-india |
| S3 | Greenply - HDHMR vs BWP vs WPC (16 Jan 2026) | https://www.greenply.com/blogs/hdhmr-vs-bwp-vs-wpc-choosing-the-right-material-for-every-interior-application |
| S4 | Onmanorama - False ceiling an obsession with Keralites now (14 Feb 2020) | https://www.onmanorama.com/lifestyle/decor/2020/02/14/false-ceiling-obsession-keralites-facts.amp.html |
| S5 | Design Cafe - Kerala style interior design guide | https://www.designcafe.com/blog/home-interiors/kerala-style-interior-design-guide/ |
| S6 | Studio Matrx - Interior cost per sq ft India (21 May 2026) | https://www.studiomatrx.org/guides/interior-cost-per-sqft-india |
| S7 | Aecord - Interior design cost in Kochi (checked Nov 2026) | https://aecord.com/cost/interior-design/in/kochi |
| S8 | Studio Matrx - Wardrobe and closet planning India | https://www.studiomatrx.org/guides/wardrobe-closet-planning-india |
| S9 | Design Cafe - Standard kitchen dimensions in India | https://www.designcafe.com/blog/modular-kitchen-interiors/standard-kitchen-dimensions/ |
| S10 | Studio Matrx - Recessed and downlight guide India | https://www.studiomatrx.org/guides/recessed-and-downlight-guide-india |
| S11 | Atomberg - False ceiling fan | https://atomberg.com/blog/post/false-ceiling-fan |
| S12 | Asian Paints Beautiful Homes - Guide to install wash basin in dining room | https://www.beautifulhomes.asianpaints.com/blogs/guide-to-install-wash-basin-in-dining-room |
| S13 | HomeLane - Interior design trends Kochi | https://www.homelane.com/design-ideas/home-interior-design/interior-design-trends-kochi/ |
| S14 | Onmanorama - Latest trends in interiors of contemporary Kerala homes (4 Nov 2023) | https://onmanorama.com/lifestyle/decor/2023/11/04/latest-trends-in-interiors-of-contemporary-kerala-homes.html |
| S15 | D'LIFE Home Interiors - kitchen cabinet materials page (2018, modified Apr 2026) | https://dlifeinteriors.com/?p=1819 |
| S16 | Studio Matrx - Bed and mattress sizes India | https://www.studiomatrx.org/guides/bed-and-mattress-sizes-india |
| S17 | Studio Matrx - Wet/dry zone bathroom layout India | https://www.studiomatrx.org/guides/wet-dry-zone-bathroom-layout-india |
| S18 | Houzz India - What is the ideal size for a puja room? | https://www.houzz.in/ideabooks/110662185/thumbs/what-is-the-ideal-size-for-a-puja-room |
| S19 | IS 3646 (Part 1): 1992 Code of practice for interior illumination (public copy) | https://law.resource.org/pub/in/bis/S05/is.3646.1.1992.pdf |
| S20 | Onmanorama - Flooring can go wrong if not done carefully (30 Dec 2024) | https://onmanorama.com/lifestyle/decor/2024/12/30/flooring-can-go-wrong-not-done-carefully-points-to-remember.html |
| S21 | Kerala House Designs - Modular kitchen designs and pricing for Kerala homes (16 Jun 2025) | https://www.keralahousedesigns.com/2025/06/modular-kitchen-designs-pricing-kerala-homes.html |
| S22 | Coohom - Kerala kitchen work area design with grills (marketing blog) | https://www.coohom.com/in/article/kerala-kitchen-work-area-design-with-grills-5-smart-ideas |
| S23 | Houzz India - 6 things to know before installing a ducted kitchen chimney | https://www.houzz.in/magazine/6-things-to-know-before-installing-a-ducted-kitchen-chimney-stsetivw-vs~117748118 |
| S24 | Studio Matrx - Dining space design India | https://www.studiomatrx.org/guides/dining-space-design-india |
| S25 | Coohom - Modular kitchen cost in Kerala (20 Jan 2026, marketing blog) | https://www.coohom.com/article/modular-kitchen-cost-in-kerala-real-budget-wins |
| S26 | Studio Matrx - Best materials for moisture-prone homes India | https://www.studiomatrx.org/guides/best-materials-moisture-prone-homes-india |
| S27 | Studio Matrx - Acrylic vs laminate kitchen India | https://www.studiomatrx.org/guides/acrylic-vs-laminate-kitchen-india |
| S28 | The Architects Diary - Guide to standard living room dimensions | https://thearchitectsdiary.com/the-ultimate-guide-to-standard-living-room-dimensions |
| S29 | Studio Matrx - Architectural lighting design India | https://www.studiomatrx.org/guides/architectural-lighting-design-india |
| S30 | Crompton - Ceiling fan height from floor | https://www.crompton.co.in/blogs/fans-guide/ceiling-fan-height-from-floor |
| S31 | Asian Paints Beautiful Homes - A tropical modern house in Kerala dressed in local materials and greenery | https://www.beautifulhomes.asianpaints.com/magazine/home-tours/other-cities/a-tropical-modern-house-in-kerala-dressed-in-local-materials-and-greenery.html |
| S32 | Kerala House Designs - Avoiding Kerala home design mistakes (Sep 2023) | https://www.keralahousedesigns.com/2023/09/avoiding-kerala-home-design-mistakes-tips.html |
| S33 | Onmanorama - 3,000 sq ft tropical modern home, Mavelikkara (26 Oct 2026) | https://www.onmanorama.com/news/kerala/2026/10/26/tropical-moden-house-mankamkuzhy-swapnaveedu.amp.html |
| S34 | Onmanorama - 3,500 sq ft tropical modern home, Kollam (26 Jul 2026) | https://www.onmanorama.com/news/kerala/2026/07/26/tropical-modern-house-chinnakada-kollam.amp.html |
| S35 | Onmanorama - 4,300 sq ft traditional-meets-tropical-modern home, Chettikulangara (15 Jul 2026) | https://www.onmanorama.com/news/kerala/2026/07/15/traditional-modern-home-chettikulangara.amp.html |
| S36 | Onmanorama - White mansion, Chavakkad, Thrissur (9 Jul 2026) | https://www.onmanorama.com/news/kerala/2026/07/09/classical-modern-luxury-white-house-chavakkad.amp.html |
| S37 | Onmanorama - Timeless and chic colonial mansion, Angamaly (2 Jan 2024) | https://www.onmanorama.com/lifestyle/decor/2024/01/02/timeless-and-chic-colonial-mansion-visual-treat.html |
| S38 | Onmanorama - Compact traditional-modern house, Pandalam (5 Oct 2026) | https://www.onmanorama.com/news/kerala/2026/10/05/compact-traditional-moden-house-pandalam.html |
| S39 | Askin Architects blog - Charupadi: functional aesthetic seating (2009) | https://askinarchitects.blogspot.com/2009/10/charupadi-functional-aesthetic-seating.html |
| S40 | Asian Paints Beautiful Homes - Guide to sofa dimensions | https://www.beautifulhomes.asianpaints.com/blogs/guide-to-sofa-dimensions |
| S41 | Interior Company - Standard sofa sizes | https://shop.interiorcompany.com/blogs/guides/standard-sofa-sizes |
| S42 | Croma Unboxed - Recommended TV viewing distance | https://www.croma.com/unboxed/recommended-viewing-distance-tv |
| S43 | Design Cafe - Ideal wardrobe dimensions | https://www.designcafe.com/blog/bedroom-interiors/wardrobe-dimensions/ |
| S44 | Studio Matrx - Home office furniture and ergonomics India | https://www.studiomatrx.org/guides/home-office-furniture-and-ergonomics-india |
| S45 | Design Cafe - Bay window designs with storage | https://www.designcafe.com/blog/home-interiors/bay-window-designs-with-storage/ |
| S46 | Builders in Kochi blog - Humidity-proofing interiors of premium flats in Kochi (Jul 2025) | https://buildersinkochii.blogspot.com/2025/07/humidity-proofing-interiors-of-premium.html |
| S47 | IndiaMART - False ceiling listings, Kochi (updated 20 Nov 2026) | https://m.indiamart.com/city/kochi/false-ceiling.html |
| S48 | Kerala House Designs - Kerala interior design rates guide (12 Dec 2023) | https://www.keralahousedesigns.com/2023/12/kerala-interior-design-rates-guide.html |
| S49 | Unique Vista - Home interior packages Kochi (2026) | https://uniquevista.pages.dev/home-interior-packages-kochi.html |
| S50 | Studio Matrx - Modular kitchen guide | https://www.studiomatrx.org/guides/modular-kitchen-guide |
| S51 | Coohom - 5 pooja room designs Kerala style (marketing blog) | https://www.coohom.com/in/article/5-pooja-room-designs-kerala-style |
| S52 | Studio Matrx - Flooring trends India 2026 | https://www.studiomatrx.org/guides/flooring-trends-india-2026 |
| S53 | Design Cafe - Under-stairs storage ideas | https://www.designcafe.com/blog/home-interiors/under-stairs-storage-ideas-for-small-spaces |
| S54 | Studio Matrx - Cove and indirect lighting India | https://www.studiomatrx.org/guides/cove-and-indirect-lighting-india |
| S55 | Studio Matrx - Curtains vs blinds India | https://www.studiomatrx.org/guides/curtains-vs-blinds-india |
| S56 | Asian Paints Beautiful Homes - Dining room crockery unit design | https://www.beautifulhomes.asianpaints.com/blogs/dining-room-crockery-unit-design |
| S57 | Onmanorama - Simulating foreign model houses doesn't often work in Kerala (7 Oct 2024) | https://www.onmanorama.com/lifestyle/decor/2024/10/07/simulating-foreign-model-houses-doesnt-often-work-kerala-factors.amp.html |
| S58 | Lakdi - Home interior cost breakdown India (24 Mar 2026) | https://www.lakdi.com/blogs/news/home-interior-cost-breakdown-india |

Tried without success: instagram.com (blocked by the session allowlist), koloapp.in posts (login wall),
wakefit.co guides and dezeen.com (fetch errors).
