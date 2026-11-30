"""Preliminary electrical, plumbing and HVAC layouts + schedules from plan.json.
Rule-of-thumb sizing for early coordination and costing. A licensed engineer must design and sign."""
from __future__ import annotations
import math
from shapely.geometry import Point, LineString
from . import plan as P
from .svg import draw_level

# lights, fans, 6A sockets, 16A sockets, AC point, exhaust, geyser
ELEC = {
    "living": (4, 2, 6, 1, 1, 0, 0), "dining": (2, 1, 3, 1, 0, 0, 0), "family": (3, 1, 4, 1, 1, 0, 0),
    "kitchen": (3, 0, 4, 4, 0, 1, 0), "work_area": (1, 0, 2, 2, 0, 0, 0), "bedroom": (2, 1, 4, 1, 1, 0, 0),
    "master_bedroom": (3, 1, 5, 1, 1, 0, 0), "toilet": (1, 0, 1, 0, 0, 1, 1), "bath": (1, 0, 1, 0, 0, 1, 1),
    "office": (2, 1, 5, 1, 1, 0, 0), "pooja": (1, 0, 1, 0, 0, 0, 0), "hall": (2, 1, 1, 0, 0, 0, 0),
    "lobby": (2, 1, 1, 0, 0, 0, 0), "stair": (2, 0, 0, 0, 0, 0, 0), "sitout": (2, 1, 1, 0, 0, 0, 0),
    "porch": (2, 0, 1, 1, 0, 0, 0), "balcony": (1, 0, 1, 0, 0, 0, 0), "terrace": (2, 0, 1, 0, 0, 0, 0),
    "store": (1, 0, 1, 0, 0, 0, 0), "utility": (1, 0, 1, 2, 0, 0, 0), "laundry": (1, 0, 1, 2, 0, 0, 0),
    "dressing": (1, 0, 1, 0, 0, 0, 0),
}
WATT = {"light": 15, "fan": 60, "s6": 60, "s16": 500, "ac": 1500, "exhaust": 40, "geyser": 2000, "ev": 3300, "pump": 750}
FIX = {"toilet": ["wc", "basin", "shower", "floor_trap"], "bath": ["wc", "basin", "shower", "floor_trap"],
       "kitchen": ["sink"], "work_area": ["sink", "washing_machine"], "utility": ["washing_machine", "tap"],
       "laundry": ["washing_machine", "tap"]}
AC_TYPES = {"bedroom", "master_bedroom", "living", "office", "family"}


def _bounds(r):
    return P.room_poly(r).bounds


def _inset(r, pt, d=0.12):
    c = P.room_poly(r).centroid
    L = math.dist(pt, (c.x, c.y)) or 1
    return [round(pt[0] + (c.x - pt[0]) / L * d, 3), round(pt[1] + (c.y - pt[1]) / L * d, 3)]


def _perimeter_pts(r, n, phase=0.5):
    ring = P.room_poly(r).exterior
    return [_inset(r, ring.interpolate(((i + phase) / n) % 1.0, normalized=True).coords[0]) for i in range(n)]


