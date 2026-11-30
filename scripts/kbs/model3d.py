"""plan.json -> 3D model (binary glTF) + scene.json for the WebXR viewer, Blender and Unity.
Pure Python writer: boxes and extruded polygons, one mesh per (node, material)."""
from __future__ import annotations
import json
import math
import struct
from shapely.geometry import Polygon, Point
from shapely.geometry.polygon import orient
from . import plan as P

MATS = {  # r, g, b, a, roughness, metallic
    "wall_ext": (0.93, 0.92, 0.88, 1, 0.9, 0), "wall_int": (0.96, 0.95, 0.93, 1, 0.9, 0), "ceiling": (0.97, 0.97, 0.97, 1, 0.95, 0),
    "tile": (0.82, 0.80, 0.76, 1, 0.35, 0), "tile_wet": (0.62, 0.70, 0.74, 1, 0.4, 0), "wood_floor": (0.62, 0.45, 0.30, 1, 0.6, 0),
    "stone": (0.55, 0.55, 0.56, 1, 0.7, 0), "terrace": (0.70, 0.52, 0.42, 1, 0.9, 0), "plinth": (0.60, 0.58, 0.55, 1, 0.9, 0),
    "glass": (0.60, 0.80, 0.90, 0.30, 0.05, 0), "glass_dark": (0.10, 0.14, 0.18, 0.75, 0.05, 0), "door": (0.45, 0.28, 0.16, 1, 0.6, 0),
    "wood": (0.66, 0.48, 0.30, 1, 0.6, 0), "wood_dark": (0.33, 0.22, 0.15, 1, 0.6, 0), "fabric": (0.86, 0.84, 0.80, 1, 0.95, 0),
    "fabric_dark": (0.30, 0.34, 0.40, 1, 0.95, 0), "black": (0.06, 0.06, 0.07, 1, 0.4, 0), "car": (0.75, 0.77, 0.80, 1, 0.3, 0.6),
    "grass": (0.38, 0.55, 0.30, 1, 1, 0), "paver": (0.66, 0.63, 0.57, 1, 0.9, 0), "soil": (0.30, 0.22, 0.15, 1, 1, 0), "apron": (0.58, 0.58, 0.57, 1, 0.9, 0),
    "leaf": (0.16, 0.36, 0.14, 1, 0.9, 0), "trunk": (0.38, 0.30, 0.22, 1, 1, 0), "ground": (0.56, 0.52, 0.44, 1, 1, 0), "road": (0.22, 0.22, 0.24, 1, 0.9, 0),
    "compound": (0.80, 0.78, 0.74, 1, 0.9, 0), "concrete": (0.70, 0.70, 0.70, 1, 0.9, 0), "water": (0.20, 0.45, 0.65, 0.8, 0.1, 0),
}
FLOOR_MAT = {"toilet": "tile_wet", "bath": "tile_wet", "work_area": "tile_wet", "utility": "tile_wet", "laundry": "tile_wet",
             "bedroom": "wood_floor", "master_bedroom": "wood_floor", "office": "wood_floor", "terrace": "terrace", "porch": "stone",
             "sitout": "stone", "balcony": "stone"}


