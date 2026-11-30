"""Rule-based furniture blocking for the 3D/VR model and interior quantities for the BOQ."""
from __future__ import annotations
from . import plan as P

SIDES = {"S": (0, 1), "E": (-1, 0), "W": (1, 0), "N": (0, -1)}


def _sides(r, openings, walls):
    x0, y0, x1, y1 = P.room_poly(r).bounds
    wmap = {w["id"]: w for w in walls}
    info = {k: {"door": 0, "window": 0} for k in SIDES}
    for o in openings:
        if o["level"] != r["level"]:
            continue
        w = wmap[o["wall"]]
        t = o["offset"] / w["len"]
        cx, cy = w["a"][0] + (w["b"][0] - w["a"][0]) * t, w["a"][1] + (w["b"][1] - w["a"][1]) * t
        if not (x0 - 0.05 <= cx <= x1 + 0.05 and y0 - 0.05 <= cy <= y1 + 0.05):
            continue
        k = "S" if abs(cy - y0) < 0.05 else "N" if abs(cy - y1) < 0.05 else "W" if abs(cx - x0) < 0.05 else "E" if abs(cx - x1) < 0.05 else None
        if k:
            info[k]["door" if o["type"] in ("door", "opening") else "window"] += 1
    return (x0, y0, x1, y1), info


def _against(b, side, depth, length, gap=0.08):
    """Centre + (sx, sy) of a block of plan size length x depth placed against a side."""
    x0, y0, x1, y1 = b
    if side == "S":
        return ((x0 + x1) / 2, y0 + gap + depth / 2), (length, depth)
    if side == "N":
        return ((x0 + x1) / 2, y1 - gap - depth / 2), (length, depth)
    if side == "W":
        return (x0 + gap + depth / 2, (y0 + y1) / 2), (depth, length)
    return (x1 - gap - depth / 2, (y0 + y1) / 2), (depth, length)


def _len(b, side):
    return (b[2] - b[0]) if side in "SN" else (b[3] - b[1])


def layout(plan, walls, openings):
    items, qty = [], {"kitchen_counter_rm": 0.0, "wardrobe_sqm": 0.0, "tv_units": 0, "beds": 0, "sofas": 0, "dining_sets": 0,
                      "desks": 0, "false_ceiling_sqm": 0.0, "vanity": 0}

    def add(r, kind, c, size, h, mat, z0=0.0):
        items.append({"room": r["id"], "level": r["level"], "kind": kind, "at": [round(c[0], 3), round(c[1], 3)],
                      "size": [round(size[0], 3), round(size[1], 3), h], "z0": z0, "mat": mat})

    for r in plan["rooms"]:
        if "rect" not in r:
            continue
        b, info = _sides(r, openings, walls)
        t = r["type"]
        free = [k for k in ("S", "E", "W", "N") if info[k]["door"] == 0]
        solid = [k for k in free if info[k]["window"] == 0] or free
        cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        area = (b[2] - b[0]) * (b[3] - b[1])
        opp = {"S": "N", "N": "S", "E": "W", "W": "E"}
        if "bedroom" in t and free:
            s = (solid or free)[0]
            c, sz = _against(b, s, 2.05, 1.8 if area > 11 else 1.5)
            add(r, "bed", c, sz, 0.5, "fabric")
            hc, hs = _against(b, s, 0.08, sz[0] if s in "SN" else sz[1], gap=0.02)
            add(r, "headboard", hc, hs, 1.1, "wood")
            others = [k for k in solid if k != s and k != opp[s]] or [k for k in free if k != s]
            if others:
                wl = min(2.4, _len(b, others[0]) - 1.0)
                if wl >= 1.2:
                    c, sz = _against(b, others[0], 0.6, wl)
                    add(r, "wardrobe", c, sz, 2.1, "wood_dark")
                    qty["wardrobe_sqm"] += wl * 2.1
            qty["beds"] += 1
            qty["false_ceiling_sqm"] += area * 0.4
        elif t in ("living", "family") and free:
            s = max(solid or free, key=lambda k: _len(b, k))
            c, sz = _against(b, s, 0.9, min(2.2, _len(b, s) - 0.8))
            add(r, "sofa", c, sz, 0.8, "fabric_dark")
            c2, sz2 = _against(b, opp[s], 0.4, 1.8)
            add(r, "tv_unit", c2, sz2, 0.5, "wood_dark")
            add(r, "tv", (c2[0], c2[1]), (1.3, 0.06) if opp[s] in "SN" else (0.06, 1.3), 0.75, "black", z0=0.9)
            add(r, "coffee_table", (cx, cy), (1.0, 0.6), 0.4, "wood")
            qty["sofas"] += 1
            qty["tv_units"] += 1
            qty["false_ceiling_sqm"] += area * 0.6
        elif t == "dining":
            longx = (b[2] - b[0]) >= (b[3] - b[1])
            add(r, "dining_table", (cx, cy), (1.8, 0.9) if longx else (0.9, 1.8), 0.75, "wood")
            for i in (-0.6, 0, 0.6):
                for sgn in (-1, 1):
                    add(r, "chair", (cx + i, cy + sgn * 0.75) if longx else (cx + sgn * 0.75, cy + i), (0.45, 0.45), 0.45, "fabric")
            qty["dining_sets"] += 1
            qty["false_ceiling_sqm"] += area * 0.5
        elif t == "kitchen" and free:
            s = max(free, key=lambda k: _len(b, k))
            L1 = _len(b, s) - 0.2
            c, sz = _against(b, s, 0.6, L1)
            add(r, "counter", c, sz, 0.85, "stone")
            add(r, "wall_cabinet", c, sz if s in "EW" else (sz[0], 0.35), 0.7, "wood", z0=1.45) if s in "SN" else add(r, "wall_cabinet", c, (0.35, sz[1]), 0.7, "wood", z0=1.45)
            qty["kitchen_counter_rm"] += L1
            adj = [k for k in free if k not in (s, opp[s])]
            if adj:
                L2 = _len(b, adj[0]) - 1.4
                if L2 > 0.9:
                    c, sz = _against(b, adj[0], 0.6, L2)
                    add(r, "counter", c, sz, 0.85, "stone")
                    qty["kitchen_counter_rm"] += L2
        elif t == "office" and free:
            s = (solid or free)[0]
            c, sz = _against(b, s, 0.6, 1.4)
            add(r, "desk", c, sz, 0.75, "wood")
            n = SIDES[s]
            add(r, "chair", (c[0] + n[0] * 0.7, c[1] + n[1] * 0.7), (0.5, 0.5), 0.5, "black")
            qty["desks"] += 1
        elif t in P.TOILET_TYPES:
            qty["vanity"] += 1
        elif t in P.PARKING_TYPES:
            longx = (b[2] - b[0]) >= (b[3] - b[1])
            add(r, "car", (cx, cy), (4.4, 1.8) if longx else (1.8, 4.4), 0.9, "car", z0=0.25)
            add(r, "car_cabin", (cx, cy), (2.4, 1.6) if longx else (1.6, 2.4), 0.55, "glass_dark", z0=1.15)
        elif t == "sitout":
            for dx in (-0.5, 0.5):
                add(r, "chair", (cx + dx, cy), (0.55, 0.55), 0.45, "wood")
    return {"items": items, "quantities": {k: round(v, 2) for k, v in qty.items()}}
