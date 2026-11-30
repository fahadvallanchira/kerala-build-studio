"""DXF exchange with AutoCAD / BricsCAD / LibreCAD. Units: metres.

Layer convention (see docs/CAD_LAYER_CONVENTION.md):
  SITE-PLOT            closed polyline, plot boundary
  KBS-LEVELS           TEXT  "LEVEL|<id>|<name>|<elevation>|<height>|<x offset>"
  <id>-ROOM            closed polylines on wall centrelines
  <id>-TAG             TEXT  "<Room name>|<type>" with insertion point inside the room
  <id>-DOOR, <id>-WIN  LINE drawn along the wall across the opening (length = opening width)
  <id>-WALL, <id>-E/P/H  generated on export for reference; ignored on import
"""
from __future__ import annotations
import math
import ezdxf
from shapely.geometry import Polygon, Point
from . import plan as P

COL = {"ROOM": 8, "WALL": 7, "DOOR": 30, "WIN": 150, "TAG": 3, "E": 40, "P": 5, "H": 94}


def export(plan, walls, openings, path, mep=None):
    doc = ezdxf.new("R2010")
    doc.units = 6
    msp = doc.modelspace()
    doc.layers.add("SITE-PLOT", color=1)
    doc.layers.add("KBS-LEVELS", color=9)
    xs = [p[0] for p in plan["site"]["plot"]]
    step = max(xs) - min(xs) + 6
    wmap = {w["id"]: w for w in walls}
    for i, l in enumerate(P.levels(plan)):
        ox, lid = i * step, l["id"]
        for k, c in COL.items():
            doc.layers.add(f"{lid}-{k}", color=c)
        msp.add_lwpolyline([(x + ox, y) for x, y in plan["site"]["plot"]], close=True, dxfattribs={"layer": "SITE-PLOT"})
        msp.add_text(f"LEVEL|{lid}|{l['name']}|{l['elevation']}|{l['height']}|{ox}", dxfattribs={"layer": "KBS-LEVELS", "height": 0.25, "insert": (ox, min(p[1] for p in plan["site"]["plot"]) - 1.2)})
        for r in P.rooms(plan, lid):
            msp.add_lwpolyline([(x + ox, y) for x, y in P.room_pts(r)], close=True, dxfattribs={"layer": f"{lid}-ROOM"})
            c = P.room_poly(r).representative_point()
            msp.add_text(f"{r['name']}|{r['type']}", dxfattribs={"layer": f"{lid}-TAG", "height": 0.18, "insert": (c.x + ox, c.y)})
        for w in walls:
            if w["level"] != lid:
                continue
            L = w["len"]
            nx, ny = -(w["b"][1] - w["a"][1]) / L * w["t"] / 2, (w["b"][0] - w["a"][0]) / L * w["t"] / 2
            for s in (1, -1):
                msp.add_line((w["a"][0] + ox + nx * s, w["a"][1] + ny * s), (w["b"][0] + ox + nx * s, w["b"][1] + ny * s), dxfattribs={"layer": f"{lid}-WALL"})
        for o in openings:
            if o["level"] != lid:
                continue
            w = wmap[o["wall"]]
            dx, dy = (w["b"][0] - w["a"][0]) / w["len"], (w["b"][1] - w["a"][1]) / w["len"]
            s0, s1 = o["offset"] - o["width"] / 2, o["offset"] + o["width"] / 2
            msp.add_line((w["a"][0] + dx * s0 + ox, w["a"][1] + dy * s0), (w["a"][0] + dx * s1 + ox, w["a"][1] + dy * s1),
                         dxfattribs={"layer": f"{lid}-{'DOOR' if o['type'] == 'door' else 'WIN'}"})
        for p in (mep or {}).get("points", []):
            if p["level"] == lid:
                msp.add_circle((p["at"][0] + ox, p["at"][1]), 0.08, dxfattribs={"layer": f"{lid}-{p['sys']}"})
                msp.add_text(p["type"], dxfattribs={"layer": f"{lid}-{p['sys']}", "height": 0.08, "insert": (p["at"][0] + ox + 0.1, p["at"][1])})
    doc.saveas(path)


def _poly(e):
    return [(round(p[0], 3), round(p[1], 3)) for p in e.get_points("xy")]


def import_plan(path, base=None):
    """Read a DXF drawn to the layer convention into a plan dict. `base` supplies project/site metadata."""
    doc = ezdxf.readfile(path)
    msp = doc.modelspace()
    plan = dict(base or {})
    plan.setdefault("schema", "kbs-plan/1")
    plan.setdefault("project", {"name": "Imported plan", "occupancy": "A1", "dwelling_units": 1})
    lv = []
    for t in msp.query('TEXT[layer=="KBS-LEVELS"]'):
        f = t.dxf.text.split("|")
        if f[0] == "LEVEL":
            lv.append({"id": f[1], "name": f[2], "elevation": float(f[3]), "height": float(f[4]), "_ox": float(f[5])})
    if not lv:
        ids = sorted({l.dxf.name.rsplit("-", 1)[0] for l in doc.layers if l.dxf.name.endswith("-ROOM")})
        lv = [{"id": i, "name": i, "elevation": 0.45 + 3.15 * n, "height": 3.15, "_ox": 0.0} for n, i in enumerate(ids)]
    warn = []
    plots = [_poly(e) for e in msp.query('LWPOLYLINE[layer=="SITE-PLOT"]')]
    if plots:
        site = plan.setdefault("site", {})
        site["plot"] = [list(p) for p in plots[0]]
        site.setdefault("edges", [])
        if not site["edges"]:
            warn.append("Plot edges have no front/rear/side or road data - add site.edges before running the envelope.")
    else:
        warn.append("No SITE-PLOT polyline found.")
    rooms, opens = [], []
    for l in lv:
        ox, lid = l["_ox"], l["id"]
        tags = [(t.dxf.text, Point(t.dxf.insert.x - ox, t.dxf.insert.y)) for t in msp.query(f'TEXT[layer=="{lid}-TAG"]')]
        for n, e in enumerate(msp.query(f'LWPOLYLINE[layer=="{lid}-ROOM"]')):
            pts = [(round(x - ox, 3), y) for x, y in _poly(e)]
            poly = Polygon(pts)
            tag = next((t for t, p in tags if poly.contains(p)), None)
            name, typ = (tag.split("|") + ["room"])[:2] if tag else (f"Room {n + 1}", "room")
            if not tag:
                warn.append(f"{lid}: a room has no tag text inside it - named '{name}'.")
            r = {"id": f"{lid}-{n + 1:02d}", "name": name, "type": typ.strip().lower(), "level": lid}
            x0, y0, x1, y1 = poly.bounds
            if len(pts) == 4 and abs(poly.area - (x1 - x0) * (y1 - y0)) < 1e-6:
                r["rect"] = [x0, y0, round(x1 - x0, 3), round(y1 - y0, 3)]
            else:
                r["polygon"] = [list(p) for p in pts]
            rooms.append(r)
        for kind, typ in (("DOOR", "door"), ("WIN", "window")):
            for e in msp.query(f'LINE[layer=="{lid}-{kind}"]'):
                a, b = e.dxf.start, e.dxf.end
                opens.append({"type": typ, "level": lid, "at": [round((a.x + b.x) / 2 - ox, 3), round((a.y + b.y) / 2, 3)],
                              "width": round(math.dist((a.x, a.y), (b.x, b.y)), 3)})
        l.pop("_ox")
    plan["levels"], plan["rooms"], plan["openings"] = lv, rooms, opens
    return plan, warn
