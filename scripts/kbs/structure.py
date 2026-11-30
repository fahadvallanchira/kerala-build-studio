"""Preliminary structural sizing (concept stage). Not a design - the structural engineer designs and signs."""
from __future__ import annotations
import math
from . import plan as P

DEF = {"sbc_kn_m2": 150, "zone_factor": 0.16, "R": 3.0, "I": 1.0, "grade": "M25", "steel": "Fe 500D", "live_kn_m2": 2.0,
       "finish_kn_m2": 1.0, "partition_kn_m2": 1.0, "wall_density": 20.0}


def prelim(plan, walls):
    par = {**DEF, **plan.get("structure", {})}
    rows, tmax, spanmax = [], 0.10, 0
    for r in plan["rooms"]:
        if P.enclosure(r) == "open":
            continue
        x0, y0, x1, y1 = P.room_poly(r).bounds
        lx, ly = sorted((x1 - x0, y1 - y0))
        two = ly / lx <= 2
        t = max(0.10, math.ceil((lx / (40 if two else 28) + 0.025) * 100) / 100)
        t = min(t, 0.18)
        tmax, spanmax = max(tmax, t), max(spanmax, lx)
        rows.append({"room": r["name"], "level": r["level"], "lx": round(lx, 2), "ly": round(ly, 2), "type": "two-way" if two else "one-way", "slab_mm": int(t * 1000)})
    a = P.areas(plan)
    w_floor = 25 * tmax + par["finish_kn_m2"] + par["partition_kn_m2"]
    W = 0
    for l in P.levels(plan):
        wl = sum(w["len"] * w["t"] * w["h"] for w in walls if w["level"] == l["id"]) * par["wall_density"]
        W += a["levels"][l["id"]]["built_up"] * (w_floor + 0.25 * par["live_kn_m2"]) + wl
    fp = P.footprint(plan)
    x0, y0, x1, y1 = fp.bounds
    h = a["height"]
    T = 0.09 * h / math.sqrt(min(x1 - x0, y1 - y0))
    Ah = par["zone_factor"] / 2 * par["I"] / par["R"] * 2.5
    Vb = Ah * W
    gf = a["levels"][P.levels(plan)[0]["id"]]["built_up"]
    ncol = max(4, round(gf / 12))
    trib = gf / ncol
    pu = 1.5 * trib * (w_floor + par["live_kn_m2"] + 6.0) * len(P.levels(plan))  # +6 kN/m2 allowance for walls/beams
    ag = pu * 1000 / (0.4 * 25 + 0.67 * 500 * 0.01)  # 1 % steel, mm2
    col = f"230 x {max(300, math.ceil(ag / 230 / 50) * 50)} mm"
    ps = pu / 1.5 * 1.1
    fa = ps / par["sbc_kn_m2"]
    beam_d = max(300, math.ceil(spanmax * 1000 / 12 / 50) * 50)
    return {"params": par, "slabs": rows, "slab_mm": int(tmax * 1000), "max_span_m": round(spanmax, 2),
            "beam": f"230 x {beam_d} mm (span/12)", "columns": {"count_estimate": ncol, "tributary_m2": round(trib, 1), "factored_load_kn": round(pu), "size": col},
            "footing": {"service_load_kn": round(ps), "area_m2": round(fa, 2), "size": f"{math.ceil(math.sqrt(fa) * 10) / 10:.1f} m square isolated footing"},
            "seismic": {"weight_kn": round(W), "period_s": round(T, 2), "Ah": round(Ah, 4), "base_shear_kn": round(Vb)},
            "notes": [
                "Soil investigation is mandatory before foundation design; SBC here is an assumed placeholder. Laterite, filled paddy land and coastal sand behave very differently.",
                "Seismic: Kerala is Zone III (Z = 0.16) under IS 1893 (Part 1):2016. A 2025 revision was published and then withdrawn - the engineer must confirm the edition in force on the design date.",
                "Wind: basic wind speed about 39 m/s for most of Kerala (IS 875 Part 3) - confirm for the site; sloped/truss roofs need uplift checks.",
                "Durability: coastal and high-rainfall exposure - 'severe' exposure cover and M30 may govern within the coastal belt (IS 456 Table 3/5).",
                "Framed RCC with block infill assumed. Load-bearing laterite/block masonry is viable for G+1 with RCC bands - engineer's call.",
                "Ductile detailing to IS 13920 where applicable; bar bending schedule and structural drawings are outside this pre-check."],
            "codes": ["IS 456:2000", "IS 875 (Parts 1-3)", "IS 1893 (Part 1)", "IS 13920", "IS 1904 / IS 2950 (foundations)", "IS 2911 (piles, if needed)", "SP 34"]}


def report(plan, s):
    L = [f"# Structural design basis (preliminary) - {plan['project']['name']}", "",
         "Concept-stage sizing to let the plan, cost and 3D model move. **Not for construction.** The structural engineer of record designs, checks and signs.", "",
         f"- Concrete {s['params']['grade']}, steel {s['params']['steel']}; assumed SBC {s['params']['sbc_kn_m2']} kN/sq m (**placeholder - soil test required**)",
         f"- Slab: {s['slab_mm']} mm governing; longest short-span {s['max_span_m']} m", f"- Beams: {s['beam']}",
         f"- Columns: about {s['columns']['count_estimate']} nos, {s['columns']['size']}, factored load about {s['columns']['factored_load_kn']} kN each",
         f"- Footings: {s['footing']['size']} (service load {s['footing']['service_load_kn']} kN)",
         f"- Seismic weight {s['seismic']['weight_kn']} kN, T = {s['seismic']['period_s']} s, Ah = {s['seismic']['Ah']}, base shear about {s['seismic']['base_shear_kn']} kN", "",
         "## Slab panels", "", "| Room | Level | Lx m | Ly m | Type | Slab mm |", "|---|---|---|---|---|---|"]
    L += [f"| {r['room']} | {r['level']} | {r['lx']} | {r['ly']} | {r['type']} | {r['slab_mm']} |" for r in s["slabs"]]
    L += ["", "## Notes for the engineer", ""] + [f"- {n}" for n in s["notes"]] + ["", "## Codes", ""] + [f"- {c}" for c in s["codes"]]
    return "\n".join(L)
