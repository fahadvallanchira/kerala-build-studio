"""Quantity take-off from plan.json and a priced BOQ workbook (formulas live in the sheet)."""
from __future__ import annotations
import csv
import math
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from . import ROOT
from . import plan as P

PARAMS = {"slab_t": 0.12, "contingency_pct": 5.0, "gst_pct": 18.0, "cess_pct": 1.0, "professional_fee_pct": 5.0,
          "soft_furnishing_pct": 8.0, "include_ac": True, "include_interiors": True, "include_external": True}


def load_rates(path=None):
    path = path or ROOT / "rates" / "kerala_rates.csv"
    with open(path, newline="") as f:
        return {r["code"]: {**r, "rate": float(r["rate"])} for r in csv.DictReader(f)}


def takeoff(plan, walls, openings, mep, interiors, structure, landscape=None):
    par = {**PARAMS, **plan.get("estimate", {})}
    a = P.areas(plan)
    lv = P.levels(plan)
    gf = lv[0]["id"]
    wmap = {w["id"]: w for w in walls}
    op_area = {"ext": 0.0, "int": 0.0}
    for o in openings:
        k = "ext" if wmap[o["wall"]]["kind"] == "ext" else "int"
        op_area[k] += o["width"] * o["height"]
    ext = [w for w in walls if w["kind"] == "ext"]
    inn = [w for w in walls if w["kind"] == "int"]
    parap = [w for w in walls if w["kind"] == "parapet"]
    ext_face = sum(w["len"] * w["h"] for w in ext) - op_area["ext"]
    int_face = sum(w["len"] * w["h"] for w in inn) - op_area["int"]
    par_face = sum(w["len"] * w["h"] for w in parap)
    top_roof = a["levels"][lv[-1]["id"]]["built_up"]
    roof_par = P.footprint(plan, lv[-1]["id"]).length * plan.get("roof", {}).get("parapet", 1.2)
    gf_len = sum(w["len"] for w in walls if w["level"] == gf and w["kind"] != "parapet")
    all_len = sum(w["len"] for w in walls if w["kind"] != "parapet")
    ncol = structure["columns"]["count_estimate"]
    foot_a = structure["footing"]["area_m2"]
    rcc = {"slab": a["built_up"] * par["slab_t"], "beam": all_len * 0.23 * 0.30 * 0.6 + gf_len * 0.23 * 0.30,
           "lintel": sum((o["width"] + 0.3) * 0.23 * 0.15 for o in openings),
           "column": ncol * 0.23 * 0.38 * (a["height"] + 1.2), "footing": ncol * foot_a * 0.40,
           "stair": 1.6 * max(0, len(lv) - 1)}
    steel = rcc["slab"] * 85 + (rcc["beam"] + rcc["lintel"]) * 140 + rcc["column"] * 180 + rcc["footing"] * 70 + rcc["stair"] * 100
    floor_dry = sum(P.room_poly(r).area for r in plan["rooms"] if P.enclosure(r) != "open" and r["type"] not in P.WET_TYPES and r["type"] != "stair" or r["type"] == "stair" and r["level"] == gf)
    floor_wet = sum(P.room_poly(r).area for r in plan["rooms"] if r["type"] in P.WET_TYPES)
    toilets = [r for r in plan["rooms"] if r["type"] in P.TOILET_TYPES]
    dado = sum(P.room_poly(r).length * 2.1 for r in toilets) + sum(P.room_poly(r).length * 0.6 for r in plan["rooms"] if r["type"] in ("kitchen", "work_area"))
    terr = sum(P.room_poly(r).area for r in plan["rooms"] if P.enclosure(r) == "open")
    doors = [o for o in openings if o["type"] == "door"]
    wins = [o for o in openings if o["type"] in ("window", "ventilator")]
    troom = set()
    for o in doors:
        w = wmap[o["wall"]]
        for r in toilets:
            if w in P.room_walls(r, walls):
                troom.add(o["tag"])
    main = 1 if doors else 0
    e = mep["electrical"]["counts"]
    pl = mep["plumbing"]
    hv = mep["hvac"]
    iq = interiors["quantities"]
    plot = P.plot_poly(plan)
    site = plan["site"]
    q = {
        "C01": a["plot_area"],
        "C02": ncol * foot_a * 1.5 + gf_len * 0.6 * 0.6,
        "C03": ncol * foot_a * 0.10 + a["levels"][gf]["built_up"] * 0.075,
        "C04": gf_len * 0.45 * 0.60,
        "C05": sum(rcc.values()), "C06": steel,
        "C07": a["built_up"] + (rcc["beam"] / (0.23 * 0.30)) * 0.83 + rcc["column"] / (0.23 * 0.38) * 1.22,
        "C08": sum(w["len"] * w["h"] * w["t"] for w in ext) - op_area["ext"] * P.T_EXT,
        "C09": int_face + par_face + roof_par,
        "C10": a["levels"][gf]["built_up"] * max(0.15, lv[0]["elevation"] - 0.15),
        "C11": 2 * int_face + ext_face + 2 * par_face + roof_par,
        "C12": ext_face + roof_par,
        "C13": a["built_up"],
        "C14": 2 * int_face + ext_face + a["built_up"] - dado,
        "C15": ext_face + 2 * par_face + 2 * roof_par,
        "C16": floor_dry, "C17": floor_wet, "C18": dado,
        "C20": main, "C21": max(0, len(doors) - main - len(troom)), "C22": len(troom),
        "C23": sum(o["width"] * o["height"] for o in wins),
        "C24": floor_wet + terr + top_roof,
        "C25": 9.0 * max(0, len(lv) - 1), "C28": terr + top_roof,
        "E01": e["light"] + e["fan"] + e["exhaust"], "E02": e["s6"], "E03": e["s16"], "E04": e["ac"] + e["geyser"],
        "E05": len(lv), "E06": 1, "E08": e["ev"],
        "P01": pl["toilets"], "P02": pl["toilets"], "P03": sum(1 for f in pl["fixtures"] if f["fixture"] == "sink"),
        "P04": pl["oht_litres"], "P05": pl["sump_litres"], "P06": 1, "P07": 1, "P08": 1,
        "P09": site.get("rwh_tank_litres", 0), "P10": 1, "P11": max(100, 25 * pl["occupants"]),
        "H01": hv["total_tr"] if par["include_ac"] else 0, "H02": e["exhaust"],
        "X01": plot.length if par["include_external"] else 0, "X02": 1 if par["include_external"] else 0,
        "X03": site.get("paved_area", 0) if (par["include_external"] and not landscape) else 0,
    }
    if landscape and par.get("include_landscape", True):
        la = landscape["areas"]
        kinds = {}
        for t in landscape["trees"]:
            kinds[t["kind"]] = kinds.get(t["kind"], 0) + 1
        q.update({"L01": la["lawn"], "L02": la["planting_beds"] + la["kitchen_garden"], "L03": kinds.get("tree", 0), "L04": kinds.get("palm", 0),
                  "L05": len(landscape["screen"]), "L06": len(landscape["shrubs"]), "L07": la["driveway_permeable_pavers"], "L08": la["plinth_apron_paved"],
                  "L09": len(landscape["lights"]), "L10": len(landscape["taps"]), "L11": len(landscape["drains"]),
                  "L12": round((la["lawn"] + la["planting_beds"] + la["kitchen_garden"]) * 0.15, 1)})
    if par["include_interiors"]:
        q.update({"I01": iq["kitchen_counter_rm"], "I02": iq["wardrobe_sqm"], "I03": iq["tv_units"], "I04": iq["false_ceiling_sqm"],
                  "I05": e["light"], "I06": e["fan"], "I07": iq["beds"], "I08": iq["sofas"], "I09": iq["dining_sets"], "I10": iq["desks"], "I11": iq["vanity"]})
    return {k: round(v, 2) for k, v in q.items()}, par, {"rcc_m3": {k: round(v, 2) for k, v in rcc.items()}, "steel_kg": round(steel)}