class Mesh:
    def __init__(self):
        self.parts = {}

    def _p(self, node, mat):
        return self.parts.setdefault((node, mat), {"pos": [], "nrm": [], "idx": []})

    def _quad(self, part, c, n):
        b = len(part["pos"]) // 3
        for v in c:
            part["pos"] += [v[0], v[2], -v[1]]
            part["nrm"] += [n[0], n[2], -n[1]]
        part["idx"] += [b, b + 1, b + 2, b, b + 2, b + 3]

    def box(self, node, mat, cx, cy, z0, sx, sy, h, ang=0.0):
        if sx <= 0 or sy <= 0 or h <= 0:
            return
        part = self._p(node, mat)
        ca, sa = math.cos(ang), math.sin(ang)
        hs = (sx / 2, sy / 2, h / 2)

        def W(l):
            return (cx + l[0] * ca - l[1] * sa, cy + l[0] * sa + l[1] * ca, z0 + h / 2 + l[2])
        for a in range(3):
            u, v = (a + 1) % 3, (a + 2) % 3
            for s in (1, -1):
                cs = []
                for su, sv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    l = [0, 0, 0]
                    l[a], l[u], l[v] = s * hs[a], su * hs[u], sv * hs[v]
                    cs.append(W(l))
                if s < 0:
                    cs.reverse()
                n = [0, 0, 0]
                n[a] = s
                nw = (n[0] * ca - n[1] * sa, n[0] * sa + n[1] * ca, n[2])
                self._quad(part, cs, nw)

    def prism(self, node, mat, pts, z0, z1):
        poly = orient(Polygon(pts), 1.0)
        ring = list(poly.exterior.coords)[:-1]
        part = self._p(node, mat)
        for tri in _earclip(ring):
            for z, n, order in ((z1, (0, 0, 1), tri), (z0, (0, 0, -1), tri[::-1])):
                b = len(part["pos"]) // 3
                for i in order:
                    part["pos"] += [ring[i][0], z, -ring[i][1]]
                    part["nrm"] += [n[0], n[2], -n[1]]
                part["idx"] += [b, b + 1, b + 2]
        for i in range(len(ring)):
            p, q = ring[i], ring[(i + 1) % len(ring)]
            L = math.dist(p, q)
            if L < 1e-9:
                continue
            n = ((q[1] - p[1]) / L, -(q[0] - p[0]) / L, 0)
            self._quad(part, [(p[0], p[1], z0), (q[0], q[1], z0), (q[0], q[1], z1), (p[0], p[1], z1)], n)


def _earclip(ring):
    idx = list(range(len(ring)))
    tris = []

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    guard = 0
    while len(idx) > 3 and guard < 10000:
        guard += 1
        for k in range(len(idx)):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            a, b, c = ring[i0], ring[i1], ring[i2]
            cr = cross(a, b, c)
            if cr < -1e-12:
                continue
            if abs(cr) <= 1e-12:
                idx.pop(k)
                break
            if any(cross(a, b, ring[j]) > 1e-12 and cross(b, c, ring[j]) > 1e-12 and cross(c, a, ring[j]) > 1e-12 for j in idx if j not in (i0, i1, i2)):
                continue
            tris.append((i0, i1, i2))
            idx.pop(k)
            break
        else:
            break
    if len(idx) == 3:
        tris.append(tuple(idx))
    return tris


