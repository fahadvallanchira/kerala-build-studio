# Kerala house floor plans - domain knowledge for the architect-planner

Compiled 2026-11-20 from web research (about 40 searches, about 75 pages read) plus synthesis. Purpose: give the
`architect-planner` role and the `plan-authoring` skill working knowledge of how Kerala houses are actually planned.

**How to read this file**

- Everything is paraphrased; sources are listed in section 10 and referenced as [S#].
- Confidence tags: **[src]** = stated in a cited source; **[practice]** = common Kerala practice synthesised from many
  published plans and room lists, not traceable to one page; **[U]** = uncertain / could not verify - confirm before
  relying on it.
- Most Kerala plan sites publish room lists and floor areas as text but keep linear dimensions inside the drawing
  image, which could not be read. So the *programmes* in section 1 are well sourced; many *linear dimensions* in
  section 2 are [practice] cross-checked against the room areas that sources do publish.
- Vastu items are client preferences. KMBR/KPBR numbers must be taken from `rules/kmbr_2019.yaml`, not from here.
- 1 cent = 40.47 sq m = 435.6 sq ft. 1 sq m = 10.764 sq ft. Grid used in this repo: 0.2 m.

---

## 1. Room programmes by area band

What published Kerala houses contain at each size. "Att." = attached bath. GF/FF = ground/first floor.

| Band (sq ft) | Storeys / plot seen | Bedrooms | Baths | Rooms that appear | Evidence |
|---|---|---|---|---|---|
| 400-600 | 1 storey, 1-4 cents | 2 (small) | 1 common | Hall (living+dining), kitchen, 1 bath/WC; sit-out is a small front projection. No work area, no stair. | Government-assisted houses are typically 2 bed + hall + kitchen + toilet; a study of the scheme in Kerala reports an area ceiling near 600 sq ft with unit assistance of Rs 4 lakh [S20]. A 444 sq ft prefab model has the same programme [S19]. |
| 650-850 | 1 storey, 3-5 cents | 2 | 1-2 | Sit-out, living, dining (often one hall), kitchen, small utility/work area. | 687 sq ft: 2 bed (110 and 140 sq ft), 2 baths of about 28 sq ft, kitchen 105, utility 45 [S3]. 750 sq ft: 2 bed about 115 each, kitchen 100, 2 baths of 34 [S5]. |
| 1000-1200 | 1 storey (often + stair room) | 2-3 | 2 (1 att. + 1 common) | Sit-out, living, dining, kitchen, work area; car porch starts to appear; stair + stair-room for future floor. | 1148 sq ft: 2 bed, 2 bath, sit-out, living, dining, work area, with only 105 sq ft upstairs (stair head) [S10]. |
| 1300-1500 | G+1 on 3-5 cents | 3 (1 GF + 2 FF) | 2-3 | GF: porch, sit-out, living, central dining, kitchen, work area, 1 bed, common toilet, stair. FF: 2 beds, upper living, balcony, open terrace. | 1500 sq ft split 883/617 with exactly this list [S8]. 1319 sq ft on 3.75 cents: GF master + open living-dining-kitchen, FF 2 beds + landing lounge [S13]. 1388 sq ft: 3 beds of 143 sq ft, kitchen 130, 2 baths [S6]. |
| 1650-1800 | 1 storey on 6-15 cents, or G+1 on 3-5 cents | 3 | 3 (all att.) + sometimes common | Adds dressing alcoves, courtyard or light court, store, utility. | 1673 sq ft single storey with open-to-sky court between living and dining, 3 att. beds [S24]. 1756 sq ft split 950/800: GF 1 bed with bath+dressing, FF 2 beds att. + upper living + balcony [S11]. 1800 sq ft single floor: 3 att. beds, utility and store [S12]. 1700 sq ft on 3.4 cents: 2 GF beds + 1 FF [S27]. |
| 1900-2200 | G+1 on 5-7 cents, or 1 storey on 20 cents | 4 (2+2, or 1+3) | 4 (all att.); common toilet sometimes dropped | Dining as centre; courtyard beside dining; wardrobes + dressing in every bedroom; upper living; balcony. | 2025 sq ft split 1030/995: 2+2 att. beds, no common toilet [S9]. 2110 sq ft on 5 cents: 2+2 att. beds, double-height court next to dining [S14]. 1944 sq ft on a 6 m wide plot: 1 GF + 3 FF beds [S26]. 2100 sq ft single storey: 4 beds, kitchen about 10x9 ft [S17]. |
| 2500-3000 | G+1 on 6-12 cents | 4 (sometimes 5) | 4-5 | Foyer, **formal living + family living**, pooja room, courtyard, kitchen + working kitchen, study, upper living, 2 balconies, covered + open terrace. | 2500 sq ft split 1500/1000 [S7]; 2497 sq ft split 1507/990 with pooja and guest room off the living [S16]; colonial-style 2500 with second ("ladies") sit-out, guest living and pebble court [S15]; 2735 sq ft 3BHK with 4 baths, family area 160, kitchen 207 [S2]; 2859 sq ft 4BHK with 5 baths [S4]. |
| 3000+ | G+1 on 10+ cents; single-storey courtyard house on 20-40 cents | 4-5 | 5+ | Two living rooms, 2 kitchens + store, home theatre / library, dressing rooms, large courtyard, basement parking on sloping sites. | 3000 sq ft on 6 cents with two courts [S25]; 3566 sq ft with basement parking on a two-road plot [S29]; 4200 sq ft single-storey courtyard house with 2 kitchens [S23]; 4300 sq ft on 40 cents around a nadumuttam [S30]. |

**Patterns to carry into the planner**

1. Bedroom count rises 2 -> 3 at about 1000-1200 sq ft and 3 -> 4 at about 1900 sq ft. [src, table above]
2. Up to about 1200 sq ft expect one attached + one common bath. From about 1650 sq ft every bedroom is attached and
   gets a wardrobe/dressing strip. [src S11, S12, S14]
3. In G+1 houses the commonest split is **1 bedroom down, 2 up** (3BHK) or **2 down, 2 up** (4BHK). The ground-floor
   bedroom is for parents/elders. [src S8, S9, S14, S27]
4. First floor is usually 60-75 % of the ground floor area (617/883, 800/950, 1000/1500, 990/1507, 1050/1450); the
   difference becomes open terrace and the porch roof. [src S7, S8, S11, S15, S16]
5. Formal + family living split appears from about 2200-2500 sq ft. Below that one living room and a generous dining
   hall do both jobs. [src S7, S15, S18, S23]
6. A work area appears in essentially every plan above 1000 sq ft; a second "working kitchen" from about 2500 sq ft.
   Press features repeatedly criticise third kitchens and oversized work areas as waste. [src S33, S34]
7. Single-storey houses are a strong current trend where the plot allows (elderly parents, upkeep); articles argue
   stairs become a burden in middle age and recommend a flat slab so a floor can be added later. [src S31, S32, S17]

---

## 2. Room dimensions (Kerala practice)

Sizes are **internal clear** dimensions. In `plan.json` rooms are on wall centrelines, so add about 0.1-0.2 m per
direction and snap to the 0.2 m grid (the "grid size" column is what to draw).

| Room | Minimum | Common | Generous | Grid size to draw (common) | Basis |
|---|---|---|---|---|---|
| Sit-out | 1.5 x 1.2 m (5x4 ft) | 2.4-3.0 x 1.5 m (8-10 x 5 ft) | 3.6-4.5 x 1.8-2.4 m (12-15 x 6-8 ft) | 2.8 x 1.6 | [practice]; verandah width 1.2-1.5 m to let two people pass [S22] |
| Living (formal) | 3.0 x 3.6 m (10x12) | 3.6 x 4.2-4.8 m (12 x 14-16) | 4.2-4.8 x 5.4-6.0 m (14-16 x 18-20) | 3.6 x 4.4 | 12x14 to 12x16 ft recommended; avoid square 13x13 and long thin 10x18 [S36] |
| Family living | 3.0 x 3.0 m | 3.6 x 3.6-4.2 m | 4.8 x 4.4 m | 3.6 x 4.0 | 106-160 sq ft in published plans [S2, S4] |
| Dining | 2.7 x 3.0 m (9x10, 4 seats) | 3.0 x 3.6 m (10x12, 6 seats) | 3.6-4.2 x 4.8 m (8 seats + circulation) | 3.6 x 3.6 | [S36]; 53-177 sq ft in plans [S2, S4, S21]; leave 0.9-1.05 m around the table [S36] |
| Kitchen | 2.4 x 2.4 m (8x8); below 7x8 ft is too small | 2.4-3.0 x 3.0-3.6 m (8-10 x 10-12) | 3.6 x 4.2 m + island | 3.0 x 3.2 | galley 8x10, L-shape 9x11, island from 10x12 ft; counter 0.6 m deep; aisle 1.05-1.2 m [S36]; 72-207 sq ft in plans [S2-S6, S21]; about 10x9 ft in a 2100 sq ft house [S17] |
| Work area | 1.2 x 1.8 m | 1.5-1.8 x 2.4-3.0 m (5-6 x 8-10) | 2.4 x 3.6 m | 1.6 x 3.2 | utility 34-54 sq ft in plans [S3, S4, S21]; rest [practice] |
| Store | 1.2 x 1.2 m | 1.5 x 1.8-2.4 m | 2.4 x 3.0 m | 1.6 x 2.0 | 22-34 sq ft in plans [S2, S21] |
| Bedroom | 2.7 x 3.0 m (9x10) | 3.0-3.3 x 3.6 m (10-11 x 12) | 3.6 x 4.2 m (12x14) | 3.2 x 3.6 | children's 10x10 to 10x12 ft; under 10x10 a queen bed + door swing does not work [S36]; 10x9 ft quoted as a bare minimum [S37]; 110-143 sq ft typical in plans [S3, S5, S6, S21] |
| Master bedroom | 3.3 x 3.6 m (11x12) | 3.6 x 4.2 m (12x14) | 4.2 x 4.8 m (14x16) + dressing | 3.6 x 4.0 | [S36, S37]; 171-232 sq ft in larger plans [S2, S4] |
| Dressing / wardrobe strip | 1.2 x 1.5 m | 1.5 x 2.1 m | 2.1 x 2.4 m | 1.6 x 2.0 | wardrobe 0.6 m deep [S36]; 30-60 sq ft [S2] |
| Attached bath | 1.2 x 2.1 m (4x7) | 1.5 x 2.4 m (5x8) | 1.8 x 2.7-3.0 m (6 x 9-10) | 1.6 x 2.4 or 2.0 x 2.0 | 27.6-53 sq ft in plans [S2-S6, S21]; statutory minimum for combined bath+WC is in `rules/kmbr_2019.yaml` (2.2 sq m, side 1.1 m) |
| Common bath | 1.2 x 1.8 m | 1.5 x 2.1 m | 1.8 x 2.4 m | 1.6 x 2.0 | 33-36 sq ft [S2, S21] |
| Pooja | niche 0.9 x 0.6 m | 1.2-1.5 x 1.5 m (4-5 x 5) | 1.8-2.4 x 2.4 m | 1.2 x 1.6 | [practice]; repo sample uses 1.2 x 1.6 |
| Stair (dog-leg room) | 1.8 x 3.0 m (small plots) | 2.0-2.4 x 3.6-4.2 m or 3.2 x 2.4-2.8 m | 3.0 x 4.5 m with court below | 3.2 x 2.8 | see section 6 |
| Car porch (1 car) | 2.7 x 5.5 m (statutory bay [S38]) | 3.0-3.6 x 5.4-6.0 m (10-12 x 18-20) | 2 cars: 5.4-6.0 x 5.4-6.0 m | 3.2 x 5.6 | [S38] + [practice] |
| Foyer | 1.2 x 1.2 m | 1.5-2.0 x 2.4 m | 3.0 x 3.0 m | 2.0 x 2.4 | 11-70 sq ft [S2, S21] |
| Wash-basin niche | 0.65 x 0.5 m alcove | 0.75-0.9 m wide niche, 0.9 m clear in front | 1.2-1.6 m lobby | part of 1.4-1.6 m lobby | basin 450-500 mm, niche 600-750 mm, 900 mm clear [S39] |
| Upper living | 3.0 x 3.0 m | 3.6 x 3.6-4.2 m | 4.8 x 5.4 m | 3.6 x 4.0 | often simply the enlarged stair landing [S13] |
| Balcony | 0.9 x 1.8 m | 1.2-1.5 x 3.0-3.6 m | 1.8-2.4 x 4.5 m | 1.6 x 3.2 | balcony/terrace about 97-132 sq ft in plans [S2, S4, S21] |
| Open terrace | rest of the roof; keep at least 2.4 x 3.0 m usable | 20-40 sq m | - | polygon | FF is 60-75 % of GF (section 1) |
| Utility / laundry (upper or rear) | 1.2 x 1.5 m | 1.5 x 2.4 m | 2.4 x 3.0 m | 1.6 x 2.4 | [practice] |
| Courtyard / nadumuttam | light court 1.2 x 2.0 m | 2.5-3.5 m square | 4.5-6.0 m | 3.2 x 3.2 | 2.5-3.5 m per side for a small household [S22] |
| Internal passage | 0.9 m | 1.0-1.2 m | 1.5 m | 1.2 | 1.0 m clear is the rule-book minimum for corridors in the older KMBR text [S40]; walkways 0.9 m [S36] |

Notes
- Room depth for cross-ventilation: keep habitable rooms about 3.0-3.6 m deep from the window wall where a second
  opening is not possible. [src S22]
- Small-plot houses sometimes go down to 2.4 m (8 ft) wide bedrooms; one published 4.5 m wide plot does exactly
  that. Treat 2.8 m (grid) as the floor for a bedroom width. [src S28]

---

## 3. Adjacency and zoning patterns

**Entry sequence.** Gate -> open yard / car porch -> sit-out -> main door -> (foyer) -> living. The sit-out is
never omitted except to save cost [S24]. The car porch sits beside the sit-out on the road side and its roof usually
becomes a terrace or balcony. The main door normally opens into the formal living; published houses stress that the
living is seen first on entry [S29], or in courtyard houses that the court is seen on entry [S23, S25]. Detached or
light steel car porches are a common cost choice [S31].

**Formal vs family living.** Formal living is at the front for visitors; family living is deeper, beside dining and
often beside the stair or pooja, with a patio/court [S18, S23, S29]. Under about 2200 sq ft there is only one living
room, and privacy from the front door is given by a short partition, a TV-unit screen or a foyer [S27].

**Dining as hub.** The dining hall is the circulation centre: kitchen, stair, wash basin, common toilet lobby and the
ground-floor bedroom all open from it or from a lobby off it [S8, S14, S27]. Because it is central it tends to have no
external wall - published houses solve this with a courtyard next to the dining (often on its west side with a
sliding door) [S14, S18, S24].

**Kitchen chain.** Dining -> kitchen (often open or with breakfast counter) -> work area -> rear yard door. Store opens
off the kitchen or work area. Every sourced plan above 1000 sq ft pairs "kitchen with adjacent work area"
[S8, S10, S14, S17, S26, S27, S29]. The working/spice kitchen, where provided, must be directly next to the show
kitchen or it goes unused [S35].

**Wash basin.** A basin in a niche or lobby beside the dining, screened from the table by a jali or low partition
[S17, S39]; commonly opposite the dining [S27] or under the stair [S29]. The common toilet door opens off the same
lobby, not off the dining room itself. [practice]

**Stair.** Three positions recur: (a) beside the dining, with crockery/storage or the wash under it [S27, S29];
(b) in the living/family space as a feature with a court or double-height skylit void [S14, S25, S27];
(c) centrally between front and back zones [S8]. The upper landing is usually widened into the upper living [S13].

**Ground-floor bedroom.** At least one, away from the front door, reached from the dining or a lobby, with a bath that
is attached or immediately next to it. Elder-friendly houses add ramps, grab rails and non-slip floors [S31].

**Courtyard / nadumuttam.** Classic form: four wings around a central open court with a walkway on all sides
[S41, S42]. Modern forms: (a) court between living and dining, grilled for security with a drain [S24];
(b) double-height court next to dining [S14]; (c) pocket courts flanking the dining [S1]; (d) court under the stair
[S18, S25]; (e) side court made by raising the boundary wall, roofed with grille and glass [S28b].

**Pooja.** Small room or niche near the family living/dining or beside the stair, never sharing a wall opening with a
toilet [S1, S18, S23]. North-east is the usual preference (section 4).

**Common toilet.** One on the ground floor reachable without passing through a bedroom; some 4BHK plans drop it
because all four bedrooms are attached [S9] - guests then use a bedroom's bath, which is a known weakness. A bath
shared between two rooms through two doors is a small-plot trick [S28].

**Upper floor.** Stair -> upper living/lounge -> bedrooms; front balcony over the sit-out or porch; master bedroom
often gets a private balcony facing the view [S1]; rear or side open terrace for drying, tank and solar
[S8, S16]. Study/office or library is the usual fourth upper space [S7, S25, S28b].

---

## 4. Orientation and vastu (client preferences)

### 4.1 Climate logic first (recommended default)

- West and south-west get the hard afternoon sun; buffer the west edge with stair, stores, toilets, utility; keep
  west windows few, small and shaded with verticals (a horizontal sunshade alone does not stop low sun). [src S43, S44]
- North light is soft; east sun is gentle (bedrooms, breakfast/kitchen); south is controllable with a horizontal
  projection. [src S44]
- Monsoon wind and rain come mainly from the south-west; one conservation architect notes traditional houses put the
  main living spaces to the south-west to catch the breeze and the kitchen to the north-east, downwind. [src S45]
- Openings on opposite walls; map sun path and wind before fixing rooms. [src S18, S25, S44]

### 4.2 Vastu conventions as commonly requested in Kerala

| Element | Usual preference | Source / note |
|---|---|---|
| House alignment | Square to the cardinal directions, within about 15 degrees; "corner-facing" houses are disliked | [S46] |
| Facing | East or north entry preferred; south accepted if exactly south | [S46, S47] |
| Kitchen | South-east **or north-east**; cook facing east | Kerala practice accepts north-east, unlike most pan-India guides which insist on south-east [S46]; south-east first, north-west second in a pan-India guide [S48] |
| Master bedroom | South-west corner (kannimoola) for the head of the family | [S46, S49] |
| Kannimoola (SW corner) | No toilet, no pit, no water; keep it "heavy" and well ventilated | [S49, S48] |
| Pooja | North-east (or east); idols facing east or west; not in the south-west | [S42, S47, S48] |
| Toilets | Away from the north-east and south-west corners and from the centre; west/north-west/south are the usual homes | [S47, S48, S50] - sources disagree on the north-west [U] |
| Centre of house | Open and light (the nadumuttam idea) | [S47, S50] |
| Well / sump | North-east, then east or north | [S48] |
| Septic tank / soak pit | North or east side, not south-west | [S48] [U - Kerala practitioners vary] |
| Overhead tank | West or south-west | [S50] |
| Bed head | South or east | [S36] |
| Stair | Rising clockwise; located south, west or south-west | [U] widely repeated in practice but not confirmed in the pages read |
| Traditional wing uses | Sources conflict: one gives south wing = kitchen, west = living/dining, east = pooja [S42]; another gives kitchen at north-east [S45] | treat as [U]; ask the client's vastu consultant |

### 4.3 Putting it together by plot facing

Canonical habit is entry + sit-out + living on the road side, kitchen/work area at the rear. Combining 4.1 and 4.2:

| Road on | Entry / sit-out | Living | Kitchen + work area | Master bed | Other beds | Stair / stores / toilets | Watch out |
|---|---|---|---|---|---|---|---|
| **North** | N face, towards NE | N or NE | SE (rear-east); NE possible if rear is tight | SW (rear-west) | NW, or upper floor | W side | Easiest case: public rooms in soft north light, services at south-east. South rear yard needs a deep overhang. |
| **East** | E face, towards NE | NE / E | SE (front-south corner) or NE - kitchen ends up near the road, so the work area needs a side door, or rotate kitchen to the rear NW as second choice | SW (rear) | NW or W with shading | W (rear) edge as heat buffer | Morning sun on the sit-out; rear is west, so put stair/baths/store there. |
| **South** | S face, in the SE half per vastu-minded clients | S / SE with deep verandah | SE (front) is awkward; NE at the rear is the practical Kerala answer | SW (front-west) - needs shading and noise buffer | N side | W | Front faces monsoon wind and sun: deep verandah / poomukham pays off. Clients often resist south facing; state trade-offs. |
| **West** | W face, in the NW half | Pull living back to N/E; front gets a deep verandah, porch and fins | SE (rear) or NE (rear) | SW (front) only with buffer balcony/jali, else N/E | N / E | Stack stair, powder room, store along the W front as buffer | Hardest for heat. Few, small, deep-set west windows; tree on the west. [src S43] |

Where vastu and climate/setbacks conflict (for example south-west master bedroom on a west-facing plot, or a
south-east kitchen that lands on the street front), state the conflict and offer both versions.

---

## 5. Climate-driven features

| Feature | What to do | Numbers | Basis |
|---|---|---|---|
| Verandah / poomukham / sit-out | Roofed, open-sided space on the entry side; continuous verandah on south and west where budget allows | width 1.2-1.5 m minimum; 1.8-2.4 m to be furnishable | [S22, S41, S45] |
| Deep eaves | Protect walls and windows from driving rain and high sun | 0.9-1.2 m traditional; sunshade about 0.45-0.6 m is the usual RCC minimum; eaves about 15-20 % of wall height | [S22, S44]. On small plots a side with a 0.6 m yard may only take a 0.3 m sunshade [S51] |
| Sloped roof | Sheds 6 months of rain; gable vents release hot air; do not seal them | traditional pitch is steep; 22-35 degrees is usual for tile [U - no source gave an angle] | [S52, S53] |
| Tile-on-truss over a flat slab | Very common now: flat RCC slab for future floor and security, with a steel truss + clay tile roof above, leaving a ventilated air gap | air gap acts as insulation | [S17, S23, S30] |
| Courtyard | Light + stack ventilation + rain experience; grille it; give it a drain | 2.5-3.5 m square small; court:built about 1:3 quoted as an ideal for compact courtyard houses (modern houses are far lower, about 1:10-1:15) | [S22, S24] |
| Double-height living / stair void | Works as a thermal chimney; skylight over stair or pooja | add a high-level outlet | [S1, S18, S27] |
| Cross ventilation | Openings on two walls of every habitable room; room depth <= about 3.6 m per window wall | window head 2.1-2.4 m | [S22, S25] |
| Jali / perforated brick / terracotta screens | Privacy + air on west walls, stair walls, compound walls, wash areas | - | [S1, S14, S28b, S54, S55] |
| Low sills | Traditional sills near the floor bring breeze to seated/sleeping level | - | [S45] |
| Plinth | Raise the floor | 0.45 m minimum advised; higher in flood-affected sites | [S56] |
| Flood design | Usable upper floor or loft as refuge with a balcony for rescue; stair wide enough to carry belongings; DB/inverter above flood level; raised toilet floors, non-return valve; elevated sump/tank; stilt option with parking below; avoid MDF/particle board at low level | 0.45 m minimum plinth; stilt height not specified | [S56]; subsidised houses in flood zones were built on raised plinths or pillars [S20] |
| Trees and boundary walls | Keep existing trees for wall shade; avoid tall solid compound walls that block breeze | - | [S33] |
| West wall | Light colour, cavity/insulated wall, deciduous planting | - | [S43] |

---

## 6. Structural and planning-grid habits

Most of this section is **[practice]**; the pages read gave few structural numbers. Confirm with the structural role.

| Item | Common Kerala practice | Tag |
|---|---|---|
| Structural system | Load-bearing masonry on rubble/RCC strip footing for 1-2 storeys on good soil; RCC frame (columns at wall junctions) for open plans, poor soil, stilts | [practice] |
| Room spans | 3.0-3.6 m typical; 4.2-4.8 m for living/dining with a beam; avoid slab panels over about 4.5 m without a beam | [practice] |
| Walls | External 200-230 mm (laterite, 8 in solid cement block, brick); internal 100-150 mm (4-6 in block). This repo models 230 external / 115 internal. Interlocking-block and thin block walls are used to save width on tight plots | [practice]; [S24, S28] |
| Column sizes | 230 x 230 to 230 x 450 mm hidden in walls | [practice] |
| Floor-to-floor | 3.0-3.3 m (10 ft ceilings are standard in published plan sets); repo sample uses 3.15 m | [S2-S6, S21] |
| Lintel / door head | 2.1 m; window heads 2.1-2.4 m | [S22, S57] |
| Stair, comfortable house practice | Riser 150-175 mm, tread 250-280 mm, flight width 0.9-1.2 m, landing = flight width | 6-7 in riser, 10-11 in tread, 3-4 ft width [S58] |
| Stair, rule book | Older KMBR text and a secondary summary of KMBR 2019 give width 1.2 m, tread 300 mm, riser 150 mm maximum, handrail 0.9 m. Whether single-family houses get a relaxation (0.9 m / 250 mm / 190 mm is often quoted) was **not confirmed** | [S40, S59] **[U] - check the gazette text; `rules/kmbr_2019.yaml` has no stair row yet** |
| Stair on small plots | Minimum stair, verandah and room-height dimensions are reported as not applying to plots up to 125 sq m | [S51] [U - confirm] |
| Stair room on the grid | 3.15 m floor height = 18 risers of 175 mm. Dog-leg: 2 flights x 8 treads x 0.25 m = 2.0 m run + 1.0 m landing -> **3.2 x 2.4 m** (tight) or **3.2 x 2.8 m** (comfortable, 1.2 m flights). Narrow form **2.0 x 4.0 m** | derived |
| Main door | 1.0-1.2 m wide x 2.1 m (single leaf 1.05 m is common; double leaf 1.2-1.5 m in larger houses) | 3.5 ft x 7 ft [S57]; 0.9 m x 2.4 m quoted for city houses [S60] |
| Bedroom door | 0.9 m x 2.1 m | [S57, S60] |
| Kitchen / work-area door | 0.75-0.9 m | [S57] |
| Bath door | 0.7-0.75 m | 2.25 ft [S57] |
| Windows | Built from shutter modules of about 0.5-0.6 m: 2-shutter 1.0-1.2 m, 3-shutter 1.5-1.8 m, 4-shutter 2.0-2.4 m; height 1.2-1.35 m; sill 0.6-0.9 m | living 5-6 ft x 4 ft, bedroom 4 x 4 ft, kitchen 4 x 3 ft above the counter, bath ventilator 2 x 1.5-2 ft at 1.5 m sill [S57]; module idea [practice] |
| Window area | About one-sixth of floor area for habitable rooms in this climate (already in the planner prompt) | [practice] [U as a statutory figure] |
| Car porch | 2.7 x 5.5 m statutory bay; draw 3.2 x 5.6; clear height 2.4-2.7 m | [S38] |
| Setbacks | Take from `rules/kmbr_2019.yaml`. For orientation: ordinary house 3.0 front / 1.5 rear / 1.0 sides; plots up to 125 sq m 1.8 / 1.0 / 0.6; front may drop to 2.0 m on narrow un-notified roads | [S38, S51] |
| Small-plot extras | Parking not mandatory; with neighbour's consent may abut rear/one side (max 7 m, 2 floors, no openings on that wall) | [S51] [U - confirm in rules] |

---

## 7. Common mistakes, and what makes a plan feel "Kerala" and liveable

**Mistakes seen in or warned about by sources**

1. Copying foreign or non-local forms that ignore six months of rain and humid heat: flat boxes with no overhang,
   unshaded glass. [S61, S54]
2. Over-building: 4000+ sq ft for 3-4 people, five bedrooms where four suffice, unused upper floors, three kitchens,
   a 750 sq ft work area, oversized baths and multiple balconies. [S33, S34, S61]
3. Insisting on dedicated pooja/study rooms nobody uses; build niches unless the family really needs rooms. [S61]
4. Felling site trees, filling wells, tall solid compound walls - all raise indoor temperature. [S33, S61]
5. Changing the plan mid-construction. Freeze the plan at G2. [S33]
6. Large unshaded windows with no privacy strategy; use grilles, jali, courtyards. [S54]
7. Poor space planning: cramped circulation, no furniture layout, dead corners. [S54]
8. Toilets in the south-west corner (for vastu-minded clients this is the single most disliked placement). [S49]
9. Sealing gable vents or building roofs that cannot dry. [S52]
10. Internal dining rooms with no daylight, bedrooms with one small window (a known weakness of old houses). [S45]

**Planner-level mistakes to check for (practice)**

- Toilet door opening straight into dining, kitchen or living; toilet sharing a wall opening with pooja.
- Kitchen without an external wall, or work area without its own outside door.
- Main door giving a straight view into a bedroom, toilet or the kitchen sink.
- Bedroom reachable only through another bedroom; stair starting inside a bedroom or kitchen.
- Car porch that is shorter than 5.5 m or blocks the sit-out steps; no turning room in a 3 m front yard.
- Wet areas scattered so that three or four plumbing shafts are needed.
- West-facing bedroom with large glazing and no buffer.
- No ground-floor bedroom + bath for elders.
- First floor bigger than or misaligned with the ground floor walls (walls landing mid-slab).
- Septic tank/well too close to each other or the boundary (see rules) - fix them at site-plan stage, not after.

**What makes it feel Kerala and liveable**

- A real sit-out with a seat (charupadi), used daily; the porch beside it, not in front of it.
- Dining as the family room, with a court or large window beside it and the wash basin a few steps away.
- Kitchen + work area + rear door + drying yard as one working chain; firewood/secondary stove and washing machine
  in the work area.
- One bedroom downstairs for parents.
- Sloping tiled roof (or tile over slab) with generous eaves; verandah on the rainy/sunny sides.
- A pocket court, tulsi thara or planted light well visible from the entry axis.
- Breeze path through the house front to back; jali screens instead of blank walls.
- Upper lounge at the stair head, balcony over the sit-out, open terrace at the back.

---

## 8. Archetype plans (reproducible on the 0.2 m grid)

These are **original synthesised layouts**, calibrated against the programmes and areas in the sources named under
each one. They are not copies of any published drawing. All rectangles were machine-checked: each ground floor
tiles its bounding box exactly on the 0.2 m grid with no overlaps.

**Coordinate convention (canonical frame).** `rect = [u, v, w, d]` in metres on wall centrelines; origin at the
building's rear-left corner; `u` runs along the frontage, `v` runs from the rear (0) to the road side (max).
As drawn = road on **north** (u = east, v = north). To reuse:

| Road on | Transform from canonical frame | Typical mirror |
|---|---|---|
| North | none (x = u, y = v) | mirror u if kitchen should move to the other rear corner |
| South | rotate 180 degrees (x = W - u - w, y = D - v - d) | mirror u to choose SE vs SW for the porch |
| East | rotate so v -> +x (x = v, y = W - u - w; swap w, d) | mirror to put kitchen at SE or NE |
| West | rotate so v -> -x (x = D - v - d, y = u; swap w, d) | mirror so services buffer the west front |

Then add the yard offsets from `envelope.json`.

### A1 - Core 2BHK, about 465 sq ft (government-assisted / starter house)
Plot 2-4 cents. Single storey, flat slab, future stair outside. Footprint 6.0 x 7.2 m. Calibrated to [S19, S20].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Hall (living+dining) | `living` | [0, 0, 3.2, 4.4] | 3.2 x 4.4 | 10.5 x 14.4 | 14.1 |
| Bedroom 1 | `bedroom` | [3.2, 0, 2.8, 3] | 2.8 x 3.0 | 9.2 x 9.8 | 8.4 |
| Lobby | `lobby` | [3.2, 3, 1.2, 1.4] | 1.2 x 1.4 | 3.9 x 4.6 | 1.7 |
| Bath/WC | `toilet` | [4.4, 3, 1.6, 1.4] | 1.6 x 1.4 | 5.2 x 4.6 | 2.2 |
| Bedroom 2 | `bedroom` | [3.2, 4.4, 2.8, 2.8] | 2.8 x 2.8 | 9.2 x 9.2 | 7.8 |
| Kitchen | `kitchen` | [0, 4.4, 3.2, 2.8] | 3.2 x 2.8 | 10.5 x 9.2 | 9.0 |
| Sit-out (projects at front) | `sitout` | [0, -1.2, 3.2, 1.2] | 3.2 x 1.2 | 10.5 x 3.9 | 3.8 |

Adjacency: sit-out -> hall (door on front wall). Hall -> kitchen (opening on v = 4.4). Hall -> lobby (on u = 3.2) ->
both bedrooms and the bath. Kitchen has the rear door. Bedrooms are below normal comfort size (about 8-9 sq m) -
acceptable only in this band. Every room has at least one external wall.

### A2 - 3-cent G+1, 3BHK, about 1,300 sq ft
Plot 9.0 x 13.5 m (3 cents, small-plot yards: front 2.5 kept, rear 1.0, sides 0.6 and 1.6). Footprint 6.8 x 10.0 m.
No car porch (two-wheeler in the front yard). Calibrated to [S13, S27, S28b, S51].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Bedroom 1 | `bedroom` | [0, 6.4, 3.2, 3.6] | 3.2 x 3.6 | 10.5 x 11.8 | 11.5 |
| Sit-out | `sitout` | [3.2, 8.6, 3.6, 1.4] | 3.6 x 1.4 | 11.8 x 4.6 | 5.0 |
| Living | `living` | [3.2, 5, 3.6, 3.6] | 3.6 x 3.6 | 11.8 x 11.8 | 13.0 |
| Common bath | `toilet` | [0, 4.8, 1.8, 1.6] | 1.8 x 1.6 | 5.9 x 5.2 | 2.9 |
| Wash lobby | `lobby` | [1.8, 4.8, 1.4, 1.6] | 1.4 x 1.6 | 4.6 x 5.2 | 2.2 |
| Stair | `stair` | [0, 2.4, 3.2, 2.4] | 3.2 x 2.4 | 10.5 x 7.9 | 7.7 |
| Dining | `dining` | [3.2, 2.4, 3.6, 2.6] | 3.6 x 2.6 | 11.8 x 8.5 | 9.4 |
| Kitchen | `kitchen` | [3.2, 0, 3.6, 2.4] | 3.6 x 2.4 | 11.8 x 7.9 | 8.6 |
| Work area | `work_area` | [1.2, 0, 2, 2.4] | 2.0 x 2.4 | 6.6 x 7.9 | 4.8 |
| Store | `store` | [0, 0, 1.2, 2.4] | 1.2 x 2.4 | 3.9 x 7.9 | 2.9 |

GF adjacency: sit-out -> living (door on v = 8.6). Living -> dining (wide opening on v = 5.0). Living -> wash lobby
(u = 3.2) -> common bath, Bedroom 1 and stair. Stair also opens to dining (u = 3.2). Dining -> kitchen (v = 2.4) ->
work area (u = 3.2) -> store; rear door from work area.
FF: Master [0, 6.4, 3.2, 3.6] over Bedroom 1; master bath [0, 4.8, 1.8, 1.6] stacked; lobby [1.8, 4.8, 1.4, 1.6];
stair [0, 2.4, 3.2, 2.4]; Bedroom 2 [3.2, 5.0, 3.6, 3.6]; balcony [3.2, 8.6, 3.6, 1.4] over the sit-out; upper lounge
[3.2, 2.4, 3.6, 2.6]; common bath [3.2, 0.8, 2.0, 1.6] over the kitchen wet wall; rest of the rear is open terrace.
GF 68 sq m + FF about 55 sq m.

### A3 - 5-cent G+1, 3BHK, dining hub, about 1,800 sq ft
Plot 12.0 x 16.9 m (5 cents; front 3.0, rear 1.5, sides 1.2). Footprint 9.6 x 12.4 m including car porch.
Calibrated to [S8, S11, S14].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Work area | `work_area` | [0, 0, 1.8, 4] | 1.8 x 4.0 | 5.9 x 13.1 | 7.2 |
| Kitchen | `kitchen` | [1.8, 0, 3, 4] | 3.0 x 4.0 | 9.8 x 13.1 | 12.0 |
| Common bath | `toilet` | [4.8, 0, 1.6, 2.4] | 1.6 x 2.4 | 5.2 x 7.9 | 3.8 |
| Wash lobby | `lobby` | [4.8, 2.4, 1.6, 1.6] | 1.6 x 1.6 | 5.2 x 5.2 | 2.6 |
| Bedroom 1 (parents) | `bedroom` | [6.4, 0, 3.2, 4] | 3.2 x 4.0 | 10.5 x 13.1 | 12.8 |
| Stair | `stair` | [0, 4, 3.2, 2.8] | 3.2 x 2.8 | 10.5 x 9.2 | 9.0 |
| Dining / family hub | `dining` | [3.2, 4, 6.4, 4] | 6.4 x 4.0 | 21.0 x 13.1 | 25.6 |
| Car porch | `porch` | [0, 6.8, 3.2, 5.6] | 3.2 x 5.6 | 10.5 x 18.4 | 17.9 |
| Foyer + pooja niche | `lobby` | [3.2, 8, 2.8, 2.4] | 2.8 x 2.4 | 9.2 x 7.9 | 6.7 |
| Sit-out | `sitout` | [3.2, 10.4, 2.8, 2] | 2.8 x 2.0 | 9.2 x 6.6 | 5.6 |
| Living | `living` | [6, 8, 3.6, 4.4] | 3.6 x 4.4 | 11.8 x 14.4 | 15.8 |

GF adjacency: porch beside sit-out; sit-out -> foyer (v = 10.4) -> living (u = 6.0) and dining (v = 8.0); living also
opens to dining (v = 8.0). Dining is the hub: stair (u = 3.2), kitchen (v = 4.0, u 3.2-4.8), wash lobby (v = 4.0,
u 4.8-6.4). Lobby -> common bath and Bedroom 1 (bath is effectively semi-attached). Kitchen -> work area (u = 1.8) ->
rear door. Dining has an external side wall (u = 9.6) for a large window.
FF: Master [6.4, 0, 3.2, 4.0]; master bath [4.8, 0, 1.6, 2.4] stacked; dressing [4.8, 2.4, 1.6, 1.6]; Bedroom 2
[0, 0, 3.2, 4.0]; bath 2 [3.2, 0, 1.6, 2.4] sharing the same shaft; passage [3.2, 2.4, 1.6, 1.6]; stair
[0, 4.0, 3.2, 2.8]; upper living [3.2, 4.0, 3.6, 4.0]; balcony [3.2, 8.0, 2.8, 1.6]; terrace over the living, the
rest of the dining and the porch. GF 101 sq m (excluding porch) + FF about 66 sq m.

### A4 - Single-storey 3BHK, about 1,150 sq ft, tile roof over slab
Plot 13.5 x 18.0 m (6 cents) or larger. Footprint 11.2 x 11.6 m including porch. Calibrated to [S10, S12, S17].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Work area | `work_area` | [0, 0, 2, 2.4] | 2.0 x 2.4 | 6.6 x 7.9 | 4.8 |
| Kitchen | `kitchen` | [2, 0, 3.6, 2.4] | 3.6 x 2.4 | 11.8 x 7.9 | 8.6 |
| Light court (open to sky, grilled) | `courtyard` | [5.6, 0, 2, 2.4] | 2.0 x 2.4 | 6.6 x 7.9 | 4.8 |
| Bedroom 3 | `bedroom` | [0, 2.4, 3.6, 3.6] | 3.6 x 3.6 | 11.8 x 11.8 | 13.0 |
| Car porch | `porch` | [0, 6, 3.6, 5.6] | 3.6 x 5.6 | 11.8 x 18.4 | 20.2 |
| Dining | `dining` | [3.6, 2.4, 4, 3.6] | 4.0 x 3.6 | 13.1 x 11.8 | 14.4 |
| Living | `living` | [3.6, 6, 4, 4] | 4.0 x 4.0 | 13.1 x 13.1 | 16.0 |
| Sit-out | `sitout` | [3.6, 10, 4, 1.6] | 4.0 x 1.6 | 13.1 x 5.2 | 6.4 |
| Master bedroom | `master_bedroom` | [7.6, 0, 3.6, 3.8] | 3.6 x 3.8 | 11.8 x 12.5 | 13.7 |
| Passage + wash | `lobby` | [7.6, 3.8, 1.6, 3.8] | 1.6 x 3.8 | 5.2 x 12.5 | 6.1 |
| Master bath | `toilet` | [9.2, 3.8, 2, 1.8] | 2.0 x 1.8 | 6.6 x 5.9 | 3.6 |
| Common bath | `toilet` | [9.2, 5.6, 2, 2] | 2.0 x 2.0 | 6.6 x 6.6 | 4.0 |
| Bedroom 2 | `bedroom` | [7.6, 7.6, 3.6, 4] | 3.6 x 4.0 | 11.8 x 13.1 | 14.4 |

Adjacency: porch beside living; sit-out -> living (v = 10.0) -> dining (v = 6.0). Dining -> kitchen (v = 2.4,
u 3.6-5.6), Bedroom 3 (u = 3.6) and passage (u = 7.6). Passage (with wash basin) -> master bedroom, common bath,
Bedroom 2. Master bath opens from the master (v = 3.8). Kitchen -> work area -> rear door. The 2.0 x 2.4 m rear light
court gives the otherwise internal dining a window wall and the kitchen a second opening. Bedroom 3 has one external
wall only - give it a wide window plus a high vent to the dining. Stair for a future floor: reserve the court/work
area corner or an external flight.

### A5 - Narrow-plot linear house (6 m wide plot), G+1 4BHK, about 1,850 sq ft
Plot 6.0 x 33.7 m (5 cents), side yards 1.0 m each, so the house is only 4.0 m wide. Footprint 4.0 x 23.2 m; car
stands in the 6 m front yard under a light roof. Calibrated to [S26, S28, S18].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Work area | `work_area` | [0, 0, 4, 1.6] | 4.0 x 1.6 | 13.1 x 5.2 | 6.4 |
| Kitchen | `kitchen` | [0, 1.6, 4, 3.2] | 4.0 x 3.2 | 13.1 x 10.5 | 12.8 |
| Dining | `dining` | [0, 4.8, 4, 3.6] | 4.0 x 3.6 | 13.1 x 11.8 | 14.4 |
| Stair | `stair` | [0, 8.4, 2, 4] | 2.0 x 4.0 | 6.6 x 13.1 | 8.0 |
| Skylit court (walkable) | `courtyard` | [2, 8.4, 2, 4] | 2.0 x 4.0 | 6.6 x 13.1 | 8.0 |
| Passage | `lobby` | [0, 12.4, 1.2, 5.2] | 1.2 x 5.2 | 3.9 x 17.1 | 6.2 |
| Common bath | `toilet` | [1.2, 12.4, 2.8, 1.6] | 2.8 x 1.6 | 9.2 x 5.2 | 4.5 |
| Bedroom 1 | `bedroom` | [1.2, 14, 2.8, 3.6] | 2.8 x 3.6 | 9.2 x 11.8 | 10.1 |
| Living | `living` | [0, 17.6, 4, 4] | 4.0 x 4.0 | 13.1 x 13.1 | 16.0 |
| Sit-out | `sitout` | [0, 21.6, 4, 1.6] | 4.0 x 1.6 | 13.1 x 5.2 | 6.4 |

Adjacency (front to rear): sit-out -> living -> side passage (1.2 m) serving Bedroom 1 and the common bath -> skylit
stair court -> dining -> kitchen -> work area -> rear door. The court is walkable, double height, with a roof skylight
and high vents: it is the only way to light the middle of a 23 m deep plan.
FF: master [0, 17.6, 4.0, 4.0] with balcony [0, 21.6, 4.0, 1.6]; passage [0, 12.4, 1.2, 5.2]; bath [1.2, 12.4, 2.8,
1.6] stacked; Bedroom 3 [1.2, 14.0, 2.8, 3.6]; stair [0, 8.4, 2.0, 4.0]; void over the court; lounge [0, 4.8, 4.0,
3.6]; Bedroom 4 [0, 1.6, 4.0, 3.2] with bath [0, 0, 2.0, 1.6] and utility terrace [2.0, 0, 2.0, 1.6].
Bedrooms are 2.8 m wide on centrelines (about 2.6 m clear) - the price of the plot width.

### A6 - Compact courtyard house (modern nalukettu), single storey 3BHK, about 1,750 sq ft
Plot 10 cents or more (about 18 x 22.5 m). Footprint 12.8 x 13.6 m; car porch detached at the side. Sloped tile roof
draining into the court. Calibrated to [S24, S22, S23, S41, S42].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Work area | `work_area` | [0, 0, 4, 1.6] | 4.0 x 1.6 | 13.1 x 5.2 | 6.4 |
| Kitchen | `kitchen` | [0, 1.6, 4, 3.2] | 4.0 x 3.2 | 13.1 x 10.5 | 12.8 |
| Store | `store` | [0, 4.8, 2.2, 1.6] | 2.2 x 1.6 | 7.2 x 5.2 | 3.5 |
| Pooja | `pooja` | [2.2, 4.8, 1.8, 1.6] | 1.8 x 1.6 | 5.9 x 5.2 | 2.9 |
| Common bath | `toilet` | [0, 6.4, 2.2, 2] | 2.2 x 2.0 | 7.2 x 6.6 | 4.4 |
| Wash lobby | `lobby` | [2.2, 6.4, 1.8, 2] | 1.8 x 2.0 | 5.9 x 6.6 | 3.6 |
| Bedroom 2 | `bedroom` | [0, 8.4, 4, 3.6] | 4.0 x 3.6 | 13.1 x 11.8 | 14.4 |
| Dining | `dining` | [4, 0, 4.8, 4.8] | 4.8 x 4.8 | 15.7 x 15.7 | 23.0 |
| Gallery | `lobby` | [4, 4.8, 1.2, 3.2] | 1.2 x 3.2 | 3.9 x 10.5 | 3.8 |
| Nadumuttam (open court) | `courtyard` | [5.2, 4.8, 3.6, 3.2] | 3.6 x 3.2 | 11.8 x 10.5 | 11.5 |
| Living | `living` | [4, 8, 4.8, 4] | 4.8 x 4.0 | 15.7 x 13.1 | 19.2 |
| Master bedroom | `master_bedroom` | [8.8, 0, 4, 4] | 4.0 x 4.0 | 13.1 x 13.1 | 16.0 |
| Dressing | `dressing` | [8.8, 4, 1.8, 2] | 1.8 x 2.0 | 5.9 x 6.6 | 3.6 |
| Master bath | `toilet` | [10.6, 4, 2.2, 2] | 2.2 x 2.0 | 7.2 x 6.6 | 4.4 |
| Dressing / study niche | `dressing` | [8.8, 6, 1.8, 2] | 1.8 x 2.0 | 5.9 x 6.6 | 3.6 |
| Bed 3 bath | `toilet` | [10.6, 6, 2.2, 2] | 2.2 x 2.0 | 7.2 x 6.6 | 4.4 |
| Bedroom 3 | `bedroom` | [8.8, 8, 4, 4] | 4.0 x 4.0 | 13.1 x 13.1 | 16.0 |
| Poomukham + front verandah | `verandah` | [0, 12, 12.8, 1.6] | 12.8 x 1.6 | 42.0 x 5.2 | 20.5 |

Adjacency: verandah -> living (main door on v = 12.0); court is seen straight ahead on entry. Living -> gallery
(1.2 m, along the court) -> dining. Gallery -> pooja and wash lobby (u = 4.0); lobby -> common bath and Bedroom 2.
Dining -> kitchen (u = 4.0) -> work area and store; dining -> master bedroom (u = 8.8). Bedroom 3 from the living
(u = 8.8) with its own bath. The two dressing niches and the living, dining and gallery all open onto the court.
Enclosed area 142 sq m + 20 sq m verandah; court 11.5 sq m (about 1:12 of built area).

### A7 - Mid-size G+1 4BHK, about 2,200 sq ft
Plot 13.0 x 21.8 m (7 cents). Footprint 10.4 x 12.0 m including porch. Calibrated to [S9, S14, S16].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Bedroom 1 (parents) | `bedroom` | [0, 0, 3.6, 4] | 3.6 x 4.0 | 11.8 x 13.1 | 14.4 |
| Stair | `stair` | [0, 4, 3.6, 2.4] | 3.6 x 2.4 | 11.8 x 7.9 | 8.6 |
| Car porch | `porch` | [0, 6.4, 3.6, 5.6] | 3.6 x 5.6 | 11.8 x 18.4 | 20.2 |
| Bed 1 bath | `toilet` | [3.6, 0, 1.8, 2.4] | 1.8 x 2.4 | 5.9 x 7.9 | 4.3 |
| Common bath | `toilet` | [5.4, 0, 1.4, 2.4] | 1.4 x 2.4 | 4.6 x 7.9 | 3.4 |
| Wash lobby | `lobby` | [3.6, 2.4, 3.2, 1.6] | 3.2 x 1.6 | 10.5 x 5.2 | 5.1 |
| Family hall | `family` | [3.6, 4, 3.2, 4] | 3.2 x 4.0 | 10.5 x 13.1 | 12.8 |
| Foyer + pooja niche | `lobby` | [3.6, 8, 3.2, 2.4] | 3.2 x 2.4 | 10.5 x 7.9 | 7.7 |
| Sit-out | `sitout` | [3.6, 10.4, 3.2, 1.6] | 3.2 x 1.6 | 10.5 x 5.2 | 5.1 |
| Work area | `work_area` | [6.8, 0, 3.6, 1.6] | 3.6 x 1.6 | 11.8 x 5.2 | 5.8 |
| Kitchen | `kitchen` | [6.8, 1.6, 3.6, 3.2] | 3.6 x 3.2 | 11.8 x 10.5 | 11.5 |
| Dining | `dining` | [6.8, 4.8, 3.6, 3.2] | 3.6 x 3.2 | 11.8 x 10.5 | 11.5 |
| Living | `living` | [6.8, 8, 3.6, 4] | 3.6 x 4.0 | 11.8 x 13.1 | 14.4 |

GF adjacency: porch | sit-out -> foyer (v = 10.4) -> living (u = 6.8) and family hall (v = 8.0). Family hall and dining
form one open space 6.8 m wide. Family hall -> stair (u = 3.6) and wash lobby (v = 4.0) -> Bedroom 1, its bath is
entered from the bedroom; common bath from the lobby. Dining -> kitchen (v = 4.8) -> work area -> rear door. The two
ground-floor baths are back to back beside the kitchen/work wet wall (one shaft). The family hall has no external
wall of its own apart from a short length onto the porch: keep it open to the dining and put a skylight or
double-height void over the stair.
FF: master [0, 0, 3.6, 4.0]; master bath [3.6, 0, 1.8, 2.4] and bath 3 [5.4, 0, 1.4, 2.4] stacked; dressing lobby
[3.6, 2.4, 3.2, 1.6]; stair; upper living [3.6, 4.0, 3.2, 4.0]; Bedroom 3 [6.8, 0, 3.6, 4.8]; study [6.8, 4.8, 3.6,
3.2]; Bedroom 4 [6.8, 8.0, 3.6, 4.0] with bath [3.6, 8.0, 1.6, 2.4] + dressing [5.2, 8.0, 1.6, 2.4] (second shaft,
over the foyer - the honest trade-off of four attached baths); balcony [3.6, 10.4, 3.2, 1.6]; terrace over the porch.
GF 105 sq m (excluding porch) + FF about 100 sq m.

### A8 - Premium G+1 4BHK with formal + family living and courtyard, about 3,200 sq ft
Plot 12-15 cents (about 18 x 27 m). Footprint 14.4 x 16.0 m. Calibrated to [S7, S15, S18, S25, S2, S4].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Bedroom 1 (parents) | `bedroom` | [0, 0, 4.4, 4] | 4.4 x 4.0 | 14.4 x 13.1 | 17.6 |
| Bed 1 bath | `toilet` | [0, 4, 2.2, 2] | 2.2 x 2.0 | 7.2 x 6.6 | 4.4 |
| Dressing | `dressing` | [2.2, 4, 2.2, 2] | 2.2 x 2.0 | 7.2 x 6.6 | 4.4 |
| Wash lobby | `lobby` | [0, 6, 4.4, 1.2] | 4.4 x 1.2 | 14.4 x 3.9 | 5.3 |
| Common bath | `toilet` | [0, 7.2, 2, 1.8] | 2.0 x 1.8 | 6.6 x 5.9 | 3.6 |
| Store | `store` | [0, 9, 2, 1.4] | 2.0 x 1.4 | 6.6 x 4.6 | 2.8 |
| Stair | `stair` | [2, 7.2, 2.4, 3.2] | 2.4 x 3.2 | 7.9 x 10.5 | 7.7 |
| Formal living (double height) | `living` | [0, 10.4, 4.4, 5.6] | 4.4 x 5.6 | 14.4 x 18.4 | 24.6 |
| Pantry store | `store` | [4.4, 0, 2.8, 3.2] | 2.8 x 3.2 | 9.2 x 10.5 | 9.0 |
| Utility / laundry | `utility` | [7.2, 0, 2.4, 3.2] | 2.4 x 3.2 | 7.9 x 10.5 | 7.7 |
| Dining | `dining` | [4.4, 3.2, 5.2, 4.8] | 5.2 x 4.8 | 17.1 x 15.7 | 25.0 |
| Courtyard | `courtyard` | [4.4, 8, 2.8, 3.6] | 2.8 x 3.6 | 9.2 x 11.8 | 10.1 |
| Passage | `lobby` | [7.2, 8, 2.4, 3.6] | 2.4 x 3.6 | 7.9 x 11.8 | 8.6 |
| Foyer | `lobby` | [4.4, 11.6, 3.2, 2.8] | 3.2 x 2.8 | 10.5 x 9.2 | 9.0 |
| Pooja | `pooja` | [7.6, 11.6, 2, 2.8] | 2.0 x 2.8 | 6.6 x 9.2 | 5.6 |
| Sit-out | `sitout` | [4.4, 14.4, 5.2, 1.6] | 5.2 x 1.6 | 17.1 x 5.2 | 8.3 |
| Work area / working kitchen | `work_area` | [9.6, 0, 4.8, 2] | 4.8 x 2.0 | 15.7 x 6.6 | 9.6 |
| Kitchen | `kitchen` | [9.6, 2, 4.8, 4] | 4.8 x 4.0 | 15.7 x 13.1 | 19.2 |
| Family living | `family` | [9.6, 6, 4.8, 4.4] | 4.8 x 4.4 | 15.7 x 14.4 | 21.1 |
| Car porch | `porch` | [9.6, 10.4, 4.8, 5.6] | 4.8 x 5.6 | 15.7 x 18.4 | 26.9 |

GF adjacency: porch | sit-out -> foyer (v = 14.4) with pooja beside it; foyer -> formal living (u = 4.4) and, straight
ahead, the courtyard and the passage (v = 11.6) -> family living (u = 9.6) and dining (v = 8.0). Dining -> kitchen
(u = 9.6) -> work area/working kitchen (v = 2.0) -> utility (u = 9.6) and rear door; pantry from dining (v = 3.2).
Dining -> wash lobby (u = 4.4) -> common bath, stair, and Bedroom 1 via its dressing. Dining is lit from the court
(sliding doors) - it has no other external wall, so the court must stay open or glazed-roofed with vents.
FF (about 110 sq m): master over Bedroom 1 with stacked bath + dressing; Bedroom 3 over the kitchen with bath over the
work area; Bedroom 4 over the family living; upper living over dining/passage looking into the court void and the
double-height formal living; balcony over the sit-out; home theatre or study over pantry + utility; terrace over
the porch.

### A9 - Budget 2BHK single storey, about 830 sq ft, expandable
Plot 4-5 cents. Footprint 8.0 x 9.6 m. Calibrated to [S3, S5, S10].

| Room | type | rect [u, v, w, d] m | size m | size ft | area m2 |
|---|---|---|---|---|---|
| Kitchen | `kitchen` | [0, 0, 3, 3.2] | 3.0 x 3.2 | 9.8 x 10.5 | 9.6 |
| Work area | `work_area` | [3, 0, 1.4, 3.2] | 1.4 x 3.2 | 4.6 x 10.5 | 4.5 |
| Living + dining hall | `living` | [0, 3.2, 4.4, 4.8] | 4.4 x 4.8 | 14.4 x 15.7 | 21.1 |
| Sit-out | `sitout` | [0, 8, 4.4, 1.6] | 4.4 x 1.6 | 14.4 x 5.2 | 7.0 |
| Bedroom 2 | `bedroom` | [4.4, 0, 3.6, 4] | 3.6 x 4.0 | 11.8 x 13.1 | 14.4 |
| Wash lobby | `lobby` | [4.4, 4, 1.6, 2] | 1.6 x 2.0 | 5.2 x 6.6 | 3.2 |
| Common bath | `toilet` | [6, 4, 2, 2] | 2.0 x 2.0 | 6.6 x 6.6 | 4.0 |
| Bedroom 1 | `bedroom` | [4.4, 6, 3.6, 3.6] | 3.6 x 3.6 | 11.8 x 11.8 | 13.0 |

Adjacency: sit-out -> hall; hall -> kitchen (v = 3.2) -> work area (rear door); hall -> wash lobby (u = 4.4) -> both
bedrooms and the common bath. Variant with two baths: lengthen the house by 1.2 m and split the bath band into an
attached bath for Bedroom 1 and a common bath. Future stair: external flight beside the work area, or convert the
work area and add a new one behind.

### A10 - Variants to generate from the above rather than draw separately
- **Corner plot** (two road edges, both get road setbacks, which can cost a lot on 3 cents [S28b]): take A2/A3/A7,
  put the car porch on the secondary road and the sit-out on the primary road; treat both street faces as
  elevations [S29].
- **Flood-affected site**: any archetype with plinth raised (0.9-1.5 m with a ramp) or A2/A5 on stilts with parking
  under; guarantee an upper refuge with balcony [S56].
- **Colonial / verandah-front**: A7 or A8 with a full-width front verandah (1.8-2.4 m), a second sit-out off the
  dining/family side, guest living off the foyer and a pebble court [S15].
- **Tropical-modern small plot**: A2/A3 with double-height living, pocket courts either side of the dining, jali
  compound wall, part of the plot given to a planted entry strip [S1].
- **Repo sample villa** (`examples/sample-villa`): already a tenth archetype - 5.5 cents, north road, G+1 4BHK with
  office.

---

## 9. Proposed improvements for this repo

### 9a. Parametric archetype library

Add `templates/archetypes/` with one JSON (or small Python generator like `make_sample.py`) per archetype above:

```json
{"id": "A3_dining_hub_g1_3bhk",
 "fits": {"plot_area_cents": [4.5, 7], "min_envelope": [9.6, 12.4], "storeys": 2, "bedrooms": 3,
          "built_up_sqft": [1500, 1900]},
 "frame": "canonical: u along frontage, v rear->front",
 "bands_u": [3.2, 2.8, 3.6], "bands_v": [4.0, 4.0, 4.4],
 "stretch": {"u": [2], "v": [1]},
 "levels": {"GF": [["GF-KIT", "kitchen", 1.8, 0, 3.0, 4.0]], "FF": []},
 "doors": [["GF-DIN", "GF-KIT"], ["GF-KIT", "GF-WRK"], ["GF-WRK", "OUT"]],
 "wet_stacks": [[4.8, 0, 1.6, 2.4]],
 "notes": "dining hub; semi-attached GF bath"}
```

- Store rooms as band indices so the planner can **stretch** named bands to fill the envelope on the 0.2 m grid
  without breaking tiling (for example living/dining band +0.4 m).
- `kbs.py archetype <name> --id A3 --facing east --mirror auto` should rotate/mirror (table in section 8), add yard
  offsets from `envelope.json`, and write `03_design/options/option_X.json`.
- Selection helper: filter by envelope size, bedrooms, storeys, budget band (section 1), then let the planner adapt.
- Doors stored as room-pair adjacencies, converted to `openings` at the midpoint of the shared edge.
- Keep the tiling validator used for this document (overlap + coverage on the grid) as a unit test for every
  archetype at every facing.

### 9b. Schema additions for plan.json

| Addition | Why |
|---|---|
| Room types: `courtyard` (open to sky or skylit; not built-up; needs drain), `car_porch` (distinct from entry `porch`), `foyer`, `passage`, `wash` (basin lobby), `powder`, `study`, `pantry`, `working_kitchen`, `home_theatre`, `servant`, `void` (double height over the room below), `ramp` | These appear constantly in Kerala programmes (section 1) and behave differently for area, MEP and BOQ |
| `rooms[].attached_to` (room id) | Distinguish attached vs common baths, dressing rooms |
| `rooms[].ceiling: "double"` or a `voids[]` list per upper level | Double-height living/stair, court cut-outs |
| `rooms[].floor_offset` | Sunken courts, split levels, raised toilets in flood zones |
| `site.north_angle_deg` (plot +y vs true north) and `site.facing` | Real plots are not square to north; vastu tolerance of about 15 degrees and sun/wind logic need it |
| `site.flood_level_m`, `site.prevailing_wind` | Plinth and refuge checks; ventilation scoring |
| `brief.vastu: none / light / strict` + `brief.priorities` | So checks report vastu items as INFO or REVIEW, never FAIL |
| `openings[].kind` (main, internal, rear, sliding, french, jali), `swing`, `hinge_side`, `shade_depth` | Door-into-what checks, privacy lines, sunshade checks |
| `openings[]` type `jali` and `skylight` | Climate features in section 5 |
| `stairs[]`: `type` (dog_leg, straight, L), `flight_width`, `riser`, `tread`, `rise_direction` (cw/ccw), `start_edge` | Stair fit check, vastu preference, headroom |
| `roof`: `type` (flat, sloped, tile_on_truss_over_slab, mixed), `pitch_deg`, `eave_overhang`, `zones[]` | Sloped/tile roofs dominate Kerala styles; BOQ and 3D need them |
| `site.features[]` add `tulsi_thara`, `car_space_open`, `drying_yard`, `compound_gate_secondary`, `borewell`, `biogas` | Site planning items in sources |
| `wet_shafts[]` (or derive) | Plumbing-stack check |
| `fixtures[]` light list: `basin`, `sink`, `hob`, `wm`, `bed` (with head direction), `wardrobe` | Lets checks test door clashes, bed fit, kitchen triangle, bed-head preference |
| `meta.archetype`, `meta.transform` | Traceability from archetype to option |

### 9c. Checklist to add to the plan-authoring skill

Programme
1. Pick the programme from the area band table (section 1) before drawing; state what was left out and why.
2. One bedroom + bath on the ground floor unless the client refuses in writing.
3. Upper floor 60-75 % of ground floor; upper walls sit on lower walls.

Sequence and zoning
4. Road -> porch beside (not in front of) sit-out -> main door -> foyer or screened living.
5. Dining is the hub; give it daylight (external wall or court) and put the wash basin lobby next to it.
6. Kitchen on an external wall, adjoining dining and work area; work area has its own outside door; store off
   kitchen or work area.
7. No toilet door onto dining, kitchen or living; go through a lobby. No toilet against the pooja opening.
8. No bedroom through another bedroom; stair starts from dining/family/lobby and arrives in a lounge or lobby.
9. Main door does not look straight into a bedroom, toilet or the kitchen.

Dimensions
10. Use the "grid size" column in section 2; never below the minimum column without recording it.
11. Stair room: 3.2 x 2.8 (or 2.0 x 4.0 narrow); check riser count against floor-to-floor height.
12. Car porch at least 3.0 x 5.6 on the grid; front yard still passes the setback check.

Climate
13. Two external openings on different walls for each bedroom/living where geometry allows; otherwise one wide
    window + high vent to a ventilated neighbour.
14. West edge = stair, baths, stores where possible; west bedroom windows small and shaded.
15. Roofed open space (sit-out/verandah) on the entry; overhang 0.6 m minimum, 0.9-1.2 preferred, subject to yard
    width.
16. Plan deeper than about 10 m or wider than about 8 m without a side yard needs a court, skylit stair or light well.
17. Plinth 0.45 m minimum; flood sites: raise and guarantee an upper refuge.

Services
18. Stack baths; aim for at most two wet shafts; kitchen/work area on one of them.
19. Fix well, septic tank, soak pit and their clearances on the site plan before freezing the footprint.

Vastu (only when the brief asks)
20. Report kitchen (SE or NE), master (SW), pooja (NE), no toilet in SW/NE corners, stair turn - as preferences met
    or not met, with the climate/setback conflict stated.

Options
21. Offer genuinely different archetypes at G2 (for example A3 hub vs A6 court vs A5 linear), not three tweaks of one.

### 9d. Automatic plan-quality checks (`kbs.py quality <name>`)

Statuses: FAIL only for hard liveability/safety logic; REVIEW for judgement; INFO for preferences.

| # | Check | Method on plan.json | Status |
|---|---|---|---|
| Q1 | Floor tiles exactly (no gaps/overlaps) inside the outline | grid rasterisation at 0.2 m (as used to verify section 8) | FAIL |
| Q2 | Every room reachable from the main door | graph of rooms joined by doors/openings; BFS | FAIL |
| Q3 | Bedroom not reached only via another bedroom; bath reachable without crossing a bedroom for at least one bath per floor | graph paths | FAIL / REVIEW |
| Q4 | Every bedroom, living, dining, kitchen has a window on an external wall, or onto a `courtyard`/`verandah` | opening-on-external-edge test | FAIL (bedroom, kitchen), REVIEW (others) |
| Q5 | Cross-ventilation: openings on 2 or more different walls, or window + opening to a ventilated room | per room | REVIEW |
| Q6 | Window area >= 1/6 (configurable) of floor area for habitable rooms | sum window width x height | REVIEW |
| Q7 | Toilets/baths have a ventilator or window on an external wall or shaft | per toilet | FAIL |
| Q8 | No toilet door on a wall shared with dining, kitchen, living or pooja | door edge -> adjacent room types | FAIL (kitchen, dining, pooja), REVIEW (living) |
| Q9 | Kitchen adjoins dining; work area adjoins kitchen and has an external door | adjacency + openings | REVIEW / FAIL if no work area door |
| Q10 | Minimum sizes and widths per type (section 2 "minimum"), aspect ratio <= 2:1 for habitable rooms | rect dims minus wall thickness | FAIL below statutory (bath), REVIEW below practice minimum |
| Q11 | Stair fits: risers = round(height / 0.175); run and flight width fit the rect; arrives in circulation on both levels | geometry | FAIL |
| Q12 | Car porch >= 2.7 x 5.5 clear and touches a front-yard edge with gate access | geometry | REVIEW |
| Q13 | Sit-out exists and adjoins the room with the main door | adjacency | REVIEW |
| Q14 | Ground-floor bedroom + bath present | types by level | REVIEW |
| Q15 | Wet stacking: each upper bath overlaps a lower wet room or shares its wall; count shafts | overlap test | REVIEW if more than 2 shafts |
| Q16 | Upper walls supported: each upper-floor room edge lies over a lower wall line or a declared beam | edge matching | REVIEW |
| Q17 | Upper floor area <= ground floor; cantilevers <= 1.2 m | polygon compare | REVIEW |
| Q18 | Circulation share (lobby + passage + stair) <= about 15 % of built-up | area ratio | INFO / REVIEW above 20 % |
| Q19 | West exposure: total window width on west walls of bedrooms; flag unshaded | needs `north_angle_deg`, `shade_depth` | REVIEW |
| Q20 | Deep-plan check: any habitable room centroid more than 7.5 m from an external opening or court | distance | REVIEW |
| Q21 | Main-door sightline: ray from main door centre, 6 m, hits toilet door / bed / sink | ray cast | INFO |
| Q22 | Door clashes: two door swings overlap, door opens onto a stair flight | swing arcs | REVIEW |
| Q23 | Programme vs band: bedroom/bath counts and area against section 1; flag over-building (for example work area > 12 sq m, more than 2 kitchens) | lookup | INFO |
| Q24 | Vastu report (only if `brief.vastu` set): kitchen quadrant, master quadrant, pooja quadrant, toilets in SW/NE, stair turn, alignment within 15 degrees | quadrant of room centroid in building bbox | INFO |
| Q25 | Flood: if `site.flood_level_m` set, plinth above it or upper refuge + balcony present | compare | REVIEW |
| Q26 | Room-type sanity: `courtyard`/`terrace` excluded from built-up; `car_porch` excluded from FSI as parking | area logic | FAIL on mismatch |

Output a `03_design/quality_report.md` beside the compliance report, and make the planner fix FAILs before G2.

---

## 10. Sources

Titles are as shown by the site or search listing; all were read on 2026-11-20.

| # | Title | URL |
|---|---|---|
| S1 | Lush tropical haven built on just three cents of land in Kochi (Onmanorama) | https://www.onmanorama.com/news/kerala/2026/07/20/4-cent-green-tropical-house-kochi.html |
| S2 | Kerala 02 - architectural plan (Tata Steel Aashiyana) | https://aashiyana.tatasteel.com/in/ta/design-and-calculators/architectural-plans/all-plans/kerala/Kerala-02.html |
| S3 | Kerala 05 - architectural plan (Tata Steel Aashiyana) | https://aashiyana.tatasteel.com/in/ta/design-and-calculators/architectural-plans/all-plans/kerala/Kerala-05.html |
| S4 | Kerala 12 - architectural plan (Tata Steel Aashiyana) | https://aashiyana.tatasteel.com/in/ta/design-and-calculators/architectural-plans/all-plans/kerala/Kerala-12.html |
| S5 | Kerala 18 - architectural plan (Tata Steel Aashiyana) | https://aashiyana.tatasteel.com/in/ta/design-and-calculators/architectural-plans/all-plans/kerala/Kerala-18.html |
| S6 | Kerala 10 - architectural plan (Tata Steel Aashiyana) | https://aashiyana.tatasteel.com/in/ta/design-and-calculators/architectural-plans/all-plans/kerala/Kerala-10.html |
| S7 | 2500 sqft mix contemporary 4BHK Kerala house design (Kerala Home Design) | https://www.keralahousedesigns.com/2025/07/2500-sqft-mix-contemporary-4bhk-kerala-house-design.html?m=0 |
| S8 | 1500 sq ft contemporary Kerala house design, 3 bedroom (Kerala Home Design) | https://www.keralahousedesigns.com/2026/06/1500-sq-ft-contemporary-kerala-house-design-3-bedroom.html?m=0 |
| S9 | Floor plan and house architecture, 2025 sq ft (Kerala Home Design) | https://www.keralahousedesigns.com/2015/07/floor-plan-and-house-architecture.html?hl=en |
| S10 | 1148 sq ft budget house with 2 bedrooms (Kerala Home Design) | https://www.keralahousedesigns.com/2020/04/1148-sq-ft-budget-house-with-2-bedrooms.html |
| S11 | Modern Kerala house design 1750 sqft flat roof (Kerala Home Design) | https://www.keralahousedesigns.com/2026/05/modern-kerala-house-design-1750-sqft-flat-roof.html |
| S12 | 3 bedroom single floor home 1800 sq ft (Kerala Home Design) | https://keralahousedesigns.com/2017/01/3-bedroom-single-floor-home-1800-sq-ft.html |
| S13 | Varkala house on 3 cents, classy and space efficient (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2020/09/22/varkala-house-3-cents-classy-space-efficient.html |
| S14 | Lavish abode on 5-cent plot: how smart house design cracked space-crunch riddle (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2025/03/02/lavish-abode-on-5-cent-plot-smart-house-design-cracked-space-crunch-riddle.html |
| S15 | 4 bedroom colonial model double storied (Kerala Home Design) | https://www.keralahousedesigns.com/2021/05/4-bedroom-colonial-model-double-storied.html |
| S16 | Beautiful Kerala Home Plan and Elevation at 2497 Sq.Ft (Kerala House Planner) | https://keralahouseplanner.blogspot.com/2017/11/beautiful-kerala-home-plan-and_24.html |
| S17 | An elegant single-storey tropical modern home in Kottayam built on a budget of Rs 60 lakh (Onmanorama) | https://www.onmanorama.com/news/kerala/2026/07/20/single-floor-tropical-modern-house-kottayam.html |
| S18 | Tropical modern house in Kochi on a six-cent plot is masterclass in space planning (Onmanorama); also the Thrissur narrow-plot house | https://www.onmanorama.com/lifestyle/decor/2026/09/26/elegant-tropical-modern-home-ernakulam.html and https://onmanorama.com/lifestyle/decor/2019/05/19/unique-design-thorissur-house-narrow-plot-splendid.html |
| S19 | A Rs 4 lakh house as the best solution for low cost shelter (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2018/11/05/a-rs-4-lakh-house-as-the-best-solution-for-low-cost-shelter.html |
| S20 | Improving Housing for Urban Poor: Learnings from BLC Implementation in Kerala (Centre for Policy Research) - first 100k characters read | https://cprindia.org/wp-content/uploads/2021/12/Improving-Housing-for-Urban-Poor_Learnings-from-BLC-Implementation-in-Kerala.pdf |
| S21 | Kerala 07 - architectural plan (Tata Steel Aashiyana) | https://aashiyana.tatasteel.com/in/ta/design-and-calculators/architectural-plans/all-plans/kerala/Kerala-07.html |
| S22 | Small nalukettu house design: traditional charm in compact spaces (Coohom) | https://www.coohom.com/article/small-nalukettu-house-design-traditional-charm-in-compact-spaces |
| S23 | Modern naalukettu in Cherthala that sets new standards (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2019/11/22/modern-naalukettu-in-cherthala-that-sets-new-standards.html |
| S24 | Moderately budgeted house in Mayannoor with traditional features (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2020/10/06/moderately-budgeted-house-mayannoor-traditional-features.html |
| S25 | Kalamassery house in 6-cent rectangular plot exhibits smart planning and designing (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2024/05/19/kalamassery-house-6-cent-rectangular-plot-exhibits-smart-planning-designing.html |
| S26 | Beautiful two-storey Kollam house built on incredibly small plot (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2024/11/20/beautiful-two-storey-kollam-house-built-incredibly-small-plot.html |
| S27 | Luxury mansion on 3 cents: stunning abode in Sreekaryam (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2020/06/04/luxury-mansion-3-cents-stunning-abode-sreekaryam.html |
| S28 | Near-impossible home architecture in Thrissur that has overcome spatial constraints (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2025/03/04/near-impossible-home-architecture-thrissur-overcome-spatial-constraints.html |
| S28b | Thrikkakara house on small plot features simple designs, amazing facilities (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2023/07/04/thrikkakara-house-small-plot-features-simple-designs-amazing-facilities.html |
| S29 | Contemporary house in Neyyattinkara with twin facades (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2021/07/21/contemporary-house-neyyatinkara-twin-facades.html |
| S30 | Inside a gorgeous 4300 sq ft Kerala home that blends traditional charm with tropical modernism (Onmanorama) | https://www.onmanorama.com/news/kerala/2026/07/15/traditional-modern-home-chettikulangara.html |
| S31 | House built for elderly parents marked by easy access, maintenance (Onmanorama) | https://onmanorama.com/lifestyle/decor/2025/03/24/house-built-elderly-parents-marked-easy-access-maintenance-video.html |
| S32 | Constructing for kids in Kerala, choosing between single and double-storey buildings (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2024/09/14/constructing-for-kids-kerala-choosing-between-single-double-storey-buildings.html |
| S33 | 10 mistakes people make while constructing a house (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2019/03/21/10-mistakes-whileconstructing-house.html |
| S34 | Spending unwisely on features in house construction can backfire later (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2024/01/29/spending-unwisely-features-house-construction-backfire-later.html |
| S35 | Spice kitchen design guide for modern homes (Kerala Home Design) | https://www.keralahousedesigns.com/2026/04/spice-kitchen-design-guide-modern-homes.html |
| S36 | Best size for bedroom, kitchen, living, dining in Kerala vastu: 5 ideas (Coohom) | https://www.coohom.com/in/article/best-size-for-bedroom-kitchen-living-dining-in-kerala-vastu-5-ideas |
| S37 | Normal Room Size in Kerala: Ideal Dimensions for Your Dream Home (aggregated blog page; low authority) | https://storage.googleapis.com/tzpparmjzxixsblog/normal-room-size-in-kerala.html |
| S38 | Kerala Municipality Building Rules 2019 with 2020 amendment (LSGD building permit portal) - first 100k characters read | https://buildingpermit.lsgkerala.gov.in/Content/Rules/2019_kmbr.pdf |
| S39 | 5 Kerala wash basin designs for dining rooms (Coohom) | https://www.coohom.com/in/article/5-kerala-wash-basin-designs-for-dining-rooms |
| S40 | KMBR chapter 6 - parts of buildings (older rules text on lsgkerala.gov.in; version not stated) | https://lsgkerala.gov.in/htm/kmbr/kmbr_chapter6.html |
| S41 | Nalukettu (Wikipedia) | https://en.wikipedia.org/wiki/N%C4%81lukettu |
| S42 | Nalukettu house (Brick & Bolt construction guide) | https://www.bricknbolt.com/blogs-and-articles/construction-guide/nalukettu-house |
| S43 | West facing house design, India (Studio Matrx guide) | https://www.studiomatrx.org/guides/west-facing-house-design-india |
| S44 | Site orientation explained, India (Studio Matrx guide) | https://www.studiomatrx.org/guides/site-orientation-explained-india |
| S45 | What can we learn from our traditional architecture in Kerala (Benny Kuriakose) | https://www.bennykuriakose.com/amp/what-can-we-learn-from-our-traditional-architecture-in-kerala |
| S46 | Building a house: vastu rules (Onmanorama, astrology section) | https://www.onmanorama.com/lifestyle/astro/2019/04/14/building-house-vastu-rules0.html |
| S47 | Vastu and architectural secrets behind Kerala house design (JK Cement blog) | https://www.jkcement.com/blog/vastu/kerala-house-design-vastu-principles/ |
| S48 | Kerala vastu page (SubhaVaastu) | https://www.subhavaastu.com/kerala.html |
| S49 | Why 'kannimoola' is considered auspicious for homes in Kerala (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2024/09/29/why-kannimoola-considered-auspicious-homes-kerala.amp.html |
| S50 | 30x50 south-facing 3BHK vastu plan (Studio Matrx) | https://www.studiomatrx.org/house-plans/vastu-plans/30x50-south-3bhk |
| S51 | Small plot area hurdle to realising your dream home? Need not worry (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2024/10/12/small-plot-area-hurdle-realising-dream-home-need-worry.amp.html |
| S52 | Kerala traditional roof guide, India (Studio Matrx) | https://www.studiomatrx.org/guides/kerala-traditional-roof-guide-india |
| S53 | Laurie Baker's house, "The Hamlet" (SlideShare deck) | https://www.slideshare.net/slideshow/hamlet-48886864/48886864 |
| S54 | Avoiding Kerala home design mistakes: tips (Kerala Home Design) | https://www.keralahousedesigns.com/2023/09/avoiding-kerala-home-design-mistakes-tips.html |
| S55 | Kerala kitchen work area design with grills: 5 smart ideas (Coohom) | https://www.coohom.com/in/article/kerala-kitchen-work-area-design-with-grills-5-smart-ideas |
| S56 | Constructing flood resistant houses in Kerala (Benny Kuriakose) | https://www.bennykuriakose.com/post/constructing-flood-resistant-houses-in-kerala |
| S57 | Standard door and window sizes in India: schedule (Houseyog) | https://www.houseyog.com/blog/standard-door-window-sizes-india-schedule/ |
| S58 | Dog-legged staircase: design, plan, dimensions (JK Cement blog) | https://www.jkcement.com/blog/home-design/dog-legged-staircase/ |
| S59 | Staircases, fire escape staircases and ramps as per KMBR 2019 (The Civil MCQ Hub; secondary summary) | https://thecivilmcqhub.blogspot.com/2020/12/staircases-and-fire-escape-staircases.html |
| S60 | Optimal door sizes in Kerala (aggregated blog page; low authority) | https://storage.googleapis.com/oxgdldpveywtketwdfyhablog/door-size-in-kerala.html |
| S61 | Avoid these mistakes while building a house in Kerala (Onmanorama) | https://www.onmanorama.com/lifestyle/decor/2021/12/30/avoid-mistakes-building-house-kerala-home-architecture-building-design.html |
| S62 | 3 cent plot house designs, Kerala (Kerala Home Design) | https://www.keralahousedesigns.com/2025/07/3-cent-plot-house-designs-kerala.html?hl=en |
| S63 | Modern Kerala house plan - nalukettu (Ongrid Design) | https://ongrid.design/products/modern-kerala-house-plan-nalukettu |
| S64 | Kerala style house design, east facing home plan with elevation (House Plans Daily) - generic east-facing plan with room sizes in feet; not specifically Kerala practice | https://www.houseplansdaily.com/kerala-style-house-design-east-facing-home-plan-with-elevation |

**Read but not usable / gaps**

- Kolo app posts (login wall), Issuu dissertation, Structurae record of the Dili/Naseer/Varghese passive-cooling
  papers (bibliographic only), Housing.com LIFE Mission explainer (no plan data), HouseGyan top-10 list and the
  House Plans Daily category page (no dimensions in text), Onmanorama sloping-roof article (body not returned).
- English Wikipedia "Architecture of Kerala" could not be fetched.
- **Not found in text form:** official LIFE Mission type plans with room dimensions; COSTFORD/Nirmithi plan sets;
  measured Laurie Baker house plans; published roof pitch and stair figures specific to Kerala houses; the KMBR 2019
  stair/room-size clauses for single-family houses. These are the main [U] items - worth a targeted follow-up with the
  gazette PDF and the LIFE Mission portal.
- Source [S62] gives only area ranges for twelve 3-cent designs (about 700-1,200 sq ft, mostly two-storey) and was
  used as a cross-check for archetype A2. [S63] suggests 4,000-5,000 sq ft of plot for a 2,500-3,000 sq ft
  single-floor courtyard plan, used as a cross-check for A6.
