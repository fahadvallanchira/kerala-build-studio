"""KMBR 2019 rules engine: buildable envelope (rules before design) and compliance check."""
from __future__ import annotations
import math
import yaml
from shapely.geometry import Polygon, LineString, Point
from shapely.geometry.polygon import orient
from . import ROOT
from . import plan as P

RULES_FILE = ROOT / "rules" / "kmbr_2019.yaml"


def load_rules():
    return yaml.safe_load(RULES_FILE.read_text())


def _ctx(plan, a=None):
    a = a or P.areas(plan)
    pr = plan["project"]
    return {"occ": pr.get("occupancy", "A1"), "units": pr.get("dwelling_units", 1),
            "plot": a["plot_area"], "bu": a["built_up"], "fa": a["floor_area"], "h": a["height"],
            "storeys": a["storeys"]}


def is_small_plot(rules, c):
    s = rules["small_plot"]
    return c["occ"] in s["occupancies"] and c["plot"] <= s["max_plot_area"] and c["bu"] <= s["max_built_up"]


def yard_row(rules, c):
    small = is_small_plot(rules, c)
    for row in rules["yards"]["rows"]:
        w = row["when"]
        if w.get("small_plot"):
            if small:
                return row
            continue
        if c["occ"] not in w.get("occupancy", []):
            continue
        if c["bu"] > w.get("max_built_up", 1e12) or c["bu"] <= w.get("min_built_up", -1):
            continue
        return row
    return None


def road_setback(rules, road):
    rs = rules["road_setback"]
    cls = (road.get("class") or "unnotified").lower()
    if cls in ("nh", "sh"):
        return rs[cls.upper()]
    if cls in ("district", "notified", "cul_de_sac", "lane"):
        return rs[cls]
    return rs["unnotified_6m_plus"] if road.get("width", 0) >= 6 else rs["unnotified_under_6m"]


def required_yards(plan, rules, c):
    row = yard_row(rules, c)
    if row is None:
        return None, []
    hi = rules["yards"]["height_increment"]
    add = 0.0
    if c["h"] > hi["above"]:
        add = hi["add_per_step"] * math.ceil((min(c["h"], 16.0) - hi["above"]) / hi["step"])
    out = []
    for e in P.plot_edges(plan):
        kind = e["kind"] if e["kind"] in ("front", "rear", "side") else "side"
        mn, av = row[kind]["min"] + add, row[kind]["avg"] + add
        rsb = None
        if e["road"]:
            rsb = road_setback(rules, e["road"])
            mn = max(mn, rsb)
            av = max(av, mn)
        out.append({"i": e["i"], "kind": kind, "min_req": round(mn, 2), "avg_req": round(av, 2),
                    "road_setback": rsb, "road": e["road"], "length": e["length"]})
    return row, out


def _inset(plot, edge_offsets):
    poly = orient(Polygon(plot), 1.0)
    pts = list(poly.exterior.coords)[:-1]
    # map original edge index -> offset by matching endpoints
    res = poly
    BIG = 1e4
    orig = [tuple(p) for p in plot]
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        d = 0.0
        for j in range(len(orig)):
            oa, ob = orig[j], orig[(j + 1) % len(orig)]
            if {tuple(map(float, a)), tuple(map(float, b))} == {tuple(map(float, oa)), tuple(map(float, ob))}:
                d = edge_offsets.get(j, 0.0)
        L = math.dist(a, b)
        tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -ty, tx  # inward for CCW
        half = Polygon([(a[0] + nx * d - tx * BIG, a[1] + ny * d - ty * BIG),
                        (b[0] + nx * d + tx * BIG, b[1] + ny * d + ty * BIG),
                        (b[0] + nx * (d + BIG) + tx * BIG, b[1] + ny * (d + BIG) + ty * BIG),
                        (a[0] + nx * (d + BIG) - tx * BIG, a[1] + ny * (d + BIG) - ty * BIG)])
        res = res.intersection(half)
    return res


