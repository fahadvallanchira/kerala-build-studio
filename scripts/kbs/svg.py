"""Minimal SVG drafting for plans, site plans and service overlays (north = up)."""
from __future__ import annotations
import math
from . import BANNER
from . import plan as P

S = 42  # px per metre


class Sheet:
    def __init__(self, bounds, title, subtitle="", legend=None, pad=1.6):
        self.x0, self.y0, self.x1, self.y1 = bounds
        self.pad, self.title, self.subtitle, self.legend = pad, title, subtitle, legend or []
        self.el = []

    def X(self, x):
        return round((x - self.x0 + self.pad) * S, 1)

    def Y(self, y):
        return round((self.y1 - y + self.pad) * S, 1)

    def line(self, a, b, color="#111", w=1.0, dash=None, cap="butt"):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.el.append(f'<line x1="{self.X(a[0])}" y1="{self.Y(a[1])}" x2="{self.X(b[0])}" y2="{self.Y(b[1])}" '
                       f'stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}"{d}/>')

    def poly(self, pts, fill="none", color="#111", w=1.0, dash=None, close=True, opacity=1.0):
        p = " ".join(f"{self.X(x)},{self.Y(y)}" for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ""
        tag = "polygon" if close else "polyline"
        self.el.append(f'<{tag} points="{p}" fill="{fill}" fill-opacity="{opacity}" stroke="{color}" stroke-width="{w}"{d}/>')

    def text(self, at, s, size=11, color="#111", anchor="middle", bold=False, rot=0):
        x, y = self.X(at[0]), self.Y(at[1])
        r = f' transform="rotate({rot} {x} {y})"' if rot else ""
        s = str(s).replace("&", "&amp;").replace("<", "&lt;")
        self.el.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
                       f'font-family="Arial,Helvetica,sans-serif" font-weight="{"700" if bold else "400"}"{r}>{s}</text>')

    def sym(self, at, shape="circle", color="#c00", label="", r=0.11):
        x, y, rr = self.X(at[0]), self.Y(at[1]), r * S
        if shape == "square":
            self.el.append(f'<rect x="{x - rr}" y="{y - rr}" width="{2 * rr}" height="{2 * rr}" fill="{color}" stroke="#fff" stroke-width="0.6"/>')
        elif shape == "tri":
            self.el.append(f'<polygon points="{x},{y - rr * 1.2} {x - rr},{y + rr} {x + rr},{y + rr}" fill="{color}" stroke="#fff" stroke-width="0.6"/>')
        elif shape == "ring":
            self.el.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
        else:
            self.el.append(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{color}" stroke="#fff" stroke-width="0.6"/>')
        if label:
            self.el.append(f'<text x="{x + rr + 2}" y="{y + 3}" font-size="7.5" fill="{color}" font-family="Arial,sans-serif">{label}</text>')

    def render(self):
        w = (self.x1 - self.x0 + 2 * self.pad) * S
        legend_h = 16 * len(self.legend) + (10 if self.legend else 0)
        h = (self.y1 - self.y0 + 2 * self.pad) * S + 64 + legend_h
        base = (self.y1 - self.y0 + 2 * self.pad) * S
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">',
               f'<rect width="{w:.0f}" height="{h:.0f}" fill="#fff"/>'] + self.el
        # north arrow
        nx, ny = w - 36, 44
        out.append(f'<polygon points="{nx},{ny - 26} {nx - 8},{ny} {nx},{ny - 6} {nx + 8},{ny}" fill="#111"/>'
                   f'<text x="{nx}" y="{ny + 14}" font-size="11" text-anchor="middle" font-family="Arial">N</text>')
        y = base + 8
        for shape, color, label in self.legend:
            cx = 22
            if shape == "square":
                out.append(f'<rect x="{cx - 5}" y="{y - 5}" width="10" height="10" fill="{color}"/>')
            elif shape == "tri":
                out.append(f'<polygon points="{cx},{y - 6} {cx - 5},{y + 5} {cx + 5},{y + 5}" fill="{color}"/>')
            elif shape == "ring":
                out.append(f'<circle cx="{cx}" cy="{y}" r="5" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
            elif shape == "line":
                out.append(f'<line x1="{cx - 8}" y1="{y}" x2="{cx + 8}" y2="{y}" stroke="{color}" stroke-width="2"/>')
            elif shape == "dash":
                out.append(f'<line x1="{cx - 8}" y1="{y}" x2="{cx + 8}" y2="{y}" stroke="{color}" stroke-width="2" stroke-dasharray="4 3"/>')
            else:
                out.append(f'<circle cx="{cx}" cy="{y}" r="5" fill="{color}"/>')
            out.append(f'<text x="{cx + 14}" y="{y + 4}" font-size="11" font-family="Arial">{label}</text>')
            y += 16
        ty = base + legend_h + 18
        out.append(f'<text x="14" y="{ty}" font-size="15" font-weight="700" font-family="Arial">{self.title}</text>')
        out.append(f'<text x="14" y="{ty + 16}" font-size="10.5" font-family="Arial" fill="#444">{self.subtitle}</text>')
        out.append(f'<text x="14" y="{ty + 32}" font-size="9.5" font-family="Arial" fill="#b00020" font-weight="700">{BANNER}</text>')
        out.append("</svg>")
        return "\n".join(out)


def level_bounds(plan, lid):
    b = P.footprint(plan, lid, ("walled", "semi", "open")).bounds
    return b if b else (0, 0, 1, 1)


def draw_level(plan, walls, openings, lid, title, subtitle="", legend=None, labels=True, light=False):
    """Architectural base for one level. light=True greys the base for service overlays."""
    sh = Sheet(level_bounds(plan, lid), title, subtitle, legend)
    ink = "#9a9a9a" if light else "#111"
    for r in P.rooms(plan, lid):
        enc = P.enclosure(r)
        fill = "#f3f6fa" if enc == "walled" else "#f7f3e8" if enc == "semi" else "#eef5ea"
        sh.poly(P.room_pts(r), fill=fill, color="#c9c9c9", w=0.5, dash="3 3" if enc != "walled" else None)
    wmap = {w["id"]: w for w in walls}
    for w in walls:
        if w["level"] != lid:
            continue
        sh.line(w["a"], w["b"], color=ink if w["kind"] != "parapet" else "#888",
                w=max(w["t"] * S, 2.2), cap="square")
    for o in openings:
        if o["level"] != lid:
            continue
        w = wmap[o["wall"]]
        dx, dy = (w["b"][0] - w["a"][0]) / w["len"], (w["b"][1] - w["a"][1]) / w["len"]
        c = (w["a"][0] + dx * o["offset"], w["a"][1] + dy * o["offset"])
        h = o["width"] / 2
        p, q = (c[0] - dx * h, c[1] - dy * h), (c[0] + dx * h, c[1] + dy * h)
        sh.line(p, q, color="#fff", w=w["t"] * S + 1.5)
        if o["type"] == "door":
            sh.line(p, (p[0] - dy * o["width"], p[1] + dx * o["width"]), color=ink, w=1.1)
            x, y, rr = sh.X(p[0]), sh.Y(p[1]), o["width"] * S
            ex, ey = sh.X(p[0] - dy * o["width"]), sh.Y(p[1] + dx * o["width"])
            qx, qy = sh.X(q[0]), sh.Y(q[1])
            sweep = 1 if ((qx - x) * (ey - y) - (qy - y) * (ex - x)) < 0 else 0
            sh.el.append(f'<path d="M {qx} {qy} A {rr} {rr} 0 0 {sweep} {ex} {ey}" fill="none" stroke="{ink}" stroke-width="0.6"/>')
        elif o["type"] in ("window", "ventilator"):
            sh.line(p, q, color=ink, w=0.8)
            off = w["t"] / 2.6
            for sgn in (1, -1):
                sh.line((p[0] - dy * off * sgn, p[1] + dx * off * sgn), (q[0] - dy * off * sgn, q[1] + dx * off * sgn), color=ink, w=0.6)
        if labels and not light:
            sh.text((c[0] - dy * 0.32, c[1] + dx * 0.32), o["tag"], size=7, color="#555")
    if labels:
        for r in P.rooms(plan, lid):
            poly = P.room_poly(r)
            c = poly.representative_point() if "polygon" in r else poly.centroid
            col = "#777" if light else "#111"
            small = poly.area < 6.5
            sh.text((c.x, c.y + (0.12 if not small else 0)), r["name"].upper(), size=7 if small else 9.5, color=col, bold=not light)
            if "rect" in r and not small and not light:
                sh.text((c.x, c.y - 0.22), f"{P.ft_in(r['rect'][2])} x {P.ft_in(r['rect'][3])}", size=8, color="#333")
                sh.text((c.x, c.y - 0.50), f"{poly.area:.1f} sq m", size=7.5, color="#666")
        x0, y0, x1, y1 = level_bounds(plan, lid)
        sh.line((x0, y0 - 0.75), (x1, y0 - 0.75), color="#555", w=0.6)
        sh.text(((x0 + x1) / 2, y0 - 1.05), f"{(x1 - x0) * 1000:.0f}", size=9, color="#333")
        sh.line((x0 - 0.75, y0), (x0 - 0.75, y1), color="#555", w=0.6)
        sh.text((x0 - 0.95, (y0 + y1) / 2), f"{(y1 - y0) * 1000:.0f}", size=9, color="#333", rot=-90)
    return sh


def draw_site(plan, yards=None, envelope=None, title="SITE PLAN", subtitle=""):
    plot = plan["site"]["plot"]
    xs, ys = [p[0] for p in plot], [p[1] for p in plot]
    sh = Sheet((min(xs), min(ys), max(xs), max(ys)), title, subtitle,
               legend=[("dash", "#0a7", "Buildable envelope after KMBR yards (average values)"),
                       ("line", "#111", "Plot boundary"), ("square", "#b9c7d8", "Building footprint (all floors)")], pad=2.4)
    sh.poly(plot, fill="#fbfbf7", color="#111", w=2)
    if envelope:
        sh.poly(envelope, color="#0a7", w=1.6, dash="7 4")
    fp = P.footprint(plan)
    if not fp.is_empty:
        for g in getattr(fp, "geoms", [fp]):
            sh.poly(list(g.exterior.coords)[:-1], fill="#b9c7d8", color="#345", w=1.2, opacity=0.85)
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    for e in P.plot_edges(plan):
        mx, my = (e["a"][0] + e["b"][0]) / 2, (e["a"][1] + e["b"][1]) / 2
        ox, oy = mx - cx, my - cy
        n = math.hypot(ox, oy) or 1
        lab = e["kind"].upper()
        if e["road"]:
            lab = f"ROAD - {e['road'].get('name', '')} ({e['road']['width']} m, {e['road'].get('class', '')})"
        horiz = abs(e["b"][0] - e["a"][0]) >= abs(e["b"][1] - e["a"][1])
        sh.text((mx + ox / n * 1.2, my + oy / n * 1.2), f"{lab} - {e['length']:.2f} m", size=10, bold=True, rot=0 if horiz else -90)
        if yards:
            y = next((v for v in yards if v["i"] == e["i"]), None)
            if y and y.get("min") is not None:
                sh.text((mx - ox / n * 0.55, my - oy / n * 0.55), f"min {y['min']:.2f} / avg {y['avg']:.2f}", size=8.5,
                        color="#0a5a8a", rot=0 if horiz else -90)
    sym = {"well": ("ring", "#06c"), "septic_tank": ("square", "#7a4a12"), "soak_pit": ("ring", "#7a4a12"),
           "rwh_tank": ("square", "#06c"), "gate": ("tri", "#111"), "oht": ("square", "#09a")}
    for f in plan["site"].get("features", []):
        shp, col = sym.get(f["type"], ("circle", "#555"))
        sh.sym(f["at"], shp, col, f["type"].replace("_", " "), r=0.3)
    return sh
