"""Optional: PNG previews of drawings and screenshots of the 3D model (needs `pip install playwright` and Chrome/Chromium).
Used by presentation-qa to look at what the client will see, and for presentation images."""
from __future__ import annotations
import functools
import http.server
import threading
from pathlib import Path


def run(proj, port=8765):
    from playwright.sync_api import sync_playwright
    proj = Path(proj)
    out = proj / "09_visuals"
    out.mkdir(exist_ok=True)
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(proj))
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    made, errors = [], []
    with sync_playwright() as p:
        try:
            br = p.chromium.launch(channel="chrome", args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        except Exception:
            br = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        pg = br.new_page(viewport={"width": 1400, "height": 1000})
        for s in sorted(proj.rglob("*.svg")):
            pg.goto(f"http://127.0.0.1:{port}/{s.relative_to(proj).as_posix()}")
            png = out / "drawings_png" / (s.stem + ".png")
            png.parent.mkdir(exist_ok=True)
            pg.locator("svg").screenshot(path=str(png))
            made.append(png)
        if (proj / "10_vr" / "index.html").exists():
            pg = br.new_page(viewport={"width": 1280, "height": 800})
            pg.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errors.append(str(e)))
            pg.goto(f"http://127.0.0.1:{port}/10_vr/index.html")
            pg.wait_for_function("window.__kbs && window.__kbs.ready", timeout=60000)
            info = pg.evaluate("({nodes: __kbs.nodes, floors: __kbs.floors, markers: __kbs.markers})")
            pg.wait_for_timeout(1500)
            pg.screenshot(path=str(out / "vr_walk_living.png"))
            made.append(out / "vr_walk_living.png")
            pg.click("#bDoll")
            for i in range(pg.evaluate("__kbs.st.S.levels.length")):
                pg.evaluate(f"__kbs.setLevel({i})")
                pg.wait_for_timeout(1200)
                f = out / f"vr_dollhouse_level{i}.png"
                pg.screenshot(path=str(f))
                made.append(f)
            pg.click("#bE")
            pg.click("#bP")
            pg.click("#bH")
            pg.evaluate("__kbs.setLevel(0)")
            pg.wait_for_timeout(1200)
            pg.screenshot(path=str(out / "vr_dollhouse_services.png"))
            made.append(out / "vr_dollhouse_services.png")
            print("viewer:", info, "| console errors:", errors or "none")
        br.close()
    srv.shutdown()
    return made, errors
