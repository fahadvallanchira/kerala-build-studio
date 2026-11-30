#!/usr/bin/env python3
"""Kerala Build Studio - deterministic pipeline CLI.

  kbs.py new <name> [--sample]         scaffold projects/<name> with every document template
  kbs.py envelope <name>               RULES BEFORE DESIGN: buildable envelope from plot + roads
  kbs.py import-dxf <name> <file.dxf>  CAD plan -> plan.json (layer convention in docs/)
  kbs.py draw <name>                   walls, floor plans, site plan, area statement, DXF
  kbs.py check <name>                  KMBR compliance report
  kbs.py structure|mep|landscape|interiors|estimate|vr <name>
  kbs.py all <name>                    everything above in order
  kbs.py blender <name> [--quality preview|draft|final|print] [--only living] [--roof sloped_tile] [--time evening]
                                       Blender interior + exterior design: furnished scene, renders, .blend, HD VR model
  kbs.py gate <name> <G0..G5> --by "Ar. Name" [--reg CA/....] [--note ..] [--waive ..]
  kbs.py iterate <name> --note "..."   record another round of changes on the CURRENT stage (stage does not advance)
  kbs.py next <name> --by "<who>"      move to the next stage - only when the user says so
  kbs.py status <name>                 current stage and round, gates, document register
  kbs.py shots <name>                  PNG previews of drawings + screenshots of the 3D model (optional, needs playwright)
  kbs.py ui [--port 8090]              open the visual cockpit (stages, drawings, gates) in a browser
  kbs.py serve <name> [--port 8080]    serve the VR walkthrough on the local network
"""
from __future__ import annotations
import argparse
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kbs import ROOT, admin, compliance, dxf, estimate, interiors, landscape, mep, model3d, structure, svg  # noqa: E402
from kbs import plan as P  # noqa: E402


class Ctx:
    def __init__(self, name):
        self.dir = ROOT / "projects" / name
        if not self.dir.exists():
            raise SystemExit(f"No project at {self.dir}. Run: kbs.py new {name}")
        self.plan_path = self.dir / "03_design" / "plan.json"
        if not self.plan_path.exists():
            raise SystemExit(f"{self.plan_path} missing. Create it (architect-planner) or run import-dxf.")
        self.plan = P.load(self.plan_path)
        self._w = self._o = None

    @property
    def walls(self):
        if self._w is None:
            self._w = P.derive_walls(self.plan)
        return self._w

    @property
    def openings(self):
        if self._o is None:
            self._o = P.place_openings(self.plan, self.walls)
        return self._o

    def out(self, rel, text=None, obj=None):
        f = self.dir / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        if obj is not None:
            f.write_text(json.dumps(obj, indent=1))
        elif text is not None:
            f.write_text(text)
        return f

    def load(self, rel):
        f = self.dir / rel
        return json.loads(f.read_text()) if f.exists() else None