def price(q, rates, par, plan):
    rows, sec = [], {}
    for code, r in rates.items():
        qty = q.get(code, 0)
        if not qty:
            continue
        amt = qty * r["rate"]
        rows.append({"code": code, "section": r["section"], "description": r["description"], "unit": r["unit"], "qty": qty, "rate": r["rate"], "amount": round(amt)})
        sec[r["section"]] = sec.get(r["section"], 0) + amt
    if "F Interiors" in sec:
        sf = sec["F Interiors"] * par["soft_furnishing_pct"] / 100
        rows.append({"code": "I12", "section": "F Interiors", "description": f"Soft furnishings and decor ({par['soft_furnishing_pct']} % of interiors)", "unit": "ls", "qty": 1, "rate": round(sf), "amount": round(sf)})
        sec["F Interiors"] += sf
    a = P.areas(plan)
    build = sum(v for k, v in sec.items() if k[0] in "ABCD")
    works = sum(sec.values())
    cont = works * par["contingency_pct"] / 100
    gst = (works + cont) * par["gst_pct"] / 100
    cess = build * par["cess_pct"] / 100
    fee = build * par["professional_fee_pct"] / 100
    bud = plan["project"].get("budget_inr", {})
    return {"rows": rows, "sections": {k: round(v) for k, v in sorted(sec.items())}, "building_cost": round(build), "works_total": round(works),
            "contingency": round(cont), "gst": round(gst), "cess": round(cess), "professional_fee": round(fee),
            "grand_total": round(works + cont + gst + cess + fee),
            "rate_per_sqft_building": round(build / a["built_up_sqft"]), "built_up_sqft": a["built_up_sqft"],
            "budget": bud,
            "budget_check": {
                "construction": None if not bud.get("construction") else {"budget": bud["construction"], "estimate": round(build + sec.get("E External", 0) + sec.get("G Landscape", 0)),
                                                                        "over": round(build + sec.get("E External", 0) + sec.get("G Landscape", 0) - bud["construction"])},
                "interior": None if not bud.get("interior") else {"budget": bud["interior"], "estimate": round(sec.get("F Interiors", 0)),
                                                                  "over": round(sec.get("F Interiors", 0) - bud["interior"])}}}


