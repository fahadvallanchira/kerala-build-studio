"""Preliminary landscape layout from plan.json: driveway, plinth apron, planting beds, lawn, trees, kitchen garden,
outdoor lights, garden taps, yard drainage; permeable-area figure for the KMBR check; plant schedule; SVG plan.
Rule-based starting point for the landscape designer - species and positions are proposals to confirm on site."""
from __future__ import annotations
import math
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from . import plan as P
from .svg import Sheet

# Kerala-suited palette. Heights and spacing are typical nursery guidance - confirm locally.
PLANTS = {
    "coconut": {"name": "Coconut palm (Cocos nucifera)", "kind": "palm", "height_m": 15, "canopy_m": 6, "min_from_building": 3.0, "note": "falling nuts and fronds: keep off porch, driveway and roof edge"},
    "areca": {"name": "Areca / foxtail palm", "kind": "palm", "height_m": 8, "canopy_m": 3, "min_from_building": 1.5, "note": "slim trunk, safe near walls"},
    "plumeria": {"name": "Frangipani (Plumeria)", "kind": "tree", "height_m": 5, "canopy_m": 4, "min_from_building": 2.0, "note": "feature tree for the front yard"},
    "mango": {"name": "Mango / jackfruit (shade tree)", "kind": "tree", "height_m": 12, "canopy_m": 8, "min_from_building": 5.0, "note": "only on larger plots"},
    "bamboo": {"name": "Golden bamboo screen (clumping)", "kind": "screen", "height_m": 5, "canopy_m": 1.2, "min_from_building": 1.0, "note": "privacy screen along a side boundary; use clumping types and a root barrier"},
    "ixora": {"name": "Ixora (chethi), hibiscus, heliconia mix", "kind": "shrub", "height_m": 1.2, "canopy_m": 0.9, "min_from_building": 0.5, "note": "boundary beds"},
    "jasmine": {"name": "Jasmine (mulla) / bougainvillea climber", "kind": "climber", "height_m": 2.5, "canopy_m": 1.0, "min_from_building": 0.3, "note": "on trellis or compound wall"},
    "kitchen": {"name": "Kitchen garden: curry leaf, chilli, banana, tulsi", "kind": "bed", "height_m": 2, "canopy_m": 1, "min_from_building": 0.6, "note": "near the work-area door"},
}
ROOT_CLEAR = {"septic_tank": 3.0, "soak_pit": 3.0, "leach_pit": 3.0, "well": 2.0, "rwh_tank": 1.5}