def build(plan, walls, openings, interiors=None, landscape=None):
    m = Mesh()
    lv = P.levels(plan)
    gf, top = lv[0], lv[-1]
    by_wall = {}
    for o in openings:
        by_wall.setdefault(o["wall"], []).append(o)
    for w in walls:
        l = P.level(plan, w["level"])
        z0 = l["elevation"]
        L, t = w["len"], w["t"]
        ang = math.atan2(w["b"][1] - w["a"][1], w["b"][0] - w["a"][0])
        dx, dy = math.cos(ang), math.sin(ang)
        node, mat = f"{w['level']}_walls", "wall_ext" if w["kind"] != "int" else "wall_int"
        h = w["h"] - (0.0 if w["kind"] == "parapet" else 0.0)

        def seg(s0, s1, za, zb, mt=mat, th=t, nd=node):
            if s1 - s0 > 1e-4 and zb - za > 1e-4:
                mid = (s0 + s1) / 2
                m.box(nd, mt, w["a"][0] + dx * mid, w["a"][1] + dy * mid, za, s1 - s0, th, zb - za, ang)
        # Corner logic: no overlap of coplanar faces (they render as black bands in path tracers).
        # collinear neighbour -> stop at the node; T-junction stem -> stop at the through wall's face;
        # L-corner -> the x-dominant wall runs through, the other stops at its face.
        def ext(end, other):
            mates = []
            for q in walls:
                if q is w or q["level"] != w["level"]:
                    continue
                for qa, qb in ((q["a"], q["b"]), (q["b"], q["a"])):
                    if math.dist(qa, end) < 1e-6:
                        cr = (qb[0] - qa[0]) * (other[1] - end[1]) - (qb[1] - qa[1]) * (other[0] - end[0])
                        dt = (qb[0] - qa[0]) * (other[0] - end[0]) + (qb[1] - qa[1]) * (other[1] - end[1])
                        mates.append((q, abs(cr) < 1e-6 and dt < 0, (qb[0] - qa[0], qb[1] - qa[1])))
            if not mates or any(m[1] for m in mates):
                return 0.0
            tm = max(m[0]["t"] for m in mates)
            through = any(abs(m1[2][0] * m2[2][1] - m1[2][1] * m2[2][0]) < 1e-6 for i, m1 in enumerate(mates) for m2 in mates[i + 1:])
            if through:
                return -tm / 2
            return tm / 2 if abs(dx) >= abs(dy) else -tm / 2
        e0, e1 = ext(w["a"], w["b"]), ext(w["b"], w["a"])
        cur = -e0
        for o in sorted(by_wall.get(w["id"], []), key=lambda o: o["offset"]):
            s0, s1 = o["offset"] - o["width"] / 2, o["offset"] + o["width"] / 2
            seg(cur, s0, z0, z0 + h)
            seg(s0, s1, z0, z0 + o["sill"])
            seg(s0, s1, z0 + o["sill"] + o["height"], z0 + h)
            if o["type"] in ("window", "ventilator"):
                seg(s0, s1, z0 + o["sill"], z0 + o["sill"] + o["height"], "glass", 0.03, f"{w['level']}_glass")
            elif o["type"] == "door":
                a2 = ang + 1.35
                hx, hy = w["a"][0] + dx * s0, w["a"][1] + dy * s0
                m.box(f"{w['level']}_doors", "door", hx + math.cos(a2) * o["width"] / 2, hy + math.sin(a2) * o["width"] / 2, z0, o["width"], 0.04, o["height"], a2)
            cur = s1
        seg(cur, L + e1, z0, z0 + h)
    cols = set()
    for r in plan["rooms"]:
        l = P.level(plan, r["level"])
        e, pts, enc = l["elevation"], P.room_pts(r), P.enclosure(r)
        is_stair = r["type"] == "stair"
        if not (is_stair and l is not gf):
            # upper floors: finish sits on the slab (the slab below already ends at e; coincident faces render black)
            m.prism(f"{r['level']}_floor", FLOOR_MAT.get(r["type"], "tile"), pts, *((e - 0.05, e) if l is gf else (e + 0.001, e + 0.02)))
            if l is gf and e > 0.06:
                m.prism(f"{r['level']}_floor", "plinth", pts, 0.0, e - 0.05)
        if enc != "open" and not (is_stair and l is not top):
            m.prism(f"{r['level']}_ceiling", "ceiling", pts, e + l["height"] - 0.12, e + l["height"])
        if enc == "semi" and "rect" in r:
            fp = P.footprint(plan, r["level"], ("walled",))
            for c in pts:
                key = (r["level"], round(c[0], 2), round(c[1], 2))
                if fp.distance(Point(c)) > 0.05 and key not in cols:
                    cols.add(key)
                    m.box(f"{r['level']}_walls", "concrete", c[0], c[1], e, 0.23, 0.23, l["height"] - 0.12)
    par = plan.get("roof", {}).get("parapet", 1.2)
    tf = P.footprint(plan, top["id"])
    for g in getattr(tf, "geoms", [tf]):
        ring = list(g.exterior.simplify(0.001).coords)
        for i in range(len(ring) - 1):
            p, q = ring[i], ring[i + 1]
            L = math.dist(p, q)
            m.box(f"{top['id']}_ceiling", "wall_ext", (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, top["elevation"] + top["height"],
                  L + (0.115 if abs(q[0] - p[0]) >= abs(q[1] - p[1]) else -0.115), 0.115, par,
                  math.atan2(q[1] - p[1], q[0] - p[0]))
    for s in plan.get("stairs", []):
        _stair(m, plan, s)
    for it in (interiors or {}).get("items", []):
        l = P.level(plan, it["level"])
        m.box(f"{it['level']}_furniture", it["mat"], it["at"][0], it["at"][1], l["elevation"] + it["z0"], it["size"][0], it["size"][1], it["size"][2])
    _site(m, plan)
    if landscape:
        _landscape(m, landscape)
    return m


def _stair(m, plan, s):
    l = P.level(plan, s["level"])
    x, y, w, d = s["rect"]
    H = l["height"]
    n = max(2, round(H / 0.17))
    riser = H / n
    half = n // 2
    alongy = d >= w
    long_, short = (d, w) if alongy else (w, d)
    fw = short / 2 - 0.06
    landing = min(fw, long_ * 0.3)
    tread = (long_ - landing - 0.1) / half
    node = f"{s['level']}_stairs"
    for i in range(half):
        a = 0.05 + tread * (i + 0.5)
        zt = l["elevation"] + riser * (i + 1)
        if alongy:
            m.box(node, "stone", x + 0.03 + fw / 2, y + a, l["elevation"], fw, tread, zt - l["elevation"])
        else:
            m.box(node, "stone", x + a, y + 0.03 + fw / 2, l["elevation"], tread, fw, zt - l["elevation"])
    zl = l["elevation"] + riser * half
    if alongy:
        m.box(node, "stone", x + w / 2, y + d - landing / 2 - 0.02, zl - 0.15, w - 0.06, landing, 0.15)
    else:
        m.box(node, "stone", x + w - landing / 2 - 0.02, y + d / 2, zl - 0.15, landing, d - 0.06, 0.15)
    for i in range(n - half):
        a = long_ - landing - 0.05 - tread * (i + 0.5) * (half / max(1, n - half))
        zt = zl + riser * (i + 1)
        tr = tread * half / max(1, n - half)
        if alongy:
            m.box(node, "stone", x + w - 0.03 - fw / 2, y + a, zt - riser - 0.15, fw, tr, riser + 0.15)
        else:
            m.box(node, "stone", x + a, y + d - 0.03 - fw / 2, zt - riser - 0.15, tr, fw, riser + 0.15)


def _landscape(m, d):
    """Ground finishes and simple planting massing (Blender replaces the planting with real geometry)."""
    for key, mat, top in (("driveway", "paver", 0.02), ("apron", "apron", 0.03), ("beds", "soil", 0.06), ("kitchen_garden", "soil", 0.10)):
        for ring in d["zones"][key]:
            if len(ring) >= 3:
                m.prism("site_landscape", mat, ring, 0.0, top)
    for t in d["trees"]:
        x, y = t["at"]
        h = min(t["height_m"], 7.0)
        m.box("site_planting", "trunk", x, y, 0, 0.22, 0.22, h * 0.7)
        c = min(t["canopy_m"], 4.0)
        m.box("site_planting", "leaf", x, y, h * 0.7, c * 0.7, c * 0.7, h * 0.3)
    for s in d["screen"]:
        m.box("site_planting", "leaf", s[0], s[1], 0, 0.7, 0.7, 3.2)
    for s in d["shrubs"]:
        m.box("site_planting", "leaf", s[0], s[1], 0.05, 0.6, 0.6, 0.7)


def _site(m, plan):
    plot = plan["site"]["plot"]
    xs, ys = [p[0] for p in plot], [p[1] for p in plot]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    m.box("site_ground", "ground", cx, cy, -0.25, max(xs) - min(xs) + 40, max(ys) - min(ys) + 40, 0.15)
    m.prism("site_ground", "grass", plot, -0.10, 0.0)
    cen = Polygon(plot).centroid
    gate = next((f["at"] for f in plan["site"].get("features", []) if f["type"] == "gate"), None)
    for e in P.plot_edges(plan):
        a, b, L = e["a"], e["b"], e["length"]
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        dx, dy = math.cos(ang), math.sin(ang)
        nx, ny = -dy, dx
        if (cen.x - a[0]) * nx + (cen.y - a[1]) * ny > 0:
            nx, ny = -nx, -ny
        if e["road"]:
            wd = e["road"]["width"]
            m.box("site_road", "road", (a[0] + b[0]) / 2 + nx * wd / 2, (a[1] + b[1]) / 2 + ny * wd / 2, -0.10, L + 30, wd, 0.11, ang)
        spans = [(0, L)]
        if e["kind"] == "front":
            g = L / 2 if not gate else max(2.0, min(L - 2.0, (gate[0] - a[0]) * dx + (gate[1] - a[1]) * dy))
            spans = [(0, g - 1.8), (g + 1.8, L)]
        for s0, s1 in spans:
            if s1 - s0 > 0.1:
                mid = (s0 + s1) / 2
                m.box("site_compound", "compound", a[0] + dx * mid, a[1] + dy * mid, 0, s1 - s0, 0.15, 1.5, ang)
    for f in plan["site"].get("features", []):
        x, y = f["at"]
        if f["type"] == "well":
            m.box("site_features", "concrete", x, y, 0, 1.5, 1.5, 0.8)
            m.box("site_features", "water", x, y, 0.8, 1.2, 1.2, 0.02)
        elif f["type"] in ("septic_tank", "rwh_tank"):
            sz = f.get("size", [2.0, 1.2])
            m.box("site_features", "concrete", x, y, 0, sz[0], sz[1], 0.15)
        elif f["type"] == "soak_pit":
            m.box("site_features", "concrete", x, y, 0, 1.3, 1.3, 0.12)


def write_glb(mesh, path):
    mats = sorted({k[1] for k in mesh.parts})
    mi = {n: i for i, n in enumerate(mats)}
    buf = bytearray()
    views, accs, meshes, nodes = [], [], [], []

    def view(data, target):
        while len(buf) % 4:
            buf.append(0)
        views.append({"buffer": 0, "byteOffset": len(buf), "byteLength": len(data), "target": target})
        buf.extend(data)
        return len(views) - 1
    for (node, mat), p in sorted(mesh.parts.items()):
        if not p["idx"]:
            continue
        n = len(p["pos"]) // 3
        pv = view(struct.pack(f"<{len(p['pos'])}f", *p["pos"]), 34962)
        nv = view(struct.pack(f"<{len(p['nrm'])}f", *p["nrm"]), 34962)
        iv = view(struct.pack(f"<{len(p['idx'])}I", *p["idx"]), 34963)
        xs, ys, zs = p["pos"][0::3], p["pos"][1::3], p["pos"][2::3]
        accs += [{"bufferView": pv, "componentType": 5126, "count": n, "type": "VEC3", "min": [min(xs), min(ys), min(zs)], "max": [max(xs), max(ys), max(zs)]},
                 {"bufferView": nv, "componentType": 5126, "count": n, "type": "VEC3"},
                 {"bufferView": iv, "componentType": 5125, "count": len(p["idx"]), "type": "SCALAR"}]
        meshes.append({"name": f"{node}__{mat}", "primitives": [{"attributes": {"POSITION": len(accs) - 3, "NORMAL": len(accs) - 2}, "indices": len(accs) - 1, "material": mi[mat]}]})
        nodes.append({"name": f"{node}__{mat}", "mesh": len(meshes) - 1})
    gm = []
    for n in mats:
        r, g, b, a, ro, me = MATS[n]
        d = {"name": n, "pbrMetallicRoughness": {"baseColorFactor": [r, g, b, a], "roughnessFactor": ro, "metallicFactor": me}, "doubleSided": a < 1}
        if a < 1:
            d["alphaMode"] = "BLEND"
        gm.append(d)
    while len(buf) % 4:
        buf.append(0)
    doc = {"asset": {"version": "2.0", "generator": "kerala-build-studio"}, "scene": 0, "scenes": [{"name": "building", "nodes": list(range(len(nodes)))}],
           "nodes": nodes, "meshes": meshes, "materials": gm, "accessors": accs, "bufferViews": views, "buffers": [{"byteLength": len(buf)}]}
    js = json.dumps(doc, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(js) + 8 + len(buf)))
        f.write(struct.pack("<I4s", len(js), b"JSON") + js)
        f.write(struct.pack("<I4s", len(buf), b"BIN\x00") + bytes(buf))
    return {"nodes": len(nodes), "triangles": sum(len(p["idx"]) // 3 for p in mesh.parts.values()), "bytes": 28 + len(js) + len(buf)}


def scene_json(plan, mep=None, status=None):
    lv = P.levels(plan)
    gfr = [r for r in plan["rooms"] if r["level"] == lv[0]["id"]]
    start = next((r for r in gfr if r["type"] == "living"), gfr[0])
    c = P.room_poly(start).centroid
    plot = plan["site"]["plot"]
    return {"project": plan["project"]["name"], "levels": [{"id": l["id"], "name": l["name"], "elevation": l["elevation"], "height": l["height"]} for l in lv],
            "rooms": [{"id": r["id"], "name": r["name"], "type": r["type"], "level": r["level"], "poly": [list(p) for p in P.room_pts(r)]} for r in plan["rooms"]],
            "spawn": {"x": round(c.x, 2), "y": round(c.y, 2), "level": lv[0]["id"]},
            "bounds": [min(p[0] for p in plot), min(p[1] for p in plot), max(p[0] for p in plot), max(p[1] for p in plot)],
            "mep": (mep or {}).get("points", []), "status": status or {}}