def do_envelope(c):
    env = compliance.envelope(c.plan)
    c.out("03_design/envelope.json", obj=env)
    sh = svg.draw_site({**c.plan, "rooms": []}, envelope=env["envelope_avg"], title="RULES BEFORE DESIGN - BUILDABLE ENVELOPE",
                       subtitle=f"{c.plan['project']['name']} | {env['ruleset']} as amended to {env['as_amended_to']}")
    c.out("03_design/site_envelope.svg", sh.render())
    L = [f"# Rules before design - {c.plan['project']['name']}", "",
         f"Rule set {env['ruleset']} (amendments read to {env['as_amended_to']}), occupancy {env['occupancy']}. "
         "Values are from `rules/kmbr_2019.yaml`; the architect confirms them against the gazette at Gate G1.", "",
         "| Limit | Value |", "|---|---|",
         f"| Plot area | {env['plot_area']} sq m ({env['plot_cents']} cents){' - SMALL PLOT relaxations apply' if env['small_plot'] else ''} |",
         f"| Buildable envelope (average yards) | {env['envelope_avg_area']} sq m |",
         f"| Envelope at absolute minimum yards | {env['envelope_min_area']} sq m |",
         f"| Maximum coverage | {env['max_coverage_pct']} % = {env['max_coverage_area']} sq m |",
         f"| Largest ground floor | **{env['max_ground_floor_area']} sq m** (smaller of coverage and envelope) |",
         f"| FSI | {env['fsi_base']} without fee ({env['fsi_with_fee']} with fee) = {env['max_floor_area_base_fsi']} sq m floor area |",
         f"| Height cap (Rule 24) | {env['height_cap_rule24']} m (single/dual house up to {env['height_exempt']['max_height']} m read as exempt) |",
         f"| Practical G+1 built-up | about {env['practical_two_storey_built_up']} sq m |",
         f"| Self-certified (low-risk) limit | {env['self_certified_limit']} |", "",
         "## Yards required", "", "| Edge | Side | Length m | Minimum m | Average m | Road setback m |", "|---|---|---|---|---|---|"]
    L += [f"| {y['i']} | {y['kind']} | {y['length']:.2f} | {y['min_req']} | {y['avg_req']} | {y['road_setback'] or '-'} |" for y in env["yards_required"]]
    L += ["", "## Design notes", ""] + [f"- {n}" for n in env["notes"]]
    L += ["", "## Gate G1 - architect", "", "- [ ] Rule values confirmed against gazette", "- [ ] Road class / width confirmed from LSG records",
          "- [ ] NOC checklist reviewed (02_site/noc_checklist.md)", "", "Signed: ____________________  Date: __________"]
    c.out("03_design/envelope.md", "\n".join(L))
    print(f"envelope: {env['envelope_avg_area']} sq m buildable, max GF {env['max_ground_floor_area']} sq m, height cap {env['height_cap_rule24']} m")
    return env


def do_draw(c):
    a = P.areas(c.plan)
    c.out("03_design/walls.json", obj={"walls": c.walls, "openings": c.openings})
    env = c.load("03_design/envelope.json") or compliance.envelope(c.plan)
    yards = compliance.measure_yards(c.plan)
    name = c.plan["project"]["name"]
    c.out("03_design/drawings/site_plan.svg", svg.draw_site(c.plan, yards, env["envelope_avg"], "SITE PLAN", f"{name} | plot {a['plot_area']} sq m | coverage {a['coverage_pct']} %").render())
    for l in P.levels(c.plan):
        v = a["levels"][l["id"]]
        sh = svg.draw_level(c.plan, c.walls, c.openings, l["id"], f"{l['name'].upper()} PLAN",
                            f"{name} | built-up {v['built_up']} sq m ({v['built_up'] * P.SQFT:.0f} sq ft) | dims in mm, rooms ft-in on wall centrelines | walls 230 ext / 115 int")
        c.out(f"03_design/drawings/{l['id']}_plan.svg", sh.render())
    dxf.export(c.plan, c.walls, c.openings, c.dir / "03_design" / "drawings" / "plan.dxf", c.load("06_mep/mep.json"))
    L = [f"# Area statement - {name}", "", "| Item | sq m | sq ft |", "|---|---:|---:|", f"| Plot ({a['plot_cents']} cents) | {a['plot_area']} | {a['plot_area'] * P.SQFT:.0f} |"]
    for lid, v in a["levels"].items():
        L.append(f"| {lid} built-up | {v['built_up']} | {v['built_up'] * P.SQFT:.0f} |")
        if v["open_terrace"]:
            L.append(f"| {lid} open terrace (not built-up) | {v['open_terrace']} | {v['open_terrace'] * P.SQFT:.0f} |")
    L += [f"| **Total built-up** | **{a['built_up']}** | **{a['built_up_sqft']}** |", f"| Floor area for FSI | {a['floor_area']} | |",
          f"| Ground coverage | {a['coverage_area']} ({a['coverage_pct']} %) | |", "", f"FSI {a['fsi']} | height {a['height']} m | {a['storeys']} storeys", "",
          "## Room schedule", "", "| Level | Room | Type | Size (centreline) | sq m |", "|---|---|---|---|---:|"]
    for r in c.plan["rooms"]:
        poly = P.room_poly(r)
        size = f"{r['rect'][2]:.2f} x {r['rect'][3]:.2f} m ({P.ft_in(r['rect'][2])} x {P.ft_in(r['rect'][3])})" if "rect" in r else "irregular"
        L.append(f"| {r['level']} | {r['name']} | {r['type']} | {size} | {poly.area:.2f} |")
    L += ["", "## Door / window schedule", "", "| Tag | Type | Level | Width m | Height m | Sill m |", "|---|---|---|---|---|---|"]
    L += [f"| {o['tag']} | {o['type']} | {o['level']} | {o['width']} | {o['height']} | {o['sill']} |" for o in c.openings]
    c.out("03_design/area_statement.md", "\n".join(L))
    print(f"draw: {len(c.walls)} walls, {len(c.openings)} openings, built-up {a['built_up']} sq m ({a['built_up_sqft']} sq ft), coverage {a['coverage_pct']} %")