def envelope(plan, rules=None):
    """Rules-before-design: what the plot allows before a single wall is drawn."""
    rules = rules or load_rules()
    pr = plan["project"]
    plot = P.plot_poly(plan).area
    c = {"occ": pr.get("occupancy", "A1"), "units": pr.get("dwelling_units", 1), "plot": plot,
         "bu": pr.get("target_built_up", 0) or 0, "fa": 0, "h": pr.get("target_height", 7.5), "storeys": 2}
    row, req = required_yards(plan, rules, c)
    env_avg = _inset(plan["site"]["plot"], {r["i"]: r["avg_req"] for r in req})
    env_min = _inset(plan["site"]["plot"], {r["i"]: r["min_req"] for r in req})
    cf = rules["coverage_fsi"]["rows"][c["occ"]]
    front = next((r for r in req if r["kind"] == "front" and r["road"]), None)
    hcap = None
    if front:
        hcap = round(2 * (front["road"]["width"] + front["avg_req"]), 2)
    max_cov = plot * cf["coverage"] / 100
    gf_cap = min(max_cov, env_avg.area)
    lr = rules["low_risk"].get(c["occ"])
    return {
        "ruleset": rules["meta"]["ruleset"], "as_amended_to": rules["meta"]["as_amended_to"],
        "occupancy": c["occ"], "plot_area": round(plot, 2), "plot_cents": round(plot / 40.4686, 2),
        "small_plot": is_small_plot(rules, c), "yard_row": row["id"] if row else None, "yards_required": req,
        "envelope_avg": [list(map(lambda v: round(v, 3), p)) for p in list(env_avg.exterior.coords)[:-1]] if not env_avg.is_empty else [],
        "envelope_avg_area": round(env_avg.area, 2), "envelope_min_area": round(env_min.area, 2),
        "max_coverage_pct": cf["coverage"], "max_coverage_area": round(max_cov, 2),
        "max_ground_floor_area": round(gf_cap, 2),
        "fsi_base": cf["fsi"], "fsi_with_fee": cf["fsi_fee"],
        "max_floor_area_base_fsi": round(plot * cf["fsi"], 2),
        "height_cap_rule24": hcap, "height_exempt": rules["height"]["exempt"],
        "self_certified_limit": lr,
        "practical_two_storey_built_up": round(2 * gf_cap, 1),
        "notes": [
            "Design inside the dashed envelope; the average yard may be met with a stepped face, the minimum may not be crossed anywhere.",
            "One side or rear yard may reduce by up to 0.5 m only where that wall has no opening (Rule 26).",
            "At least 50 % of open space must stay unpaved / permeable (Rule 26).",
            "Low-risk (self-certified) route is available only inside the limit shown; exceeding it means a regular permit.",
        ],
    }


def measure_yards(plan):
    fp = P.footprint(plan)
    plot = orient(P.plot_poly(plan), 1.0)
    cen = plot.centroid
    out = []
    for e in P.plot_edges(plan):
        a, b = e["a"], e["b"]
        L = e["length"]
        tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -ty, tx
        if (cen.x - a[0]) * nx + (cen.y - a[1]) * ny < 0:
            nx, ny = -nx, -ny
        ds = []
        for k in range(1, 80):
            p = (a[0] + tx * L * k / 80, a[1] + ty * L * k / 80)
            hit = LineString([p, (p[0] + nx * 200, p[1] + ny * 200)]).intersection(fp)
            if not hit.is_empty:
                ds.append(Point(p).distance(hit))
        out.append({"i": e["i"], "kind": e["kind"], "min": round(fp.distance(LineString([a, b])), 3) if not fp.is_empty else None,
                    "avg": round(sum(ds) / len(ds), 3) if ds else None})
    return out


def _step(table, x):
    for lim, val in table:
        if x <= lim:
            return val
    return table[-1][1]


