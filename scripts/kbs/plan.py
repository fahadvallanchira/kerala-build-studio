"""Shared plan model. Units: metres. Axes: +x east, +y north. Room polygons are wall-centreline."""
from __future__ import annotations
import json
import math
from pathlib import Path
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union

OPEN_TYPES = {"terrace", "court", "garden"}
SEMI_TYPES = {"porch", "sitout", "balcony", "verandah"}
PARKING_TYPES = {"porch", "garage", "parking"}
TOILET_TYPES = {"toilet", "bath"}
WET_TYPES = TOILET_TYPES | {"kitchen", "work_area", "utility", "laundry"}
T_EXT, T_INT = 0.23, 0.115
SQFT = 10.7639


def load(path):
    return json.loads(Path(path).read_text())


def save(obj, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, indent=1))


def rpt(p):
    return (round(float(p[0]), 3), round(float(p[1]), 3))


def room_pts(r):
    if "rect" in r:
        x, y, w, d = r["rect"]
        return [rpt(p) for p in [(x, y), (x + w, y), (x + w, y + d), (x, y + d)]]
    pts = [rpt(p) for p in r["polygon"]]
    if Polygon(pts).exterior.is_ccw is False:
        pts.reverse()
    return pts


def room_poly(r):
    return Polygon(room_pts(r))


def enclosure(r):
    if r.get("enclosure"):
        return r["enclosure"]
    t = r["type"]
    return "open" if t in OPEN_TYPES else "semi" if t in SEMI_TYPES else "walled"


def levels(plan):
    return sorted(plan["levels"], key=lambda l: l["elevation"])


def level(plan, lid):
    return next(l for l in plan["levels"] if l["id"] == lid)


def rooms(plan, lid=None, kinds=None):
    return [r for r in plan["rooms"]
            if (lid is None or r["level"] == lid) and (kinds is None or enclosure(r) in kinds)]


def footprint(plan, lid=None, kinds=("walled", "semi")):
    polys = [room_poly(r) for r in rooms(plan, lid, kinds)]
    return unary_union(polys) if polys else Polygon()


def plot_poly(plan):
    return Polygon(plan["site"]["plot"])


def plot_edges(plan):
    """Plot edges with their declared kind (front/rear/side) and road data."""
    pts = plan["site"]["plot"]
    meta = {e["i"]: e for e in plan["site"].get("edges", [])}
    out = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        m = meta.get(i, {})
        out.append({"i": i, "a": a, "b": b, "kind": m.get("kind", "side"), "road": m.get("road"),
                    "length": math.dist(a, b)})
    return out


def areas(plan):
    """Area statement. floor_area follows the 2025 definition approximately:
    in-building parking excluded, verandah/balcony/sit-out counted at 50 %."""
    per = {}
    for l in levels(plan):
        bu = footprint(plan, l["id"]).area
        fa = 0.0
        for r in rooms(plan, l["id"]):
            a = room_poly(r).area
            e = enclosure(r)
            if e == "walled" and r["type"] not in PARKING_TYPES:
                fa += a
            elif e == "semi" and r["type"] not in PARKING_TYPES:
                fa += 0.5 * a
        per[l["id"]] = {"built_up": round(bu, 2), "floor_area": round(fa, 2),
                        "open_terrace": round(footprint(plan, l["id"], ("open",)).area, 2)}
    lv = levels(plan)
    top = lv[-1]
    plot = plot_poly(plan).area
    cov = footprint(plan).area
    bu = sum(v["built_up"] for v in per.values())
    fa = sum(v["floor_area"] for v in per.values())
    return {"plot_area": round(plot, 2), "plot_cents": round(plot / 40.4686, 2), "levels": per,
            "built_up": round(bu, 2), "built_up_sqft": round(bu * SQFT),
            "floor_area": round(fa, 2), "coverage_area": round(cov, 2),
            "coverage_pct": round(100 * cov / plot, 1), "fsi": round(fa / plot, 3),
            "height": round(top["elevation"] + top["height"], 2),
            "storeys": sum(1 for l in lv if rooms(plan, l["id"], ("walled",)))}