def do_check(c):
    res = compliance.check(c.plan, landscape=c.load("07b_landscape/landscape.json"))
    c.out("04_compliance/kmbr_report.json", obj=res)
    c.out("04_compliance/kmbr_report.md", compliance.report_md(res, c.plan))
    s = res["summary"]
    print(f"check: {s['FAIL']} FAIL, {s['REVIEW']} REVIEW, {s['PASS']} PASS, {s['INFO']} INFO")
    for r in res["results"]:
        if r["status"] == "FAIL":
            print(f"  FAIL {r['rule']} {r['item']}: required {r['required']}, provided {r['provided']}")
    return res


def do_structure(c):
    s = structure.prelim(c.plan, c.walls)
    c.out("05_structure/structure.json", obj=s)
    c.out("05_structure/structural_design_basis.md", structure.report(c.plan, s))
    print(f"structure: slab {s['slab_mm']} mm, ~{s['columns']['count_estimate']} columns {s['columns']['size']}, base shear ~{s['seismic']['base_shear_kn']} kN")
    return s


def do_mep(c):
    m = mep.build(c.plan, c.walls, c.openings)
    c.out("06_mep/mep.json", obj=m)
    rep = mep.reports(c.plan, m)
    for sysid, folder in (("E", "electrical"), ("P", "plumbing"), ("H", "hvac")):
        c.out(f"06_mep/{folder}/{folder}_design_basis.md", rep[folder])
        for l in P.levels(c.plan):
            c.out(f"06_mep/{folder}/{l['id']}_{folder}_layout.svg", mep.draw(c.plan, c.walls, c.openings, m, sysid, l["id"]))
    e = m["electrical"]
    print(f"mep: {e['connected_load_kw']} kW connected ({e['supply']}), OHT {m['plumbing']['oht_litres']} L, cooling {m['hvac']['total_tr']} TR, {len(m['points'])} points")
    return m


def do_landscape(c):
    d = landscape.build(c.plan)
    c.out("07b_landscape/landscape.json", obj=d)
    c.out("07b_landscape/landscape_plan.svg", landscape.draw(c.plan, d))
    c.out("07b_landscape/landscape_design_basis.md", landscape.report(c.plan, d))
    a = d["areas"]
    print(f"landscape: lawn {a['lawn']} sq m, beds {a['planting_beds']} sq m, {len(d['trees'])} trees, {len(d['screen'])} bamboo clumps, {len(d['shrubs'])} shrubs; "
          f"green cover {a['green_cover_pct_of_plot']} %, permeable {a['permeable_pct']} %")
    return d


def do_interiors(c):
    it = interiors.layout(c.plan, c.walls, c.openings)
    c.out("07_interiors/furniture_layout.json", obj=it)
    print(f"interiors: {len(it['items'])} furniture blocks; {it['quantities']}")
    return it