def workbook(pr, par, plan, path, extra):
    wb = Workbook()
    ws = wb.active
    ws.title = "BOQ"
    hdr = PatternFill("solid", fgColor="1F2A44")
    secf = PatternFill("solid", fgColor="E8ECF4")
    thin = Side(style="thin", color="BBBBBB")
    ws.append([f"Bill of quantities - {plan['project']['name']}"])
    ws["A1"].font = Font(bold=True, size=14)
    ws.append(["PRELIMINARY ESTIMATE. Rates are unverified placeholders (rates/kerala_rates.csv) - replace with PRICE/DSR + cost index or contractor quotes before use."])
    ws["A2"].font = Font(color="B00020", bold=True)
    ws.append([])
    ws.append(["Code", "Section", "Description", "Unit", "Qty", "Rate (Rs)", "Amount (Rs)"])
    for c in ws[4]:
        c.font, c.fill, c.alignment = Font(bold=True, color="FFFFFF"), hdr, Alignment(horizontal="center")
    first = {}
    last = {}
    for r in pr["rows"]:
        ws.append([r["code"], r["section"], r["description"], r["unit"], r["qty"], r["rate"], None])
        n = ws.max_row
        ws[f"G{n}"] = f"=ROUND(E{n}*F{n},0)"
        first.setdefault(r["section"], n)
        last[r["section"]] = n
        for c in ws[n]:
            c.border = Border(bottom=thin)
    end = ws.max_row
    for col, w in zip("ABCDEFG", (8, 14, 70, 8, 12, 14, 16)):
        ws.column_dimensions[col].width = w
    for n in range(5, end + 1):
        ws[f"E{n}"].number_format = "#,##0.00"
        ws[f"F{n}"].number_format = "#,##0"
        ws[f"G{n}"].number_format = "#,##0"
    ws.freeze_panes = "A5"

    sm = wb.create_sheet("Summary")
    sm.append([f"Cost summary - {plan['project']['name']}"])
    sm["A1"].font = Font(bold=True, size=14)
    sm.append(["Section", "Amount (Rs)", "% of works"])
    for c in sm[2]:
        c.font, c.fill = Font(bold=True, color="FFFFFF"), hdr
    srow = {}
    for s in pr["sections"]:
        sm.append([s, f"=SUMIF(BOQ!B5:B{end},A{sm.max_row + 1},BOQ!G5:G{end})", None])
        srow[s] = sm.max_row
    a0, a1 = min(srow.values()), max(srow.values())
    sm.append(["Works total", f"=SUM(B{a0}:B{a1})", None])
    wt = sm.max_row
    for n in range(a0, a1 + 1):
        sm[f"C{n}"] = f"=B{n}/B{wt}"
        sm[f"C{n}"].number_format = "0.0%"
    sm.append([])
    sm.append(["Assumption", "Value"])
    p0 = sm.max_row + 1
    for k, lab in (("contingency_pct", "Contingency %"), ("gst_pct", "GST % (confirm whether contractor rates include GST)"),
                   ("cess_pct", "Building & other construction workers welfare cess % (confirm)"), ("professional_fee_pct", "Professional fees %")):
        sm.append([lab, par[k]])
        sm[f"B{sm.max_row}"].fill = PatternFill("solid", fgColor="FFF7D6")
        sm[f"B{sm.max_row}"].font = Font(color="0000FF")
    bsum = "+".join(f"B{srow[s]}" for s in srow if s[0] in "ABCD") or "0"
    sm.append([])
    sm.append(["Building cost (civil + services)", f"={bsum}"])
    bc = sm.max_row
    sm.append(["Contingency", f"=B{wt}*B{p0}/100"])
    sm.append(["GST", f"=(B{wt}+B{bc + 1})*B{p0 + 1}/100"])
    sm.append(["Welfare cess", f"=B{bc}*B{p0 + 2}/100"])
    sm.append(["Professional fees", f"=B{bc}*B{p0 + 3}/100"])
    sm.append(["GRAND TOTAL", f"=B{wt}+SUM(B{bc + 1}:B{bc + 4})"])
    sm[f"A{sm.max_row}"].font = sm[f"B{sm.max_row}"].font = Font(bold=True, size=12)
    sm.append(["Built-up area (sq ft)", pr["built_up_sqft"]])
    sm.append(["Building cost per sq ft", f"=B{bc}/B{sm.max_row}"])
    for n in range(3, sm.max_row + 1):
        if n < p0 or n > p0 + 3:
            sm[f"B{n}"].number_format = "#,##0"
    sm.column_dimensions["A"].width = 62
    sm.column_dimensions["B"].width = 18
    sm.column_dimensions["C"].width = 12

    qs = wb.create_sheet("Quantities basis")
    qs.append(["Item", "Value", "Note"])
    for c in qs[1]:
        c.font = Font(bold=True)
    for k, v in extra["rcc_m3"].items():
        qs.append([f"RCC {k} (cu m)", v, "rule-of-thumb sizing from structure.json"])
    qs.append(["Steel (kg)", extra["steel_kg"], "slab 85, beam 140, column 180, footing 70 kg per cu m"])
    for k, v in P.areas(plan).items():
        if not isinstance(v, dict):
            qs.append([k, v, ""])
    qs.column_dimensions["A"].width = 28
    qs.column_dimensions["C"].width = 60
    wb.save(path)