def derive_walls(plan):
    """Walls from room outlines: shared edge -> internal 115, single edge -> external 230,
    open rooms (terrace) -> 1.2 m parapet where no wall exists."""
    out = []
    parapet = plan.get("roof", {}).get("parapet", 1.2)
    for l in levels(plan):
        lid = l["id"]
        verts = {rpt(p) for r in rooms(plan, lid) for p in room_pts(r)}

        def split(a, b):
            ax, ay = a
            bx, by = b
            L2 = (bx - ax) ** 2 + (by - ay) ** 2
            cuts = []
            for v in verts:
                cr = (v[0] - ax) * (by - ay) - (v[1] - ay) * (bx - ax)
                t = ((v[0] - ax) * (bx - ax) + (v[1] - ay) * (by - ay)) / L2 if L2 else 0
                if abs(cr) < 1e-6 and 1e-6 < t < 1 - 1e-6:
                    cuts.append((t, v))
            seq = [a] + [v for _, v in sorted(cuts)] + [b]
            return [tuple(sorted((seq[i], seq[i + 1]))) for i in range(len(seq) - 1)]

        count, par = {}, set()
        for r in rooms(plan, lid):
            pts = [rpt(p) for p in room_pts(r)]
            e = enclosure(r)
            for i in range(len(pts)):
                for k in split(pts[i], pts[(i + 1) % len(pts)]):
                    if e == "walled":
                        count[k] = count.get(k, 0) + 1
                    elif e == "open":
                        par.add(k)
        n = 0
        for k, c in sorted(count.items()):
            n += 1
            out.append({"id": f"{lid}-W{n:03d}", "level": lid, "a": list(k[0]), "b": list(k[1]),
                        "t": T_EXT if c == 1 else T_INT, "h": l["height"], "kind": "ext" if c == 1 else "int"})
        for k in sorted(par - set(count)):
            n += 1
            out.append({"id": f"{lid}-W{n:03d}", "level": lid, "a": list(k[0]), "b": list(k[1]),
                        "t": T_INT, "h": parapet, "kind": "parapet"})
    for w in out:
        w["len"] = round(math.dist(w["a"], w["b"]), 3)
        # outward normal for external walls (points away from the level footprint)
        if w["kind"] == "ext":
            mx, my = (w["a"][0] + w["b"][0]) / 2, (w["a"][1] + w["b"][1]) / 2
            dx, dy = (w["b"][0] - w["a"][0]) / w["len"], (w["b"][1] - w["a"][1]) / w["len"]
            nx, ny = dy, -dx
            fp = footprint(plan, w["level"], ("walled",))
            if fp.contains(Point(mx + nx * 0.05, my + ny * 0.05)):
                nx, ny = -nx, -ny
            w["normal"] = [round(nx, 3), round(ny, 3)]
            w["facing"] = "E" if nx > 0.7 else "W" if nx < -0.7 else "N" if ny > 0.7 else "S"
    return out


def place_openings(plan, walls):
    """Snap each opening to the nearest wall on its level; returns enriched copies."""
    out = []
    for i, o in enumerate(plan.get("openings", [])):
        cand = [w for w in walls if w["level"] == o["level"] and w["kind"] != "parapet"]
        if not cand:
            continue
        p = Point(o["at"])
        w = min(cand, key=lambda w: LineString([w["a"], w["b"]]).distance(p))
        off = LineString([w["a"], w["b"]]).project(p)
        half = o["width"] / 2
        off = w["len"] / 2 if w["len"] <= o["width"] else min(max(off, half), w["len"] - half)
        d = dict(o)
        d.setdefault("height", 2.1 if o["type"] == "door" else 1.35)
        d.setdefault("sill", 0.0 if o["type"] in ("door", "opening") else 0.9)
        d.update({"wall": w["id"], "offset": round(off, 3), "tag": o.get("tag", f"{o['type'][0].upper()}{i + 1}")})
        out.append(d)
    return out


def room_at(plan, lid, pt):
    p = Point(pt)
    for r in rooms(plan, lid):
        if room_poly(r).buffer(0.01).contains(p):
            return r
    return None


def room_walls(r, walls, tol=0.01):
    """Walls lying on the outline of room r."""
    ring = room_poly(r).exterior
    return [w for w in walls if w["level"] == r["level"]
            and ring.distance(Point((w["a"][0] + w["b"][0]) / 2, (w["a"][1] + w["b"][1]) / 2)) < tol]


def ft_in(m):
    tot = round(m / 0.0254)
    return f"{tot // 12}'-{tot % 12}\""


def project_dir(plan_path):
    """projects/<name>/03_design/plan.json -> projects/<name>"""
    return Path(plan_path).resolve().parent.parent