def check(plan, rules=None, landscape=None):
    rules = rules or load_rules()
    a = P.areas(plan)
    c = _ctx(plan, a)
    pr, site = plan["project"], plan["site"]
    flags = site.get("flags", {})
    R = []

    def add(cid, rule, item, required, provided, ok, note="", conf="medium"):
        status = ok if isinstance(ok, str) else ("PASS" if ok else "FAIL")
        R.append({"id": cid, "rule": rule, "item": item, "required": required, "provided": provided,
                  "status": status, "note": note, "conf": conf})

    lsg = pr.get("location", {}).get("lsg_type", "municipality")
    add("JUR", "R.1(2)", "Applicable rule set", "KMBR 2019 for Municipality / Corporation; KPBR 2019 for Grama Panchayat",
        lsg, "INFO" if lsg in rules["meta"]["applies_to"] else "REVIEW",
        "" if lsg in rules["meta"]["applies_to"] else "Panchayat area: values below are KMBR. Re-check every item against KPBR 2019 (rules/kpbr_2019_notes.md).", "high")

    small = is_small_plot(rules, c)
    cf = rules["coverage_fsi"]["rows"].get(c["occ"])
    cc = rules["coverage_fsi"]["conf"]
    add("COV", "R.27 T.6", "Coverage", f"<= {cf['coverage']} %", f"{a['coverage_pct']} %", a["coverage_pct"] <= cf["coverage"],
        f"{a['coverage_area']} of {a['plot_area']} sq m", cc)
    fsi_ok = a["fsi"] <= cf["fsi"]
    note = f"Floor area {a['floor_area']} sq m (parking excluded, verandah/sit-out at 50 %)"
    if not fsi_ok and a["fsi"] <= cf["fsi_fee"]:
        extra = (a["fsi"] - cf["fsi"]) * a["plot_area"]
        note += f"; exceeds base FSI - additional fee approx Rs {extra * rules['coverage_fsi']['additional_fsi_fee_per_sqm']:,.0f}"
    add("FSI", "R.27 T.6", "Floor space index", f"<= {cf['fsi']} (up to {cf['fsi_fee']} with fee)", a["fsi"],
        "PASS" if fsi_ok else ("REVIEW" if a["fsi"] <= cf["fsi_fee"] else "FAIL"), note, cc)

    row, req = required_yards(plan, rules, c)
    got = {y["i"]: y for y in measure_yards(plan)}
    yc = rules["yards"]["conf"]
    for r in req:
        g = got[r["i"]]
        nm = f"{r['kind'].title()} yard (edge {r['i']})"
        add(f"YARD{r['i']}-MIN", "R.26 T.4" + (" / R.23 T.3" if r["road_setback"] else ""), f"{nm} - minimum",
            f">= {r['min_req']:.2f} m", f"{g['min']:.2f} m", g["min"] + 1e-6 >= r["min_req"],
            f"Table row {row['id']}" + ("; small-plot relaxation applied" if small else ""), yc)
        if g["avg"] is not None:
            add(f"YARD{r['i']}-AVG", "R.26 T.4", f"{nm} - average", f">= {r['avg_req']:.2f} m", f"{g['avg']:.2f} m",
                g["avg"] + 1e-6 >= r["avg_req"], "Average = mean depth over the building frontage on this side", yc)

    front = next((r for r in req if r["kind"] == "front" and r["road"]), None)
    hx = rules["height"]["exempt"]
    if front:
        cap = 2 * (front["road"]["width"] + got[front["i"]]["min"])
        exempt = c["occ"] == hx["occupancy"] and c["units"] <= hx["max_units"] and c["h"] <= hx["max_height"]
        add("HGT", "R.24", "Building height vs street", f"<= {cap:.2f} m = 2 x (street {front['road']['width']} + yard {got[front['i']]['min']:.2f})",
            f"{c['h']} m", True if exempt else c["h"] <= cap,
            "Single/dual residential up to 8 m read as exempt" if exempt else "Applies within 9 m of the building line", rules["height"]["conf"])
        acc = rules["access"]
        if c["occ"] == "A1":
            need = acc["A1_single_unit_upto_300"] if (c["units"] == 1 and c["fa"] <= 300) else _step(acc["A1"], c["fa"])
        elif c["occ"] in ("G1", "G2"):
            need = _step(acc["G1_G2"], c["fa"])
        elif c["occ"] in acc:
            need = _step(acc[c["occ"]], c["fa"])
        else:
            need = _step(acc["B_to_F"], c["fa"])
        prov = site.get("access_width", front["road"]["width"])
        add("ACC", "R.28 T.7/8", "Access width", f">= {need} m" if need else "No minimum (single unit <= 300 sq m)", f"{prov} m",
            prov >= need, "Motorable access >= 3.0 m (2.4 m for A1 <= 8 units) wherever car parking is required", acc["conf"])
    else:
        add("ACC", "R.28", "Access / street frontage", "A plot edge marked front with road data", "missing", "REVIEW", "Add site.edges[].road")

    pk = rules["parking"]
    cars = site.get("parking", {}).get("cars", sum(1 for r in plan["rooms"] if r["type"] in P.PARKING_TYPES))
    if c["occ"] == "A1" and c["units"] <= 2:
        add("PRK", "R.29 T.9", "Off-street car parking", "No numeric minimum read for single/dual unit houses", f"{cars} car(s)", "INFO",
            pk["a1_single_dual"], pk["conf"])
    elif c["occ"] == "A1":
        ua = c["fa"] / c["units"]
        per = next(t["per_unit"] for t in pk["a1_apartments_table9"] if ua <= t["max_unit_area"])
        need = math.ceil(per * c["units"] * (1 + pk["visitor_pct"] / 100))
        add("PRK", "R.29 T.9", "Off-street car parking", f">= {need} (incl. {pk['visitor_pct']} % visitor)", cars, cars >= need,
            f"{ua:.0f} sq m per unit -> {per} per unit; two-wheeler area = 25 % of car parking area", pk["conf"])
    else:
        per = pk["table10_sqm_per_car"].get(c["occ"])
        if per:
            need = math.ceil(c["fa"] / per)
            add("PRK", "R.29 T.10", "Off-street car parking", f">= {need} (1 per {per} sq m)", cars, cars >= need, "", pk["conf"])

    pb = rules["parts_of_building"]
    for r in plan["rooms"]:
        if r["type"] in P.TOILET_TYPES:
            poly = P.room_poly(r)
            x0, y0, x1, y1 = poly.bounds
            side = min(x1 - x0, y1 - y0)
            lim = pb["combined_bath_wc"]
            add(f"SAN-{r['id']}", "R.34", f"{r['name']} - combined bath/WC size", f">= {lim['min_area']} sq m, side >= {lim['min_side']} m",
                f"{poly.area:.2f} sq m, side {side:.2f} m", poly.area + 1e-6 >= lim["min_area"] and side + 1e-6 >= lim["min_side"],
                "Centreline size; clear size is about 0.15-0.2 m less each way", pb["conf"])
    nlev = len(P.levels(plan))
    stairs = len({(s["level"]) for s in plan.get("stairs", [])})
    if nlev > 1:
        add("STR", "R.35", "Staircases", "2 if more than three floors incl. basement; else 1", f"{nlev} floors, stair on {stairs} level(s)",
            (stairs >= 1) if nlev <= pb["two_staircases_if_floors_over"] else "REVIEW", "", pb["conf"])
    par = plan.get("roof", {}).get("parapet", 1.2)
    add("PAR", "R.39A", "Parapet / guard rail height", f">= {pb['parapet_min_height']} m, gaps < 0.10 m", f"{par} m", par >= pb["parapet_min_height"], "", pb["conf"])
    occl = pb["occupant_load_sqm_per_person"].get(c["occ"])
    if occl:
        add("OCC", "R.37 T.17", "Occupant load (for exits)", f"{occl} sq m / person", f"{math.ceil(c['fa'] / occl)} persons", "INFO", "", pb["conf"])

    rw = rules["rainwater"]
    if c["bu"] > rw["required_above_built_up"] and c["occ"] != "H":
        lit = rw["litres_per_sqm"].get(c["occ"], 0) * c["fa"]
        tank = site.get("rwh_tank_litres", 0)
        add("RWH", "R.76", "Rainwater storage", f">= {lit:,.0f} L ({rw['litres_per_sqm'].get(c['occ'], 0)} L per sq m)", f"{tank:,.0f} L",
            tank >= lit, "Capacity rate carried from the earlier rules - confirm in Rule 76(3)", rw["conf"])
    else:
        add("RWH", "R.76", "Rainwater storage", f"Mandatory above {rw['required_above_built_up']} sq m built-up", f"{c['bu']} sq m", "INFO",
            "Not mandatory at this size; recharge pit still recommended for Kerala rainfall", "medium")
    so = rules["solar"]
    if c["bu"] > so["required_above_built_up"] and c["occ"] in ("A1", "A2", "C", "D"):
        key = ("A1_single_dual" if c["units"] <= 2 else "A1_apartment") if c["occ"] == "A1" else c["occ"]
        kw = so["kw_per_sqm"][key] * c["bu"]
        add("SOL", "R.77 T.19", "Solar installation", f">= {kw:.2f} kW before occupancy certificate", f"{site.get('solar_kw', 0)} kW",
            site.get("solar_kw", 0) >= kw, "", so["conf"])
    else:
        add("SOL", "R.77", "Solar installation", f"Mandatory above {so['required_above_built_up']} sq m (A1, A2, C, D)", f"{c['bu']} sq m", "INFO", "", so["conf"])
    if c["occ"] in ("A1", "A2") and c["bu"] > rules["waste"]["biodegradable_system_if_residential_over"]:
        add("WST", "R.79", "Biodegradable waste system", "Required on site", site.get("biowaste_system", "not shown"),
            bool(site.get("biowaste_system")), "", rules["waste"]["conf"])

    wp = rules["wells_and_pits"]
    feats = site.get("features", [])
    plot = P.plot_poly(plan)
    wells = [f for f in feats if f["type"] == "well"]
    pits = [f for f in feats if f["type"] in ("septic_tank", "soak_pit", "leach_pit")]
    for w in wells:
        for p_ in pits:
            d = math.dist(w["at"], p_["at"])
            add(f"WELL-{p_['type']}", "R.75/79", f"Well to {p_['type'].replace('_', ' ')}", f">= {wp['well_to_pit_min']} m", f"{d:.2f} m",
                d >= wp["well_to_pit_min"], "Centre-to-centre; measure edge-to-edge on the final drawing", wp["conf"])
    for f in pits + wells:
        d = plot.exterior.distance(Point(f["at"]))
        add(f"BND-{f['type']}", "R.75/79", f"{f['type'].replace('_', ' ').title()} to plot boundary", f">= {wp['pit_to_boundary_min']} m", f"{d:.2f} m",
            d >= wp["pit_to_boundary_min"], "", wp["conf"])
    for f in [f for f in feats if f["type"] == "rwh_tank"]:
        d = plot.exterior.distance(Point(f["at"]))
        add("BND-rwh", "R.26", "Rainwater tank to plot boundary", f">= {rules['yards']['tank_boundary_clearance']} m", f"{d:.2f} m",
            d >= rules["yards"]["tank_boundary_clearance"], "", "medium")

    open_area = a["plot_area"] - a["coverage_area"]
    paved = site.get("paved_area", None)
    perm_note = "Set site.paved_area (sq m) or run the landscape step"
    if landscape:
        paved = landscape["areas"]["impermeable"]
        perm_note = (f"From the landscape layout: driveway in permeable pavers; {landscape['areas']['permeable_pct_if_driveway_sealed']} % if the driveway is concreted")
    add("PERM", "R.26", "Permeable open space", f">= {rules['yards']['min_permeable_open_space_pct']} % of {open_area:.1f} sq m open space",
        f"{100 * (1 - paved / open_area):.0f} %" if paved is not None else "paved area not given",
        (1 - paved / open_area) * 100 >= 50 if paved is not None else "REVIEW", perm_note, "medium")

    n = rules["nocs"]
    fire = c["bu"] > n["fire_noc"]["built_up_over"] or c["h"] > n["fire_noc"]["height_over"] or c["occ"] in n["fire_noc"]["always"]
    selfd = n["fire_self_declaration"]["built_up_from"] < c["bu"] <= n["fire_self_declaration"]["built_up_to"]
    add("NOC-FIRE", "R.5 T.A", "Fire & Rescue Services", "NOC > 1000 sq m or > 15 m; self-declaration 300-1000 sq m",
        f"{c['bu']} sq m, {c['h']} m", "REVIEW" if (fire or selfd) else "INFO",
        "Fire NOC required" if fire else "Self-declaration with architect/engineer certificate" if selfd else "Not triggered", n["conf"])
    trig = [
        ("NOC-AIR", "Airport (AAI) height clearance", flags.get("airport_km") is not None and flags["airport_km"] <= n["airport_reference_point_km"],
         f"within {n['airport_reference_point_km']} km of aerodrome reference point", flags.get("airport_km")),
        ("NOC-RLY", "Railway", flags.get("railway_m") is not None and flags["railway_m"] <= n["railway_boundary_m"], f"within {n['railway_boundary_m']} m of railway boundary", flags.get("railway_m")),
        ("NOC-ASI", "Protected monument (ASI / State Archaeology)", flags.get("monument_m") is not None and flags["monument_m"] <= n["protected_monument_m"],
         f"within {n['protected_monument_m']} m", flags.get("monument_m")),
        ("NOC-CRZ", "Coastal Regulation Zone (KCZMA)", bool(flags.get("crz")), "site inside CRZ", flags.get("crz")),
        ("NOC-PADDY", "Paddy land / wetland (Act 28 of 2008) - land type in BTR & data bank", bool(flags.get("paddy_wetland")), "land recorded as paddy / wetland", flags.get("paddy_wetland")),
        ("NOC-HT", "Overhead electric line clearance (KSEB / Electrical Inspectorate)", bool(flags.get("overhead_line_kv")), "line over or beside the plot", flags.get("overhead_line_kv")),
        ("NOC-ESZ", "Forest / eco-sensitive / landslide-prone zone", bool(flags.get("eco_sensitive")), "site in notified zone", flags.get("eco_sensitive")),
    ]
    for cid, item, hit, cond, val in trig:
        add(cid, "R.5 T.A / R.22", item, f"Needed if {cond}", "not stated" if val is None else val,
            "REVIEW" if (hit or val is None) else "INFO", "Triggered - obtain before permit" if hit else ("Confirm at site analysis" if val is None else "Not triggered"), n["conf"])
    if flags.get("slope_deg", 0) > n["max_slope_deg"]:
        add("SLOPE", "R.22", "Site slope", f"<= {n['max_slope_deg']} deg", flags["slope_deg"], False, "", n["conf"])

    lr = rules["low_risk"].get(c["occ"])
    if lr:
        ok = c["bu"] < lr["max_built_up"] and c["storeys"] <= lr.get("max_storeys", 99)
        add("ROUTE", "R.2(1)(bna), R.4(2)", "Permit route", f"Low-risk: < {lr['max_built_up']} sq m" + (f", <= {lr['max_storeys']} storeys" if "max_storeys" in lr else ""),
            f"{c['bu']} sq m, {c['storeys']} storeys", "INFO",
            "Low-risk: self-certified application -> acknowledgement certificate (deemed permit) on K-SMART" if ok else "Regular permit application on K-SMART",
            rules["low_risk"]["conf"])

    summary = {s: sum(1 for r in R if r["status"] == s) for s in ("PASS", "FAIL", "REVIEW", "INFO")}
    summary["unverified_rule_values"] = sum(1 for r in R if r["conf"] != "high" and r["status"] in ("PASS", "FAIL"))
    return {"ruleset": rules["meta"], "areas": a, "small_plot": small, "results": R, "summary": summary,
            "yards_measured": list(got.values()), "yards_required": req}