def do_estimate(c):
    m = c.load("06_mep/mep.json") or do_mep(c)
    it = c.load("07_interiors/furniture_layout.json") or do_interiors(c)
    s = c.load("05_structure/structure.json") or do_structure(c)
    q, par, extra = estimate.takeoff(c.plan, c.walls, c.openings, m, it, s, c.load("07b_landscape/landscape.json") or do_landscape(c))
    pr = estimate.price(q, estimate.load_rates(), par, c.plan)
    c.out("08_estimate/estimate.json", obj={"quantities": q, "params": par, "priced": pr, "basis": extra})
    (c.dir / "08_estimate").mkdir(exist_ok=True)
    estimate.workbook(pr, par, c.plan, c.dir / "08_estimate" / "boq.xlsx", extra)
    _recalc(c.dir / "08_estimate" / "boq.xlsx")
    c.out("08_estimate/estimate_summary.md", estimate.report(pr, c.plan))
    print(f"estimate: works Rs {pr['works_total']:,}; building Rs {pr['rate_per_sqft_building']:,}/sq ft; grand total Rs {pr['grand_total']:,} (PLACEHOLDER RATES)")
    return pr


def _recalc(xlsx):
    """Store computed values in the workbook when LibreOffice is available (viewers that do not calculate show blanks otherwise)."""
    import subprocess
    import tempfile
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        return
    with tempfile.TemporaryDirectory() as t:
        try:
            subprocess.run([exe, "--headless", "--convert-to", "xlsx", "--outdir", t, str(xlsx)], check=True, capture_output=True, timeout=120)
            shutil.copy(Path(t) / xlsx.name, xlsx)
        except Exception:
            pass


def do_vr(c):
    it = c.load("07_interiors/furniture_layout.json") or do_interiors(c)
    m = c.load("06_mep/mep.json")
    rep = c.load("04_compliance/kmbr_report.json")
    g = admin.gates(c.dir)
    status = {"released": bool(g.get("G5", {}).get("approved"))}
    if rep:
        status.update({"fail": rep["summary"]["FAIL"], "review": rep["summary"]["REVIEW"]})
    out = c.dir / "10_vr"
    out.mkdir(exist_ok=True)
    mesh = model3d.build(c.plan, c.walls, c.openings, it, c.load("07b_landscape/landscape.json"))
    info = model3d.write_glb(mesh, out / "model.glb")
    sj = model3d.scene_json(c.plan, m, status)
    hd = out / "model_hd.glb"
    if hd.exists() and hd.stat().st_mtime >= c.plan_path.stat().st_mtime:
        sj["model"] = "./model_hd.glb"  # Blender-finished model, still current for this plan
    c.out("10_vr/scene.json", obj=sj)
    for f in ("index.html", "viewer.js"):
        shutil.copy(ROOT / "vr" / "viewer" / f, out / f)
    if (out / "vendor").exists():
        shutil.rmtree(out / "vendor")
    shutil.copytree(ROOT / "vr" / "viewer" / "vendor", out / "vendor")
    print(f"vr: model.glb {info['triangles']} triangles, {info['nodes']} nodes, {info['bytes'] / 1024:.0f} KB -> {out / 'index.html'}")
    return info


def do_blender(c, a):
    """Interior + exterior design pass in Blender: scene, renders, .blend, HD model for the walkthrough."""
    import os
    import subprocess
    script = str(ROOT / "blender" / "kbs_studio.py")
    flags = ["--quality", a.quality, "--engine", a.engine, "--device", a.device, "--shots", a.shots]
    for k in ("only", "roof", "time"):
        if getattr(a, k):
            flags += [f"--{k}", getattr(a, k)]
    if a.no_render:
        flags.append("--no-render")
    exe = os.environ.get("BLENDER") or shutil.which("blender")
    cmd = [exe, "--background", "--python", script, "--", str(c.dir)] + flags if exe else [sys.executable, script, str(c.dir)] + flags
    print("blender:", "using " + (exe or "python bpy module"))
    r = subprocess.run(cmd, capture_output=True, text=True)
    lines = [ln for ln in (r.stdout + r.stderr).splitlines() if ln.startswith(("rendered", "kbs_studio:", "cycles GPU")) or "Error" in ln or "Traceback" in ln]
    print("\n".join(lines[-40:]))
    if r.returncode:
        raise SystemExit("Blender pass failed. Install Blender (or `pip install bpy`) and run `kbs.py all` first.\n" + r.stderr[-1500:])
    do_vr(c)