def _grid(r, n):
    x0, y0, x1, y1 = _bounds(r)
    w, d = x1 - x0, y1 - y0
    rows = 2 if n >= 4 else 1
    cols = math.ceil(n / rows)
    pts = []
    for i in range(n):
        cx, cy = (i % cols + 0.5) / cols, (i // cols + 0.5) / rows
        pts.append([round(x0 + (cx if w >= d else cy) * w, 3), round(y0 + (cy if w >= d else cx) * d, 3)])
    return pts


def _ext_wall(r, walls, prefer=("N", "S", "E", "W")):
    ws = [w for w in P.room_walls(r, walls) if w["kind"] == "ext"]
    if not ws:
        return None
    return sorted(ws, key=lambda w: (prefer.index(w["facing"]) if w["facing"] in prefer else 9, -w["len"]))[0]


def _wall_pt(w, frac):
    return [w["a"][0] + (w["b"][0] - w["a"][0]) * frac, w["a"][1] + (w["b"][1] - w["a"][1]) * frac]


def build(plan, walls, openings):
    pts, lines, notes = [], [], []
    wmap = {w["id"]: w for w in walls}
    occupants = plan["project"].get("occupants", 5)
    top = P.levels(plan)[-1]
    elec_rows, hvac_rows, fixtures = [], [], []
    ac_rooms = plan.get("services", {}).get("ac_rooms")

    def add(sys, typ, r, at, z=0.3, **kw):
        pts.append({"sys": sys, "type": typ, "level": r["level"], "room": r["id"], "at": [round(at[0], 3), round(at[1], 3)], "z": z, **kw})

    for r in plan["rooms"]:
        t = "bedroom" if r["type"] not in ELEC and "bed" in r["type"] else r["type"]
        spec = list(ELEC.get(t, (1, 0, 1, 0, 0, 0, 0)))
        area = P.room_poly(r).area
        if area > 20 and spec[0] < 6:
            spec[0] += 2
        nl, nf, n6, n16, nac, nex, ngy = spec
        if ac_rooms is not None:
            nac = 1 if r["id"] in ac_rooms else 0
        for p in _grid(r, nl):
            add("E", "light", r, p, z=2.9)
        cx, cy = P.room_poly(r).centroid.coords[0]
        for i in range(nf):
            x0, y0, x1, y1 = _bounds(r)
            f = (i + 1) / (nf + 1)
            add("E", "fan", r, (x0 + (x1 - x0) * f, cy) if (x1 - x0) >= (y1 - y0) else (cx, y0 + (y1 - y0) * f), z=2.7)
        for p in _perimeter_pts(r, n6, 0.5):
            add("E", "s6", r, p, z=0.3)
        for p in _perimeter_pts(r, n16, 0.15):
            add("E", "s16", r, p, z=1.1 if t in ("kitchen", "work_area") else 0.3)
        doors = [o for o in openings if o["type"] == "door" and wmap[o["wall"]] in P.room_walls(r, walls)]
        if doors:
            o = doors[0]
            w = wmap[o["wall"]]
            f = min(max((o["offset"] + o["width"] / 2 + 0.25) / w["len"], 0.05), 0.95)
            add("E", "switchboard", r, _inset(r, _wall_pt(w, f)), z=1.2)
        ew = _ext_wall(r, walls)
        # HVAC
        if nac:
            windows = [o for o in openings if o["type"] == "window" and wmap[o["wall"]] in P.room_walls(r, walls)]
            glaz_w = sum(o["width"] * o["height"] for o in windows if wmap[o["wall"]].get("facing") in ("W", "S"))
            glaz_o = sum(o["width"] * o["height"] for o in windows) - glaz_w
            ppl = 2 if "bed" in t else 4
            q = area * 110 + glaz_w * 250 + glaz_o * 120 + ppl * 120 + (area * 35 if r["level"] == top["id"] else 0)
            tr = q / 3517
            size = next(s for s in (0.8, 1.0, 1.5, 2.0, 2.5, 3.0) if s >= tr * 1.05 or s == 3.0)
            hvac_rows.append({"room": r["name"], "level": r["level"], "area": round(area, 1), "load_w": round(q), "tr_calc": round(tr, 2),
                              "unit_tr": size, "note": "top floor roof gain included" if r["level"] == top["id"] else ""})
            if ew:
                at = _wall_pt(ew, 0.5)
                add("H", "ac_indoor", r, _inset(r, at, 0.2), z=2.3, tr=size)
                add("H", "ac_outdoor", r, (at[0] + ew["normal"][0] * 0.45, at[1] + ew["normal"][1] * 0.45), z=0.6 if r["level"] == P.levels(plan)[0]["id"] else 0.3, tr=size)
                add("E", "ac_point", r, _inset(r, _wall_pt(ew, 0.42), 0.12), z=2.2)
            else:
                notes.append(f"HVAC: {r['name']} has no external wall - route refrigerant/drain through a shaft or use a ducted unit.")
        if nex:
            if ew:
                add("H", "exhaust", r, _inset(r, _wall_pt(ew, 0.8), 0.1), z=2.3)
            else:
                notes.append(f"HVAC: {r['name']} has no external wall - provide ducted exhaust to a shaft (no window ventilation).")
        if ngy and ew:
            add("E", "geyser", r, _inset(r, _wall_pt(ew, 0.15), 0.12), z=2.1)
        elec_rows.append({"room": r["name"], "level": r["level"], "light": nl, "fan": nf, "s6": n6, "s16": n16, "ac": nac, "exhaust": nex, "geyser": ngy})
        # plumbing
        fx = FIX.get(t, [])
        if fx:
            w = ew or (P.room_walls(r, walls) or [None])[0]
            for i, f in enumerate(x for x in fx if x != "floor_trap"):
                at = _inset(r, _wall_pt(w, (i + 1) / (len(fx) + 0.5)), 0.3) if w else [cx, cy]
                add("P", f, r, at, z=0.4)
                fixtures.append({"room": r["name"], "level": r["level"], "fixture": f})
            if "floor_trap" in fx:
                add("P", "floor_trap", r, (cx, cy), z=0.0)
            if ew:
                st = _wall_pt(ew, 0.25)
                add("P", "stack", r, (st[0] + ew["normal"][0] * 0.2, st[1] + ew["normal"][1] * 0.2), z=0.0,
                    kind="soil" if "wc" in fx else "waste")
    # distribution board + EV + pump
    gf = P.levels(plan)[0]["id"]
    entry = next((r for r in plan["rooms"] if r["level"] == gf and r["type"] in ("hall", "lobby", "living")), plan["rooms"][0])
    add("E", "db", entry, _perimeter_pts(entry, 8, 0.2)[0], z=1.5, label="MDB")
    for l in P.levels(plan)[1:]:
        rr = next((r for r in plan["rooms"] if r["level"] == l["id"] and r["type"] in ("lobby", "hall", "family")), None)
        if rr:
            add("E", "db", rr, _perimeter_pts(rr, 8, 0.2)[0], z=1.5, label=f"SDB-{l['id']}")
    porch = next((r for r in plan["rooms"] if r["type"] in P.PARKING_TYPES), None)
    if porch:
        add("E", "ev", porch, _perimeter_pts(porch, 4, 0.1)[0], z=1.0)

    # ---------- electrical load ----------
    cnt = {k: sum(e[k] for e in elec_rows) for k in ("light", "fan", "s6", "s16", "ac", "exhaust", "geyser")}
    cnt["ev"] = 1 if porch else 0
    cnt["pump"] = 1
    connected = sum(cnt[k] * WATT[k] for k in cnt)
    demand = (cnt["light"] * 15 + cnt["fan"] * 60) * 0.8 + cnt["s6"] * 60 * 0.4 + cnt["s16"] * 500 * 0.5 + \
        cnt["ac"] * 1500 * 0.7 + cnt["geyser"] * 2000 * 0.4 + cnt["ev"] * 3300 + 750 * 0.5 + cnt["exhaust"] * 40
    three = connected > 5000
    circuits = []
    ph = "RYB"

    def circ(desc, n, w, mcb, wire):
        circuits.append({"no": len(circuits) + 1, "phase": ph[len(circuits) % 3] if three else "R", "description": desc,
                         "points": n, "load_w": w, "mcb": mcb, "wire": wire})

    for l in P.levels(plan):
        rows = [e for e in elec_rows if e["level"] == l["id"]]
        lp = sum(e["light"] + e["fan"] + e["exhaust"] for e in rows)
        lw = sum(e["light"] * 15 + e["fan"] * 60 + e["exhaust"] * 40 for e in rows)
        for i in range(max(1, math.ceil(lp / 10))):
            circ(f"{l['id']} lighting & fans {i + 1}", math.ceil(lp / max(1, math.ceil(lp / 10))), round(lw / max(1, math.ceil(lp / 10))), "6 A SP", "1.5 sq mm Cu")
        s6 = sum(e["s6"] for e in rows)
        for i in range(max(1, math.ceil(s6 / 8))):
            circ(f"{l['id']} 6 A sockets {i + 1}", math.ceil(s6 / max(1, math.ceil(s6 / 8))), 480, "10 A SP", "2.5 sq mm Cu")
        s16 = sum(e["s16"] for e in rows)
        for i in range(math.ceil(s16 / 2)):
            circ(f"{l['id']} 16 A power {i + 1}", min(2, s16 - 2 * i), 1000, "16 A SP", "2.5 sq mm Cu")
        for e in rows:
            if e["ac"]:
                circ(f"{l['id']} AC - {e['room']}", 1, 1500, "20 A SP (C-curve)", "4 sq mm Cu")
            if e["geyser"]:
                circ(f"{l['id']} geyser - {e['room']}", 1, 2000, "16 A DP", "2.5 sq mm Cu")
    if porch:
        circ("EV charging point (provision)", 1, 3300, "20 A DP + Type A/B RCD", "4 sq mm Cu")
    circ("Water pump", 1, 750, "10 A + starter", "2.5 sq mm Cu")
    elec = {"counts": cnt, "connected_load_kw": round(connected / 1000, 2), "max_demand_kw": round(demand / 1000, 2),
            "supply": "LT three-phase 4-wire, 415 V" if three else "LT single-phase 230 V",
            "incomer": "40 A 4P MCB + 40 A 4P 100 mA RCCB (S-type) at meter board; 30 mA RCCBs on socket/wet/outdoor groups" if three
            else "32 A DP MCB + 40 A DP 30 mA RCCB",
            "service_cable": "4-core 10 sq mm Cu armoured (confirm with KSEB section office)" if three else "2-core 6 sq mm Cu armoured",
            "earthing": "2 nos. pipe/plate earth pits to IS 3043, interconnected; separate earth for lightning arrestor if provided",
            "phases": {p: sum(c["load_w"] for c in circuits if c["phase"] == p) for p in (ph if three else "R")},
            "circuits": circuits, "rooms": elec_rows,
            "assumptions": ["Connected load above 5 kW taken as three-phase service - confirm with KSEB Supply Code and the section office.",
                            "Wiring to IS 732 and NBC 2016 Part 8; FRLS PVC copper in concealed PVC conduit; modular switches.",
                            "Demand factors are domestic rules of thumb."]}

    # ---------- plumbing ----------
    daily = occupants * 135
    oht = math.ceil(daily / 500) * 500
    sump = math.ceil(daily * 1.5 / 500) * 500
    sept = next(s for s in ((5, 1.5, 0.75, 1.05), (10, 2.0, 0.9, 1.4), (15, 2.0, 0.9, 2.0), (20, 2.3, 1.1, 1.8), (50, 4.0, 1.4, 2.0)) if occupants <= s[0])
    ntoil = sum(1 for r in plan["rooms"] if r["type"] in P.TOILET_TYPES)
    plumb = {"occupants": occupants, "demand_lpd": daily, "oht_litres": oht, "sump_litres": sump,
             "pump": "0.5 HP monoblock, head to be checked against OHT height" if top["elevation"] < 5 else "1 HP monoblock/submersible",
             "septic_tank": {"users": sept[0], "L": sept[1], "B": sept[2], "liquid_depth": sept[3], "note": "IS 2470 (Part 1) table size for 2-yearly cleaning - verify"},
             "soak_pit": "1.2-1.5 m dia x 2.0 m deep, honeycomb brick; do a percolation test - laterite / high water table sites may need a dispersion trench or a bio-digester",
             "hot_water": f"Solar water heater about {max(100, 25 * occupants)} L on terrace; geyser points as back-up",
             "pipes": {"rising_main": "25 mm CPVC/PPR", "down_take": "32 mm CPVC to 25 mm branches", "fixture_branch": "15-20 mm CPVC",
                       "soil": "110 mm uPVC SWR (6 kg/sq cm)", "waste": "75 mm uPVC SWR", "vent": "50-75 mm, carried 0.6 m above roof", "rain": "110 mm uPVC downpipes, 1 per 40 sq m roof"},
             "fixtures": fixtures, "toilets": ntoil,
             "assumptions": ["135 lpcd per IS 1172.", "Two-pipe system; kitchen waste through a grease trap / gully trap before the soak pit.",
                             "Keep septic tank / soak pit and well apart as per the KMBR check; KWA connection details per local KWA office."]}
    feats = {f["type"]: f for f in plan["site"].get("features", [])}
    oht_at = feats.get("oht", {}).get("at")
    if not oht_at:
        tr_ = next((r for r in plan["rooms"] if r["level"] == top["id"] and r["type"] in P.TOILET_TYPES), plan["rooms"][-1])
        oht_at = list(P.room_poly(tr_).centroid.coords[0])
    pts.append({"sys": "P", "type": "oht", "level": top["id"], "room": None, "at": [round(v, 3) for v in oht_at], "z": top["height"] + 1.0, "litres": oht})
    for p in [p for p in pts if p["sys"] == "P" and p["type"] == "stack"]:
        tgt = feats.get("septic_tank" if p.get("kind") == "soil" else "soak_pit", feats.get("septic_tank"))
        if tgt:
            lines.append({"sys": "P", "kind": p.get("kind"), "level": gf, "pts": [p["at"], [p["at"][0], tgt["at"][1]], tgt["at"]]})
    for r in plan["rooms"]:
        if FIX.get(r["type"]):
            c = P.room_poly(r).centroid
            lines.append({"sys": "P", "kind": "supply", "level": r["level"], "pts": [oht_at, [oht_at[0], round(c.y, 3)], [round(c.x, 3), round(c.y, 3)]]})

    # ---------- ventilation check ----------
    vent = []
    for r in plan["rooms"]:
        if P.enclosure(r) != "walled" or r["type"] in ("stair", "store", "dressing", "hall", "lobby", "pooja", "laundry"):
            continue
        ws = P.room_walls(r, walls)
        win = [o for o in openings if o["type"] in ("window", "ventilator") and wmap[o["wall"]] in ws]
        area = P.room_poly(r).area
        wa = sum(o["width"] * o["height"] for o in win)
        faces = {wmap[o["wall"]].get("facing") for o in win}
        vent.append({"room": r["name"], "level": r["level"], "floor_area": round(area, 1), "window_area": round(wa, 2),
                     "ratio_pct": round(100 * wa / area, 1), "ok": wa >= area / 6 or r["type"] in P.TOILET_TYPES and wa > 0,
                     "cross_ventilation": len(faces) >= 2})
    hvac = {"rooms": hvac_rows, "total_tr": round(sum(h["unit_tr"] for h in hvac_rows), 1), "ventilation": vent,
            "assumptions": ["Cooling load by area method tuned for Kerala warm-humid climate (about 110 W per sq m + glazing, people and roof gains). Replace with an ISHRAE heat-load calculation before purchase.",
                            "Window area target 1/6 of floor area for warm-humid climate (NBC 2016 Part 8 guidance) - check the exact clause.",
                            "Inverter split units, 5-star (BEE); outdoor units on shaded external walls with service access; condensate to nearest floor trap or rain pipe.",
                            "Toilets: 150 mm exhaust fan (about 10 air changes/h). Kitchen: chimney hood ducted outside plus one exhaust fan."]}
    return {"points": pts, "lines": lines, "notes": notes, "electrical": elec, "plumbing": plumb, "hvac": hvac}


STYLE = {"light": ("circle", "#e0a400"), "fan": ("ring", "#e0a400"), "s6": ("tri", "#c62828"), "s16": ("tri", "#6a1b9a"),
         "switchboard": ("square", "#111"), "db": ("square", "#c62828"), "ac_point": ("tri", "#0277bd"), "geyser": ("square", "#ef6c00"),
         "ev": ("square", "#2e7d32"), "wc": ("square", "#6d4c41"), "basin": ("ring", "#1565c0"), "shower": ("circle", "#1565c0"),
         "sink": ("square", "#1565c0"), "washing_machine": ("square", "#00838f"), "tap": ("circle", "#00838f"), "floor_trap": ("ring", "#6d4c41"),
         "stack": ("circle", "#6d4c41"), "oht": ("square", "#0097a7"), "ac_indoor": ("square", "#0277bd"), "ac_outdoor": ("ring", "#0277bd"),
         "exhaust": ("tri", "#2e7d32")}
LEGENDS = {
    "E": [("circle", "#e0a400", "Ceiling light (LED)"), ("ring", "#e0a400", "Ceiling fan"), ("tri", "#c62828", "6 A socket"),
          ("tri", "#6a1b9a", "16 A power socket"), ("tri", "#0277bd", "AC point 20 A"), ("square", "#ef6c00", "Geyser point"),
          ("square", "#111", "Switchboard"), ("square", "#c62828", "Distribution board"), ("square", "#2e7d32", "EV charging provision")],
    "P": [("square", "#6d4c41", "WC"), ("ring", "#1565c0", "Wash basin"), ("circle", "#1565c0", "Shower"), ("square", "#1565c0", "Sink"),
          ("square", "#00838f", "Washing machine point"), ("ring", "#6d4c41", "Floor trap"), ("circle", "#6d4c41", "Soil / waste stack"),
          ("square", "#0097a7", "Overhead tank"), ("line", "#1565c0", "Water supply (schematic)"), ("dash", "#6d4c41", "Drain to septic tank / soak pit (schematic)")],
    "H": [("square", "#0277bd", "Split AC indoor unit"), ("ring", "#0277bd", "Outdoor unit"), ("tri", "#2e7d32", "Exhaust fan")],
}
NAMES = {"E": "ELECTRICAL LAYOUT", "P": "PLUMBING & DRAINAGE LAYOUT", "H": "HVAC & VENTILATION LAYOUT"}


def draw(plan, walls, openings, mep, sysid, lid):
    lv = P.level(plan, lid)
    sh = draw_level(plan, walls, openings, lid, f"{NAMES[sysid]} - {lv['name'].upper()}", plan["project"]["name"] + " | preliminary, schematic routing",
                    legend=LEGENDS[sysid], light=True)
    for ln in mep["lines"]:
        if ln["sys"] == sysid and ln["level"] == lid:
            sup = ln["kind"] == "supply"
            sh.poly(ln["pts"], color="#1565c0" if sup else "#6d4c41", w=1.3, dash=None if sup else "6 4", close=False)
    for p in mep["points"]:
        if p["sys"] == sysid and p["level"] == lid:
            shape, col = STYLE.get(p["type"], ("circle", "#555"))
            lab = p.get("label") or (f"{p['tr']} TR" if p["type"] == "ac_indoor" else "")
            sh.sym(p["at"], shape, col, lab)
    return sh.render()


def _table(rows, cols):
    out = ["| " + " | ".join(h for h, _ in cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        out.append("| " + " | ".join(str(r.get(k, "")) for _, k in cols) + " |")
    return out


def reports(plan, mep):
    name = plan["project"]["name"]
    e, p, h = mep["electrical"], mep["plumbing"], mep["hvac"]
    E = [f"# Electrical design basis & schedules - {name}", "", "Preliminary - for coordination and costing. To be designed and signed by a licensed electrical engineer / supervisor.", "",
         f"- Connected load: **{e['connected_load_kw']} kW**; estimated maximum demand: **{e['max_demand_kw']} kW**",
         f"- Supply: **{e['supply']}**", f"- Incomer: {e['incomer']}", f"- Service cable: {e['service_cable']}", f"- Earthing: {e['earthing']}"]
    if len(e["phases"]) == 3:
        E.append("- Phase loading (W): " + ", ".join(f"{k} {v}" for k, v in e["phases"].items()))
    E += ["", "## Point schedule", ""] + _table(e["rooms"], [("Room", "room"), ("Level", "level"), ("Lights", "light"), ("Fans", "fan"), ("6 A", "s6"), ("16 A", "s16"), ("AC", "ac"), ("Exhaust", "exhaust"), ("Geyser", "geyser")])
    E += ["", "## Circuit / DB schedule", ""] + _table(e["circuits"], [("Ckt", "no"), ("Phase", "phase"), ("Description", "description"), ("Points", "points"), ("Load W", "load_w"), ("MCB", "mcb"), ("Wire", "wire")])
    E += ["", "## Assumptions", ""] + [f"- {a}" for a in e["assumptions"]]
    st = p["septic_tank"]
    Pm = [f"# Plumbing & drainage design basis - {name}", "", "Preliminary - to be designed and signed by a licensed plumbing/PHE engineer.", "",
          f"- Occupants: {p['occupants']}; daily demand: **{p['demand_lpd']} L/day**", f"- Overhead tank: **{p['oht_litres']} L**; sump: **{p['sump_litres']} L**; pump: {p['pump']}",
          f"- Septic tank: **{st['L']} x {st['B']} m, liquid depth {st['liquid_depth']} m** (up to {st['users']} users) - {st['note']}",
          f"- Soak pit: {p['soak_pit']}", f"- Hot water: {p['hot_water']}", "", "## Pipe sizes", ""] + [f"- {k.replace('_', ' ').title()}: {v}" for k, v in p["pipes"].items()]
    Pm += ["", "## Fixture schedule", ""] + _table(p["fixtures"], [("Room", "room"), ("Level", "level"), ("Fixture", "fixture")])
    Pm += ["", "## Assumptions", ""] + [f"- {a}" for a in p["assumptions"]]
    H = [f"# HVAC & ventilation design basis - {name}", "", "Preliminary - replace with an ISHRAE heat-load calculation before ordering equipment.", "",
         f"- Total installed cooling: **{h['total_tr']} TR** across {len(h['rooms'])} rooms", "", "## Cooling load", ""]
    H += _table(h["rooms"], [("Room", "room"), ("Level", "level"), ("Area sq m", "area"), ("Load W", "load_w"), ("TR calc", "tr_calc"), ("Unit TR", "unit_tr"), ("Note", "note")])
    H += ["", "## Natural ventilation check", ""] + _table([dict(v, ok="OK" if v["ok"] else "LOW", cross_ventilation="yes" if v["cross_ventilation"] else "no") for v in h["ventilation"]],
                                                          [("Room", "room"), ("Level", "level"), ("Floor sq m", "floor_area"), ("Window sq m", "window_area"), ("Window/floor %", "ratio_pct"), ("Target 16.7 %", "ok"), ("Cross-vent", "cross_ventilation")])
    H += ["", "## Assumptions", ""] + [f"- {a}" for a in h["assumptions"]]
    if mep["notes"]:
        H += ["", "## Coordination notes", ""] + [f"- {n}" for n in mep["notes"]]
    return {"electrical": "\n".join(E), "plumbing": "\n".join(Pm), "hvac": "\n".join(H)}