def report_md(res, plan):
    a, s = res["areas"], res["summary"]
    L = [f"# KMBR compliance report - {plan['project']['name']}", "",
         f"Rule set: **{res['ruleset']['ruleset']}**, amendments read to **{res['ruleset']['as_amended_to']}** "
         f"(rule file extracted {res['ruleset']['extracted_on']}).", "",
         f"**Result: {s['FAIL']} FAIL, {s['REVIEW']} REVIEW, {s['PASS']} PASS, {s['INFO']} INFO.** "
         f"{s['unverified_rule_values']} PASS/FAIL results rest on rule values not yet confirmed against the gazette (marked +).", "",
         "> This is a pre-check to support the architect's decision. It is not an approval. "
         "The permit authority's K-SMART scrutiny and the signing architect/engineer are final.", "",
         "## Area statement", "",
         "| Item | Value |", "|---|---|",
         f"| Plot area | {a['plot_area']} sq m ({a['plot_cents']} cents) |",
         f"| Built-up area | {a['built_up']} sq m ({a['built_up_sqft']} sq ft) |",
         f"| Floor area for FSI | {a['floor_area']} sq m |",
         f"| Coverage | {a['coverage_area']} sq m = {a['coverage_pct']} % |",
         f"| FSI | {a['fsi']} |", f"| Height | {a['height']} m, {a['storeys']} storeys |"]
    for lid, v in a["levels"].items():
        L.append(f"| {lid} | built-up {v['built_up']} sq m, open terrace {v['open_terrace']} sq m |")
    L += ["", "## Checks", "", "| Status | Rule | Item | Required | Provided | Note |", "|---|---|---|---|---|---|"]
    order = {"FAIL": 0, "REVIEW": 1, "PASS": 2, "INFO": 3}
    for r in sorted(res["results"], key=lambda r: order[r["status"]]):
        mark = "+" if r["conf"] != "high" and r["status"] in ("PASS", "FAIL") else ""
        L.append(f"| **{r['status']}**{mark} | {r['rule']} | {r['item']} | {r['required']} | {r['provided']} | {r['note']} |")
    L += ["", "## Architect's decision (Gate G3)", "",
          "- [ ] Rule values marked + confirmed against the current gazette text",
          "- [ ] Every FAIL resolved by redesign, or waived with a written reason and the rule that permits it",
          "- [ ] Every REVIEW item closed (NOC obtained / not applicable / noted for submission)",
          "", "Signed: ____________________  Reg. No: ____________  Date: __________", ""]
    return "\n".join(L)