def _polys(g):
    if g.is_empty:
        return []
    return [p for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon" and p.area > 0.05]


def _ring(p):
    return [[round(x, 3), round(y, 3)] for x, y in list(p.exterior.coords)[:-1]]


def build(plan):
    plot = P.plot_poly(plan)
    fp = P.footprint(plan)
    site = plan["site"]
    feats = site.get("features", [])
    opt = plan.get("landscape", {})
    open_ = plot.difference(fp)
    notes = []

    # front edge, gate, driveway
    front = next((e for e in P.plot_edges(plan) if e["kind"] == "front"), None)
    drive = Polygon()
    gate = next((f["at"] for f in feats if f["type"] == "gate"), None)
    porch = next((r for r in plan["rooms"] if r["type"] in P.PARKING_TYPES), None)
    if front:
        a, b = front["a"], front["b"]
        if gate is None:
            gate = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            notes.append("No gate in site.features - driveway drawn from the middle of the front boundary.")
        target = P.room_poly(porch).centroid if porch else fp.centroid
        drive = LineString([gate, (target.x, target.y)]).buffer(opt.get("driveway_width", 3.2) / 2, cap_style=2).intersection(open_)
    apron = fp.buffer(opt.get("apron_width", 0.6), join_style=2).intersection(plot).difference(fp).difference(drive)
    # planting beds along side and rear boundaries
    bedw = opt.get("bed_width", 0.6)
    strips = []
    for e in P.plot_edges(plan):
        if e["kind"] == "front":
            continue
        strips.append(LineString([e["a"], e["b"]]).buffer(bedw, cap_style=2))
    keep_clear = unary_union([Point(f["at"]).buffer(1.0) for f in feats]) if feats else Polygon()
    beds = unary_union(strips).intersection(open_).difference(drive).difference(apron).difference(keep_clear) if strips else Polygon()
    # kitchen garden beside the work area / kitchen
    kg = Polygon()
    wk = next((r for r in plan["rooms"] if r["type"] in ("work_area", "kitchen") and r["level"] == P.levels(plan)[0]["id"]), None)
    if wk:
        x0, y0, x1, y1 = P.room_poly(wk).bounds
        for cand in (box(x0, y0 - 1.5, x1, y0 - 0.7), box(x1 + 0.7, y0, x1 + 1.5, y1), box(x0 - 1.5, y0, x0 - 0.7, y1), box(x0, y1 + 0.7, x1, y1 + 1.5)):
            c = cand.intersection(open_).difference(drive).difference(keep_clear).difference(beds)
            if c.area > 1.2:
                kg = c
                break
        if kg.is_empty:
            notes.append("No room for a kitchen-garden bed beside the work area - use grow bags on the terrace.")
    lawn = open_.difference(drive).difference(apron).difference(beds).difference(kg)

    # trees
    trees = []
    cx, cy = plot.centroid.x, plot.centroid.y

    def ok(pt, sp):
        p = Point(pt)
        if not plot.buffer(-0.6).contains(p) or fp.distance(p) < sp["min_from_building"] or drive.distance(p) < 0.6:
            return False
        if any(math.dist(pt, f["at"]) < ROOT_CLEAR.get(f["type"], 1.0) for f in feats):
            return False
        return all(math.dist(pt, t["at"]) >= 2.5 for t in trees)

    def add(pt, key):
        sp = PLANTS[key]
        if ok(pt, sp):
            trees.append({"species": key, "name": sp["name"], "kind": sp["kind"], "at": [round(pt[0], 2), round(pt[1], 2)], "height_m": sp["height_m"], "canopy_m": sp["canopy_m"]})
            return True
        return False
    big = plot.area > 600
    corners = [list(c) for c in list(plot.buffer(-1.1, join_style=2).exterior.coords)[:-1]] if plot.buffer(-1.1).area > 1 else []
    front_mid = [(front["a"][0] + front["b"][0]) / 2, (front["a"][1] + front["b"][1]) / 2] if front else [cx, cy]
    corners.sort(key=lambda c: math.dist(c, front_mid))
    placed_feature = False
    for c in corners[:2]:  # front corners: feature tree, then a slim palm
        if not placed_feature and add(c, "plumeria"):
            placed_feature = True
        else:
            add(c, "areca")
    for c in corners[2:]:  # rear corners
        add(c, "mango" if big else "coconut") or add(c, "areca")
    if len(trees) < 2:  # tight plot: look for the roomiest spots in the lawn
        x0, y0, x1, y1 = plot.bounds
        cand = []
        gx = x0 + 0.6
        while gx < x1:
            gy = y0 + 0.6
            while gy < y1:
                pt = Point(gx, gy)
                if lawn.contains(pt):
                    cand.append((min(fp.distance(pt), plot.exterior.distance(pt) * 2, *[math.dist((gx, gy), f["at"]) for f in feats] or [9]), (gx, gy)))
                gy += 0.4
            gx += 0.4
        for _, pt in sorted(cand, reverse=True):
            if len(trees) >= 3:
                break
            if not placed_feature and add(pt, "plumeria"):
                placed_feature = True
            else:
                add(pt, "areca")
    if not placed_feature:
        notes.append("No spot clears the building, driveway and pits for a front feature tree - consider a large planter at the sit-out.")
    # bamboo screen along the longest side boundary bed
    sides = [e for e in P.plot_edges(plan) if e["kind"] == "side"]
    screen = []
    if sides and opt.get("screen", True):
        e = max(sides, key=lambda e: e["length"])
        L = e["length"]
        tx, ty = (e["b"][0] - e["a"][0]) / L, (e["b"][1] - e["a"][1]) / L
        nx, ny = -ty, tx
        if (cx - e["a"][0]) * nx + (cy - e["a"][1]) * ny < 0:
            nx, ny = -nx, -ny
        k = 2.0
        while k < L - 2.0:
            pt = (e["a"][0] + tx * k + nx * bedw / 2, e["a"][1] + ty * k + ny * bedw / 2)
            if beds.buffer(0.05).contains(Point(pt)) and all(math.dist(pt, f["at"]) >= ROOT_CLEAR.get(f["type"], 1.0) for f in feats):
                screen.append([round(pt[0], 2), round(pt[1], 2)])
            k += 1.5
    # shrubs in beds
    shrubs = []
    for bpoly in _polys(beds):
        n = max(1, int(bpoly.length / 2 / 0.9))
        line = bpoly.exterior
        for i in range(0, n * 2, 2):
            p = bpoly.representative_point() if n == 1 else line.interpolate(i / (n * 2), normalized=True)
            q = Point(p.x + (bpoly.centroid.x - p.x) * 0.02, p.y + (bpoly.centroid.y - p.y) * 0.02)
            if all(math.dist((q.x, q.y), s) > 0.8 for s in shrubs + screen):
                shrubs.append([round(q.x, 2), round(q.y, 2)])
    shrubs = shrubs[:60]

    # outdoor lights, taps, yard drains
    lights = []
    if not drive.is_empty and gate:
        dl = LineString([gate, (P.room_poly(porch).centroid.x, P.room_poly(porch).centroid.y)] if porch else [gate, (cx, cy)])
        k = 1.5
        while k < dl.length - 1.0:
            p = dl.interpolate(k)
            off = dl.interpolate(min(dl.length, k + 0.1))
            dx, dy = off.x - p.x, off.y - p.y
            n_ = math.hypot(dx, dy) or 1
            q = (p.x - dy / n_ * (opt.get("driveway_width", 3.2) / 2 + 0.2), p.y + dx / n_ * (opt.get("driveway_width", 3.2) / 2 + 0.2))
            if open_.contains(Point(q)):
                lights.append({"type": "bollard", "at": [round(q[0], 2), round(q[1], 2)]})
            k += 3.0
    for t in trees:
        lights.append({"type": "uplight", "at": [round(t["at"][0] + 0.5, 2), t["at"][1]]})
    taps, drains = [], []
    inner = list(plot.buffer(-0.5, join_style=2).exterior.coords)[:-1] if plot.buffer(-0.5).area > 1 else []
    if inner:
        inner.sort(key=lambda c: math.dist(c, front_mid))
        taps = [{"at": [round(inner[0][0], 2), round(inner[0][1], 2)], "note": "front garden tap"}, {"at": [round(inner[-1][0], 2), round(inner[-1][1], 2)], "note": "rear garden tap"}]
        drains = [{"at": [round(c[0], 2), round(c[1], 2)]} for c in inner[:2]]

    open_area = open_.area
    imperm = apron.area + sum(Point(f["at"]).buffer(0.9).area for f in feats if f["type"] in ("septic_tank", "soak_pit", "well", "rwh_tank"))
    data = {
        "zones": {"driveway": [_ring(p) for p in _polys(drive)], "apron": [_ring(p) for p in _polys(apron)], "beds": [_ring(p) for p in _polys(beds)],
                  "kitchen_garden": [_ring(p) for p in _polys(kg)], "lawn": [_ring(p) for p in _polys(lawn)]},
        "areas": {"open_space": round(open_area, 1), "driveway_permeable_pavers": round(drive.area, 1), "plinth_apron_paved": round(apron.area, 1),
                  "planting_beds": round(beds.area, 1), "kitchen_garden": round(kg.area, 1), "lawn": round(lawn.area, 1),
                  "impermeable": round(imperm, 1), "permeable_pct": round(100 * (1 - imperm / open_area), 1) if open_area else 0,
                  "permeable_pct_if_driveway_sealed": round(100 * (1 - (imperm + drive.area) / open_area), 1) if open_area else 0,
                  "green_cover_pct_of_plot": round(100 * (lawn.area + beds.area + kg.area) / plot.area, 1)},
        "trees": trees, "screen": screen, "shrubs": shrubs, "lights": lights, "taps": taps, "drains": drains,
        "schedule": _schedule(trees, screen, shrubs, beds.area, kg.area, lawn.area),
        "notes": notes + [
            "Driveway assumed in permeable interlocking / grass pavers so it counts toward the 50 % permeable open space (KMBR Rule 26). If it is concreted, use the 'sealed' figure.",
            "Keep trees clear of the septic tank, soak pit and well (roots), and coconut palms clear of the porch, driveway and roof edge.",
            "Grade the yard to fall away from the building (about 1 in 60) toward the yard drains and the roadside drain; no ponding against the plinth.",
            "Heavy monsoon rain: mulch beds, edge them above lawn level, and avoid bare soil on slopes.",
            "Species are proposals. Confirm with a local nursery for soil, salt exposure and sun, and with the client for fruit, flowers and maintenance.",
        ],
    }
    return data


def _schedule(trees, screen, shrubs, bed_a, kg_a, lawn_a):
    rows = []
    by = {}
    for t in trees:
        by[t["species"]] = by.get(t["species"], 0) + 1
    for k, n in by.items():
        sp = PLANTS[k]
        rows.append({"item": sp["name"], "qty": n, "unit": "no", "mature_height_m": sp["height_m"], "note": sp["note"]})
    if screen:
        rows.append({"item": PLANTS["bamboo"]["name"], "qty": len(screen), "unit": "clump", "mature_height_m": 5, "note": PLANTS["bamboo"]["note"]})
    if shrubs:
        rows.append({"item": PLANTS["ixora"]["name"], "qty": len(shrubs), "unit": "no", "mature_height_m": 1.2, "note": f"in {bed_a:.1f} sq m of beds"})
        rows.append({"item": PLANTS["jasmine"]["name"], "qty": max(2, len(shrubs) // 8), "unit": "no", "mature_height_m": 2.5, "note": PLANTS["jasmine"]["note"]})
    if kg_a:
        rows.append({"item": PLANTS["kitchen"]["name"], "qty": round(kg_a, 1), "unit": "sq m", "mature_height_m": 2, "note": PLANTS["kitchen"]["note"]})
    if lawn_a:
        rows.append({"item": "Lawn: buffalo / Mexican carpet grass on 150 mm topsoil", "qty": round(lawn_a, 1), "unit": "sq m", "mature_height_m": 0, "note": "buffalo grass tolerates shade and monsoon better"})
    return rows


def draw(plan, d):
    xs, ys = [p[0] for p in plan["site"]["plot"]], [p[1] for p in plan["site"]["plot"]]
    a = d["areas"]
    sh = Sheet((min(xs), min(ys), max(xs), max(ys)), "LANDSCAPE PLAN",
               f"{plan['project']['name']} | green cover {a['green_cover_pct_of_plot']} % of plot | permeable open space {a['permeable_pct']} % | preliminary",
               legend=[("square", "#cfe6c0", "Lawn"), ("square", "#8fbf7a", "Planting bed"), ("square", "#b98b4e", "Kitchen garden"), ("square", "#d9d4c7", "Driveway - permeable pavers"),
                       ("square", "#bdbdbd", "Plinth apron (paved)"), ("ring", "#2e7d32", "Tree / palm (canopy at maturity)"), ("circle", "#2e7d32", "Shrub / bamboo clump"),
                       ("tri", "#e0a400", "Garden light"), ("circle", "#1565c0", "Garden tap"), ("square", "#555", "Yard drain")], pad=2.0)
    sh.poly(plan["site"]["plot"], fill="#fbfbf7", color="#111", w=2)
    for key, col in (("lawn", "#cfe6c0"), ("driveway", "#d9d4c7"), ("apron", "#bdbdbd"), ("beds", "#8fbf7a"), ("kitchen_garden", "#b98b4e")):
        for ring in d["zones"][key]:
            sh.poly(ring, fill=col, color="#8a8a8a", w=0.4)
    fp = P.footprint(plan)
    for g in getattr(fp, "geoms", [fp]):
        sh.poly(list(g.exterior.coords)[:-1], fill="#e9edf2", color="#345", w=1.4)
        c = g.centroid
        sh.text((c.x, c.y), "BUILDING", size=10, color="#567", bold=True)
    for s in d["shrubs"]:
        sh.sym(s, "circle", "#2e7d32", r=0.16)
    for s in d["screen"]:
        sh.sym(s, "circle", "#1b5e20", r=0.22)
    for t in d["trees"]:
        x, y, r = sh.X(t["at"][0]), sh.Y(t["at"][1]), min(t["canopy_m"], 5) / 2 * 42
        sh.el.append(f'<circle cx="{x}" cy="{y}" r="{r:.0f}" fill="#2e7d32" fill-opacity="0.18" stroke="#2e7d32" stroke-width="1.2"/><circle cx="{x}" cy="{y}" r="4" fill="#5d4037"/>')
        sh.text((t["at"][0], t["at"][1] - 0.35), t["species"], size=8.5, color="#1b5e20", bold=True)
    for l in d["lights"]:
        sh.sym(l["at"], "tri", "#e0a400", r=0.13)
    for t in d["taps"]:
        sh.sym(t["at"], "circle", "#1565c0", r=0.13)
    for t in d["drains"]:
        sh.sym(t["at"], "square", "#555", r=0.12)
    for f in plan["site"].get("features", []):
        sh.sym(f["at"], "ring", "#7a4a12", f["type"].replace("_", " "), r=0.28)
    return sh.render()


def report(plan, d):
    a = d["areas"]
    L = [f"# Landscape design basis (preliminary) - {plan['project']['name']}", "",
         "Rule-based first layout for the landscape designer to develop. Species, levels and drainage are confirmed on site.", "",
         "## Areas", "", "| Zone | sq m |", "|---|---:|",
         f"| Open space (plot minus building) | {a['open_space']} |", f"| Lawn | {a['lawn']} |", f"| Planting beds | {a['planting_beds']} |",
         f"| Kitchen garden | {a['kitchen_garden']} |", f"| Driveway, permeable pavers | {a['driveway_permeable_pavers']} |", f"| Plinth apron, paved | {a['plinth_apron_paved']} |", "",
         f"- Green cover: **{a['green_cover_pct_of_plot']} %** of the plot",
         f"- Permeable open space: **{a['permeable_pct']} %** (KMBR Rule 26 asks for at least 50 %); **{a['permeable_pct_if_driveway_sealed']} %** if the driveway is concreted", "",
         "## Plant schedule", "", "| Item | Qty | Unit | Mature height m | Note |", "|---|---:|---|---:|---|"]
    L += [f"| {r['item']} | {r['qty']} | {r['unit']} | {r['mature_height_m'] or '-'} | {r['note']} |" for r in d["schedule"]]
    L += ["", "## Outdoor services", "", f"- Garden lights: {len(d['lights'])} (driveway bollards and tree uplights) on a separate outdoor circuit with 30 mA RCCB and a timer / dusk sensor",
          f"- Garden taps: {len(d['taps'])}; yard drains: {len(d['drains'])}, connected to the roadside drain", "",
          "## Notes", ""] + [f"- {n}" for n in d["notes"]]
    return "\n".join(L)