STEPS = [("envelope", do_envelope), ("draw", do_draw), ("structure", do_structure), ("mep", do_mep), ("landscape", do_landscape),
         ("check", do_check), ("interiors", do_interiors), ("estimate", do_estimate), ("vr", do_vr)]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd")
    ap.add_argument("name", nargs="?", default="")
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--by", default="")
    ap.add_argument("--reg", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--waive", default="")
    ap.add_argument("--port", type=int, default=0)
    ap.add_argument("--quality", default="draft", choices=["preview", "draft", "final", "print"])
    ap.add_argument("--engine", default="cycles", choices=["cycles", "eevee"])
    ap.add_argument("--device", default="auto", choices=["auto", "cpu", "gpu"])
    ap.add_argument("--shots", default="ext,int,doll")
    ap.add_argument("--only", default="")
    ap.add_argument("--roof", default="")
    ap.add_argument("--time", default="")
    ap.add_argument("--no-render", action="store_true")
    a = ap.parse_args()
    if a.cmd == "ui":
        from kbs import ui
        return ui.serve(a.port or 8090)
    if not a.name:
        raise SystemExit("Project name needed: kbs.py %s <name>" % a.cmd)
    a.port = a.port or 8080
    if a.cmd == "new":
        print("created", admin.new_project(a.name, a.sample))
        return
    proj = ROOT / "projects" / a.name
    if a.cmd == "import-dxf":
        base_f = proj / "03_design" / "plan.json"
        base = P.load(base_f) if base_f.exists() else None
        plan, warn = dxf.import_plan(a.arg, base)
        P.save(plan, base_f)
        print(f"imported {len(plan['rooms'])} rooms, {len(plan['openings'])} openings on {len(plan['levels'])} levels -> {base_f}")
        for w in warn:
            print("  WARN", w)
        return
    if a.cmd == "gate":
        g = admin.approve(proj, a.arg, a.by, a.reg, a.note, a.waive)
        print(f"{a.arg} approved by {a.by}")
        admin.register(proj)
        return
    if a.cmd == "iterate":
        st = admin.stage_iterate(proj, a.note or a.arg or "")
        print(f"stage {admin.STAGES[st['current']]}: round {st['iterations'][str(st['current'])]} recorded - still on this stage")
        return
    if a.cmd == "next":
        st = admin.stage_next(proj, a.by)
        print(f"moved to stage {admin.STAGES[st['current']]} (on the instruction of {a.by})")
        return
    if a.cmd == "status":
        st = admin.stage_state(proj)
        print(f"  current stage: {admin.STAGES[st['current']]} - round {st['iterations'].get(str(st['current']), 0)} (advances only on the user's say-so: kbs.py next)")
        done, tot = admin.register(proj)
        g = admin.gates(proj)
        for gid, title, who, _ in admin.GATES:
            s = g.get(gid, {})
            print(f"  {gid} {title:<28} {'APPROVED by ' + s.get('by', '') if s.get('approved') else 'open  (' + who + ')'}")
        print(f"documents: {done}/{tot} complete -> {proj / '00_admin' / 'document_register.md'}")
        return
    if a.cmd == "shots":
        from kbs import shots
        made, errors = shots.run(proj)
        print(f"shots: {len(made)} images -> {proj / '09_visuals'}")
        return
    if a.cmd == "serve":
        import http.server
        import functools
        h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(proj / "10_vr"))
        print(f"http://localhost:{a.port}  (headsets need HTTPS: publish 10_vr/ to any static HTTPS host)")
        http.server.ThreadingHTTPServer(("0.0.0.0", a.port), h).serve_forever()
    c = Ctx(a.name)
    if a.cmd == "blender":
        do_blender(c, a)
        admin.register(c.dir)
        return
    todo = STEPS if a.cmd == "all" else [s for s in STEPS if s[0] == a.cmd]
    if not todo:
        raise SystemExit(f"Unknown command {a.cmd}\n{__doc__}")
    for _, fn in todo:
        fn(c)
    if a.cmd == "all":
        do_draw(c)  # re-export DXF with service layers
    admin.register(c.dir)


if __name__ == "__main__":
    main()