def report(pr, plan):
    L = [f"# Cost estimate summary - {plan['project']['name']}", "",
         "> **Rates are unverified placeholders.** They are indicative Kerala market-style rates entered by hand, not PWD/PRICE schedule rates. "
         "Replace `rates/kerala_rates.csv` with current quotes or DSR + cost index before showing a client a number.", "",
         "| Section | Amount (Rs) |", "|---|---:|"]
    L += [f"| {k} | {v:,} |" for k, v in pr["sections"].items()]
    L += [f"| **Works total** | **{pr['works_total']:,}** |", f"| Contingency | {pr['contingency']:,} |", f"| GST | {pr['gst']:,} |",
          f"| Welfare cess | {pr['cess']:,} |", f"| Professional fees | {pr['professional_fee']:,} |", f"| **Grand total** | **{pr['grand_total']:,}** |", "",
          f"Building cost (civil + services, before tax): **Rs {pr['building_cost']:,}** = **Rs {pr['rate_per_sqft_building']:,} per sq ft** on {pr['built_up_sqft']:,} sq ft.", ""]
    for k, v in pr["budget_check"].items():
        if v:
            L.append(f"- {k.title()} budget Rs {v['budget']:,} vs estimate Rs {v['estimate']:,}: **{'OVER by Rs ' + format(v['over'], ',') if v['over'] > 0 else 'within budget'}**")
    L += ["", "## Cost review (Gate G4)", "", "- [ ] Rates replaced / confirmed", "- [ ] Scope inclusions and exclusions agreed with client",
          "- [ ] Over-budget items resolved (value engineering options listed)", "", "Signed: ____________________  Date: __________"]
    return "\n".join(L)
