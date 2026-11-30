"""Local web cockpit for Kerala Build Studio: see every stage, its outputs and numbers; run pipeline steps;
record rounds, stage moves and gate sign-offs. Start with `python3 scripts/kbs.py ui`.

The cockpit runs the scripted steps itself. The judgement work (brief, plan options, reviews) is still done by Claude
in Claude Code - each stage shows the exact command to give it."""
from __future__ import annotations
import http.server
import json
import mimetypes
import subprocess
import sys
import urllib.parse
from pathlib import Path
from . import ROOT, admin

PROJ = ROOT / "projects"
KBS = str(ROOT / "scripts" / "kbs.py")

STAGES = [
    {"id": 0, "title": "Intake", "what": "Turn the client's photos, sketches and messages (or a CAD plan) into a brief, budget and question list.",
     "roles": ["brief-analyst"], "claude": "/new-project {name} <folder of photos or plan.dxf>", "run": [], "gate": "G0",
     "show": ["01_brief/"]},
    {"id": 1, "title": "Site and rules", "what": "Record the site facts, then compute what the plot allows before any design: yards, buildable area, FSI, height, permit route, NOCs.",
     "roles": ["site-analyst", "kmbr-policy-reviewer"], "claude": "/rules-first {name}", "run": ["envelope"], "gate": "G1",
     "show": ["02_site/", "03_design/envelope", "03_design/site_envelope"]},
    {"id": 2, "title": "Concept plan", "what": "Two or three plan options inside the envelope, each drawn, checked and walkable. One is chosen.",
     "roles": ["architect-planner"], "claude": "/design-options {name}", "run": ["draw"], "gate": "G2",
     "show": ["03_design/drawings/", "03_design/area_statement", "03_design/design_basis"]},
    {"id": 3, "title": "Engineering", "what": "Preliminary structure, electrical, plumbing and HVAC layouts and schedules, reviewed in parallel.",
     "roles": ["structural-engineer", "electrical-engineer", "plumbing-engineer", "hvac-fire-engineer"], "claude": "/engineering {name}",
     "run": ["structure", "mep"], "gate": None, "show": ["05_structure/", "06_mep/"]},
    {"id": 4, "title": "Landscape", "what": "Driveway, lawn, planting beds, trees, privacy screen, kitchen garden, outdoor lights and drainage.",
     "roles": ["landscape-designer"], "claude": "/landscape {name}", "run": ["landscape"], "gate": None, "show": ["07b_landscape/"]},
    {"id": 5, "title": "Rules review", "what": "Full KMBR pre-check on the chosen plan: every fail with a fix, every open item with an owner.",
     "roles": ["kmbr-policy-reviewer"], "claude": "/compliance {name}", "run": ["check"], "gate": "G3", "show": ["04_compliance/"]},
    {"id": 6, "title": "Interiors", "what": "Furniture layout, palette and per-room options (false ceiling, slat walls, curtains) that drive Blender.",
     "roles": ["interior-designer"], "claude": "/render {name} preview", "run": ["interiors"], "gate": None,
     "show": ["07_interiors/", "09_visuals/blender/renders/int_"]},
    {"id": 7, "title": "Cost", "what": "Priced BOQ from the plan: civil, services, landscape, interiors; cost per sq ft and budget position.",
     "roles": ["cost-estimator"], "claude": "/estimate {name}", "run": ["estimate"], "gate": "G4", "show": ["08_estimate/"]},
    {"id": 8, "title": "Visuals and VR", "what": "Furnished, lit Blender scene with exterior, interior and dollhouse renders; browser and headset walkthrough.",
     "roles": ["visualisation-artist", "vr-developer"], "claude": "/render {name} draft   then   /vr {name}", "run": ["vr"], "gate": None,
     "show": ["09_visuals/", "10_vr/vr_test"]},
    {"id": 9, "title": "Delivery", "what": "K-SMART permit set, independent QA of every document and image, client presentation.",
     "roles": ["permit-documentation-officer", "presentation-qa"], "claude": "/deliver {name}", "run": [], "gate": "G5",
     "show": ["11_permit/", "12_delivery/"]},
]
ALLOWED = {"envelope", "draw", "structure", "mep", "landscape", "check", "interiors", "estimate", "vr", "all", "shots"}


def _load(p):
    try:
        return json.loads(p.read_text())
    except Exception:
        return None


def summary(name):
    d = PROJ / name
    if not d.is_dir():
        return None
    try:
        done, total = admin.register(d)
    except Exception:
        done, total = 0, len(admin.DOCS)
    comp = _load(d / "04_compliance" / "kmbr_report.json") or {}
    est = (_load(d / "08_estimate" / "estimate.json") or {}).get("priced") or {}
    land = (_load(d / "07b_landscape" / "landscape.json") or {}).get("areas") or {}
    mep = _load(d / "06_mep" / "mep.json") or {}
    plan = _load(d / "03_design" / "plan.json") or {}
    env = _load(d / "03_design" / "envelope.json") or {}
    files = []
    for f in sorted(d.rglob("*")):
        if f.is_file() and f.suffix.lower() in (".svg", ".png", ".md", ".json", ".xlsx", ".dxf", ".html", ".glb", ".blend") and "vendor" not in f.parts and "drawings_png" not in f.parts:
            rel = f.relative_to(d).as_posix()
            tmpl = f.suffix == ".md" and "TEMPLATE - fill in" in f.read_text(errors="ignore")[:300]
            files.append({"path": rel, "kind": f.suffix[1:].lower(), "kb": round(f.stat().st_size / 1024), "template": tmpl})
    return {
        "name": name, "title": plan.get("project", {}).get("name", name), "stage": admin.stage_state(d), "gates": admin.gates(d),
        "gate_defs": [{"id": g[0], "title": g[1], "who": g[2], "what": g[3]} for g in admin.GATES], "docs": {"done": done, "total": total},
        "areas": comp.get("areas"), "compliance": {"summary": comp.get("summary"), "results": comp.get("results", [])},
        "envelope": {k: env.get(k) for k in ("envelope_avg_area", "max_ground_floor_area", "max_coverage_pct", "fsi_base", "height_cap_rule24", "plot_cents", "self_certified_limit")} if env else None,
        "estimate": {k: est.get(k) for k in ("sections", "works_total", "grand_total", "rate_per_sqft_building", "budget_check", "built_up_sqft")} if est else None,
        "landscape": land or None,
        "services": {"kw": mep.get("electrical", {}).get("connected_load_kw"), "supply": mep.get("electrical", {}).get("supply"),
                     "oht": mep.get("plumbing", {}).get("oht_litres"), "tr": mep.get("hvac", {}).get("total_tr")} if mep else None,
        "has_plan": bool(plan.get("rooms")), "has_vr": (d / "10_vr" / "index.html").exists(), "files": files,
    }


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else (json.dumps(body) if ctype == "application/json" else body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + ("; charset=utf-8" if ctype.startswith("text") or ctype == "application/json" else ""))
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        p = urllib.parse.unquote(u.path)
        if p in ("/", "/index.html"):
            return self._send(200, (ROOT / "ui" / "index.html").read_bytes(), "text/html")
        if p == "/api/stages":
            return self._send(200, STAGES)
        if p == "/api/projects":
            PROJ.mkdir(exist_ok=True)
            return self._send(200, sorted(x.name for x in PROJ.iterdir() if x.is_dir()))
        if p.startswith("/api/project/"):
            s = summary(p.split("/", 3)[3])
            return self._send(200 if s else 404, s or {"error": "no such project"})
        if p.startswith("/files/"):
            f = (PROJ / p[len("/files/"):]).resolve()
            if PROJ.resolve() not in f.parents or not f.is_file():
                return self._send(404, {"error": "not found"})
            ctype = mimetypes.guess_type(f.name)[0] or "application/octet-stream"
            if f.suffix == ".md":
                ctype = "text/plain"
            if f.suffix == ".js":
                ctype = "text/javascript"
            return self._send(200, f.read_bytes(), ctype)
        self._send(404, {"error": "not found"})

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        try:
            b = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            return self._send(400, {"error": "bad json"})
        p = self.path
        name = str(b.get("name", "")).strip()
        if not name or "/" in name or "\\" in name or name.startswith("."):
            return self._send(400, {"error": "project name required"})

        def kbs(*args, timeout=3600):
            r = subprocess.run([sys.executable, KBS, *args], capture_output=True, text=True, timeout=timeout)
            out = "\n".join(ln for ln in (r.stdout + r.stderr).splitlines() if "cycles" not in ln and ln.strip())
            return {"ok": r.returncode == 0, "output": out[-4000:]}
        try:
            if p == "/api/new":
                return self._send(200, kbs("new", name, *(["--sample"] if b.get("sample") else [])))
            if p == "/api/run":
                steps = [s for s in b.get("steps", []) if s in ALLOWED]
                if not steps:
                    return self._send(400, {"error": "no valid step"})
                outs, ok = [], True
                for s in steps:
                    r = kbs(s, name)
                    outs.append(r["output"])
                    ok = ok and r["ok"]
                    if not r["ok"]:
                        break
                return self._send(200, {"ok": ok, "output": "\n".join(outs)})
            if p == "/api/blender":
                q = b.get("quality", "preview") if b.get("quality") in ("preview", "draft", "final") else "preview"
                args = ["blender", name, "--quality", q]
                if b.get("only"):
                    args += ["--only", str(b["only"])[:40]]
                return self._send(200, kbs(*args, timeout=4 * 3600))
            if p == "/api/iterate":
                return self._send(200, kbs("iterate", name, "--note", str(b.get("note", ""))[:500]))
            if p == "/api/next":
                return self._send(200, kbs("next", name, "--by", str(b.get("by", ""))[:80]))
            if p == "/api/gate":
                args = ["gate", name, str(b.get("gate", "")), "--by", str(b.get("by", ""))[:80], "--reg", str(b.get("reg", ""))[:60], "--note", str(b.get("note", ""))[:300]]
                if b.get("waive"):
                    args += ["--waive", str(b["waive"])[:300]]
                return self._send(200, kbs(*args))
        except subprocess.TimeoutExpired:
            return self._send(200, {"ok": False, "output": "Timed out."})
        self._send(404, {"error": "not found"})


def serve(port=8090, host="127.0.0.1"):
    srv = http.server.ThreadingHTTPServer((host, port), Handler)
    print(f"Kerala Build Studio cockpit: http://localhost:{port}   (Ctrl+C to stop)")
    srv.serve_forever()
