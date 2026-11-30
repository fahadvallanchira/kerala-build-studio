"""Kerala Build Studio - Blender interior + exterior design pass.

Takes the pipeline outputs of a project (model.glb shell, walls.json, furniture_layout.json, mep.json, scene.json,
design.json) and builds a finished Blender scene: procedural materials, window/door frames, sunshades, roof,
gate, palms, detailed furniture, false ceilings with cove light, ceiling lights and fans, curtains, bathroom
fixtures, AC units; sets up exterior, interior and dollhouse cameras; renders; saves .blend; exports GLB (for the
VR viewer) and FBX (for Unity).

Run either way:
  blender --background --python blender/kbs_studio.py -- projects/<name> [--quality preview|draft|final|print]
      [--engine cycles|eevee] [--device auto|cpu|gpu] [--shots ext,int,doll] [--only <camera name part>]
      [--roof flat|sloped_tile] [--time morning|noon|evening] [--no-render]
  python3 blender/kbs_studio.py projects/<name> ...        (with `pip install bpy`)
Everything is driven by projects/<name>/07_interiors/design.json - edit that, not this file.
"""
import json
import math
import sys
from pathlib import Path

import bpy  # noqa: I001  (must be imported before bmesh/mathutils when used as a module)
import bmesh
from mathutils import Vector

QUALITY = {"preview": {"res": (960, 540), "spp": 16}, "draft": {"res": (1280, 720), "spp": 40}, "final": {"res": (2560, 1440), "spp": 256},
           "print": {"res": (3840, 2160), "spp": 512}}
DEFAULT_DESIGN = {
    "style": "contemporary tropical",
    "exterior": {"roof": "flat", "wall_color": [0.90, 0.88, 0.83], "accent_color": [0.36, 0.25, 0.17], "sunshades": True,
                 "sunshade_projection": 0.45, "palms": 3, "time": "morning"},
    "palette": {"wall_int": [0.93, 0.91, 0.87], "ceiling": [0.96, 0.96, 0.95], "floor_tile": [0.80, 0.77, 0.71],
                "floor_wood": [0.50, 0.34, 0.21], "wet_tile": [0.55, 0.62, 0.66], "joinery": [0.42, 0.28, 0.17],
                "joinery_dark": [0.17, 0.12, 0.09], "fabric": [0.86, 0.84, 0.79], "fabric_accent": [0.22, 0.33, 0.38],
                "stone": [0.10, 0.10, 0.11], "metal": [0.55, 0.55, 0.57]},
    "rooms": {},  # per room id: {"false_ceiling": true, "accent_wall": "wood_slats", "rug": true, "curtains": true}
    "render": {"interior_types": ["living", "dining", "kitchen", "master_bedroom", "bedroom", "family", "office"]},
}
M = {}
LAND = None
D = {}
S = {}
COL = None


# ------------------------------------------------------------------ materials
def _new(name):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    nt.links.new(b.outputs["BSDF"], out.inputs["Surface"])
    return m, nt, b, out


def _coords(nt, scale=(1, 1, 1)):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = scale
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    return mp.outputs["Vector"]


def _bump(nt, b, height, strength=0.15):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength
    nt.links.new(height, bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


def mat_plain(name, color, rough=0.6, metal=0.0, noise_bump=0.0):
    m, nt, b, _ = _new(name)
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if noise_bump:
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 180
        nt.links.new(_coords(nt), n.inputs["Vector"])
        _bump(nt, b, n.outputs["Fac"], noise_bump)
    m.diffuse_color = (*color, 1)
    return m


def mat_tile(name, color, size=0.6, rough=0.18, grout=(0.45, 0.44, 0.42)):
    m, nt, b, _ = _new(name)
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = 0.0
    br.inputs["Color1"].default_value = (*color, 1)
    br.inputs["Color2"].default_value = (*[c * 0.96 for c in color], 1)
    br.inputs["Mortar"].default_value = (*grout, 1)
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.004
    br.inputs["Brick Width"].default_value = size
    br.inputs["Row Height"].default_value = size
    nt.links.new(_coords(nt), br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    _bump(nt, b, br.outputs["Fac"], -0.08)
    m.diffuse_color = (*color, 1)
    return m


def mat_wood(name, color, rough=0.45, grain=(0.6, 14.0, 14.0)):
    m, nt, b, _ = _new(name)
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = 2.5
    n.inputs["Detail"].default_value = 10.0
    nt.links.new(_coords(nt, grain), n.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (*[c * 0.84 for c in color], 1)
    ramp.color_ramp.elements[1].position = 0.7
    ramp.color_ramp.elements[1].color = (*[min(1, c * 1.08) for c in color], 1)
    nt.links.new(n.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    _bump(nt, b, n.outputs["Fac"], 0.06)
    m.diffuse_color = (*color, 1)
    return m


def mat_two_tone(name, c1, c2, scale, rough=0.9, bump=0.2):
    m, nt, b, _ = _new(name)
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = 6.0
    nt.links.new(_coords(nt), n.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*c1, 1)
    ramp.color_ramp.elements[1].color = (*c2, 1)
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = 0.35, 0.7
    nt.links.new(n.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Base Color"].default_value = (*c1, 1)
    b.inputs["Roughness"].default_value = rough
    _bump(nt, b, n.outputs["Fac"], bump)
    m.diffuse_color = (*c1, 1)
    return m


def mat_glass(name, tint=(0.85, 0.93, 0.95), dark=False):
    """Architectural glass: refracts for the camera, lets sunlight through for shadow rays."""
    m, nt, b, out = _new(name)
    b.inputs["Base Color"].default_value = (*((0.08, 0.10, 0.12) if dark else tint), 1)
    b.inputs["Roughness"].default_value = 0.02
    b.inputs["Transmission Weight"].default_value = 0.6 if dark else 1.0
    b.inputs["IOR"].default_value = 1.45
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (*((0.3, 0.3, 0.3) if dark else (0.92, 0.96, 0.97)), 1)
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lp.outputs["Is Shadow Ray"], mix.inputs[0])
    nt.links.new(b.outputs["BSDF"], mix.inputs[1])
    nt.links.new(tr.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    m.diffuse_color = (*tint, 0.3)
    return m


def mat_emit(name, color, strength):
    m, nt, b, _ = _new(name)
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Emission Color"].default_value = (*color, 1)
    b.inputs["Emission Strength"].default_value = strength
    m.diffuse_color = (*color, 1)
    return m


def make_materials():
    p, e = D["palette"], D["exterior"]
    # shell materials: same names as the glTF materials, rebuilt in place
    M["wall_ext"] = mat_plain("wall_ext", e["wall_color"], 0.85, noise_bump=0.05)
    M["wall_int"] = mat_plain("wall_int", p["wall_int"], 0.8)
    M["ceiling"] = mat_plain("ceiling", p["ceiling"], 0.9)
    M["tile"] = mat_tile("tile", p["floor_tile"], 0.6)
    M["tile_wet"] = mat_tile("tile_wet", p["wet_tile"], 0.3, rough=0.4)
    M["wood_floor"] = mat_wood("wood_floor", p["floor_wood"], 0.35, grain=(0.5, 12.0, 12.0))
    M["stone"] = mat_two_tone("stone", (0.40, 0.40, 0.41), (0.52, 0.52, 0.53), 40, 0.6, 0.1)
    M["terrace"] = mat_tile("terrace", (0.62, 0.36, 0.26), 0.3, rough=0.7)
    M["plinth"] = mat_plain("plinth", (0.42, 0.40, 0.38), 0.9, noise_bump=0.2)
    M["concrete"] = mat_plain("concrete", (0.62, 0.62, 0.61), 0.85, noise_bump=0.15)
    M["compound"] = mat_plain("compound", [c * 0.92 for c in e["wall_color"]], 0.9, noise_bump=0.1)
    M["glass"] = mat_glass("glass")
    M["glass_dark"] = mat_glass("glass_dark", dark=True)
    M["door"] = mat_wood("door", p["joinery"], 0.4, grain=(14.0, 14.0, 0.6))
    M["grass"] = mat_two_tone("grass", (0.10, 0.24, 0.06), (0.22, 0.38, 0.10), 9, 1.0, 0.5)
    M["ground"] = mat_two_tone("ground", (0.38, 0.33, 0.26), (0.48, 0.43, 0.34), 3, 1.0, 0.3)
    M["road"] = mat_two_tone("road", (0.06, 0.06, 0.065), (0.10, 0.10, 0.105), 60, 0.85, 0.3)
    M["water"] = mat_plain("water", (0.05, 0.20, 0.28), 0.05)
    M["paver"] = mat_tile("paver", (0.55, 0.52, 0.46), 0.2, rough=0.9, grout=(0.25, 0.33, 0.18))
    M["soil"] = mat_two_tone("soil", (0.10, 0.07, 0.05), (0.18, 0.13, 0.09), 30, 1.0, 0.6)
    M["apron"] = mat_tile("apron", (0.45, 0.45, 0.44), 0.4, rough=0.8)
    # added materials
    M["wood"] = mat_wood("kbs_wood", p["joinery"], 0.4)
    M["wood_dark"] = mat_wood("kbs_wood_dark", p["joinery_dark"], 0.35)
    M["accent"] = mat_wood("kbs_accent_wood", e["accent_color"], 0.5)
    M["fabric"] = mat_plain("kbs_fabric", p["fabric"], 1.0, noise_bump=0.25)
    M["fabric_accent"] = mat_plain("kbs_fabric_accent", p["fabric_accent"], 1.0, noise_bump=0.25)
    M["linen"] = mat_plain("kbs_linen", (0.93, 0.92, 0.90), 1.0, noise_bump=0.2)
    M["counter"] = mat_two_tone("kbs_counter", p["stone"], [min(1, c + 0.12) for c in p["stone"]], 350, 0.12, 0.0)
    M["metal"] = mat_plain("kbs_metal", p["metal"], 0.3, 1.0)
    M["frame"] = mat_plain("kbs_frame", (0.07, 0.07, 0.08), 0.4, 0.6)
    M["black"] = mat_plain("kbs_black", (0.02, 0.02, 0.022), 0.25)
    M["ceramic"] = mat_plain("kbs_ceramic", (0.95, 0.95, 0.94), 0.08)
    M["gypsum"] = mat_plain("kbs_gypsum", (0.97, 0.97, 0.96), 0.9)
    M["car"] = mat_plain("kbs_car", (0.62, 0.64, 0.67), 0.25, 0.8)
    M["rubber"] = mat_plain("kbs_rubber", (0.03, 0.03, 0.03), 0.8)
    M["rooftile"] = mat_two_tone("kbs_rooftile", (0.50, 0.20, 0.12), (0.62, 0.28, 0.16), 14, 0.8, 0.5)
    M["leaf"] = mat_two_tone("kbs_leaf", (0.06, 0.20, 0.05), (0.14, 0.34, 0.08), 12, 0.6, 0.2)
    M["trunk"] = mat_two_tone("kbs_trunk", (0.30, 0.24, 0.18), (0.42, 0.35, 0.27), 25, 1.0, 0.6)
    M["pot"] = mat_plain("kbs_pot", (0.55, 0.30, 0.20), 0.8)
    M["rug"] = mat_plain("kbs_rug", [c * 0.9 for c in p["fabric_accent"]], 1.0, noise_bump=0.4)
    M["led"] = mat_emit("kbs_led", (1.0, 0.82, 0.60), 6.0)
    M["lamp"] = mat_emit("kbs_lamp", (1.0, 0.90, 0.78), 8.0)
    M["screen"] = mat_plain("kbs_screen", (0.01, 0.01, 0.012), 0.05)


# ------------------------------------------------------------------ primitives
def box(name, c, s, mat, rz=0.0, bevel=0.0):
    hx, hy, hz = s[0] / 2, s[1] / 2, s[2] / 2
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-hx, -hy, -hz), (hx, -hy, -hz), (hx, hy, -hz), (-hx, hy, -hz), (-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)], [],
                   [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    ob.location = c
    ob.rotation_euler[2] = rz
    COL.objects.link(ob)
    if bevel:
        b = ob.modifiers.new("bevel", "BEVEL")
        b.width = min(bevel, min(s) * 0.45)
        b.segments = 3
    return ob


def cyl(name, c, r, h, mat, r2=None, segs=20, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = len(p.vertices) == 4
    ob = bpy.data.objects.new(name, me)
    ob.location = c
    ob.rotation_euler = rot
    COL.objects.link(ob)
    return ob


def blob(name, c, r, mat, squash=1.0):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
    for v in bm.verts:
        v.co *= 1 + 0.18 * math.sin(v.co.x * 9 + v.co.y * 7 + v.co.z * 5)
        v.co.z *= squash
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    ob.location = c
    COL.objects.link(ob)
    return ob


class Frame:
    """Local frame for a piece of furniture: +Y points at the wall behind it (its back)."""

    def __init__(self, tag, at, z0, back):
        self.tag, self.c, self.z0 = tag, Vector((at[0], at[1])), z0
        self.rz = math.atan2(back[1], back[0]) - math.pi / 2
        self.n = 0

    def put(self, part, l, s, mat, bevel=0.0, rz=0.0):
        ca, sa = math.cos(self.rz), math.sin(self.rz)
        x, y = self.c.x + l[0] * ca - l[1] * sa, self.c.y + l[0] * sa + l[1] * ca
        self.n += 1
        return box(f"{self.tag}_{part}{self.n}", (x, y, self.z0 + l[2]), s, mat, self.rz + rz, bevel)

    def world(self, l):
        ca, sa = math.cos(self.rz), math.sin(self.rz)
        return (self.c.x + l[0] * ca - l[1] * sa, self.c.y + l[0] * sa + l[1] * ca, self.z0 + l[2])


# ------------------------------------------------------------------ helpers on scene data
def elev(lid):
    return next(l for l in S["levels"] if l["id"] == lid)


def room(rid):
    return next((r for r in S["rooms"] if r["id"] == rid), None)


def rbounds(r):
    xs, ys = [p[0] for p in r["poly"]], [p[1] for p in r["poly"]]
    return min(xs), min(ys), max(xs), max(ys)


def to_wall(r, at):
    """Unit vector from a point to the nearest side of its room's bounding box."""
    x0, y0, x1, y1 = rbounds(r)
    d = {(-1, 0): at[0] - x0, (1, 0): x1 - at[0], (0, -1): at[1] - y0, (0, 1): y1 - at[1]}
    return min(d, key=d.get)


def room_opt(rid, key, default):
    return D["rooms"].get(rid, {}).get(key, default)


# ------------------------------------------------------------------ furniture
def furnish(items, walls_data):
    by_room = {}
    for it in items:
        by_room.setdefault(it["room"], []).append(it)
    for rid, its in by_room.items():
        r = room(rid)
        lv = elev(r["level"])
        z = lv["elevation"]
        pre = f"{r['level']}_furniture__"
        table = next((i for i in its if i["kind"] == "dining_table"), None)
        for k, it in enumerate(its):
            kind, (sx, sy, h) = it["kind"], it["size"]
            at = it["at"]
            if kind == "chair" and table:
                v = Vector((at[0] - table["at"][0], at[1] - table["at"][1]))
                back = tuple(v.normalized()) if v.length > 1e-6 else (0, 1)
                back = (round(back[0]), round(back[1])) if abs(back[0]) != abs(back[1]) else (0, 1 if back[1] > 0 else -1)
            else:
                back = to_wall(r, at)
            w, d = (sx, sy) if back[0] == 0 else (sy, sx)
            f = Frame(f"{pre}{kind}_{rid}_{k}", at, z + it.get("z0", 0), back)
            if kind == "bed":
                f.put("base", (0, 0, 0.15), (w, d, 0.30), M["wood_dark"], 0.01)
                f.put("mattress", (0, -0.02, 0.41), (w - 0.06, d - 0.10, 0.22), M["linen"], 0.05)
                for sgn in (-1, 1):
                    f.put("pillow", (sgn * w * 0.24, d / 2 - 0.34, 0.58), (min(0.7, w * 0.42), 0.40, 0.13), M["linen"], 0.055)
                    f.put("side", (sgn * (w / 2 + 0.28), d / 2 - 0.22, 0.225), (0.45, 0.40, 0.45), M["wood"], 0.008)
                    f.put("lamp", (sgn * (w / 2 + 0.28), d / 2 - 0.22, 0.56), (0.16, 0.16, 0.22), M["lamp"], 0.03)
                f.put("duvet", (0, -d * 0.17, 0.545), (w - 0.02, d * 0.62, 0.07), M["fabric_accent"], 0.03)
            elif kind == "headboard":
                f.put("panel", (0, 0, h / 2), (w, d, h), M["accent"], 0.01)
                if room_opt(rid, "accent_wall", "wood_slats") == "wood_slats":
                    slats(f"{pre}slats_{rid}", r, at, back, z, lv["height"] - 0.12, w + 0.5)
            elif kind == "wardrobe":
                f.put("carcass", (0, 0.01, h / 2), (w, d - 0.02, h), M["wood"])
                n = max(2, round(w / 0.5))
                for i in range(n):
                    lx = -w / 2 + (i + 0.5) * w / n
                    f.put("shutter", (lx, -d / 2 + 0.005, h / 2), (w / n - 0.006, 0.02, h - 0.08), M["wood"], 0.004)
                    f.put("handle", (lx + (0.06 if i % 2 == 0 else -0.06) * (w / n) / 0.5 * 3, -d / 2 - 0.012, 1.05), (0.012, 0.02, 0.28), M["metal"])
            elif kind == "sofa":
                f.put("base", (0, 0, 0.21), (w, d, 0.22), M["fabric_accent"], 0.03)
                n = max(2, round(w / 0.75))
                for i in range(n):
                    f.put("seat", (-w / 2 + 0.2 + (i + 0.5) * (w - 0.4) / n, -0.10, 0.40), ((w - 0.4) / n - 0.015, d - 0.26, 0.16), M["fabric_accent"], 0.045)
                    f.put("backc", (-w / 2 + 0.2 + (i + 0.5) * (w - 0.4) / n, d / 2 - 0.30, 0.62), ((w - 0.4) / n - 0.015, 0.16, 0.36), M["fabric_accent"], 0.05)
                f.put("back", (0, d / 2 - 0.11, 0.50), (w, 0.22, 0.58), M["fabric_accent"], 0.04)
                for sgn in (-1, 1):
                    f.put("arm", (sgn * (w / 2 - 0.10), -0.02, 0.42), (0.20, d - 0.04, 0.42), M["fabric_accent"], 0.045)
                    f.put("cushion", (sgn * (w / 2 - 0.42), d / 2 - 0.42, 0.60), (0.40, 0.14, 0.36), M["fabric"], 0.05, rz=sgn * 0.25)
            elif kind == "tv_unit":
                f.put("unit", (0, 0, h / 2 + 0.05), (w, d, h - 0.08), M["wood_dark"], 0.006)
                f.put("top", (0, 0, h + 0.01), (w + 0.04, d + 0.02, 0.025), M["wood"], 0.004)
                if room_opt(rid, "accent_wall", "wood_slats") == "wood_slats":
                    slats(f"{pre}slats_{rid}", r, at, back, z, lv["height"] - 0.12, w + 0.3)
                plant(f"{pre}plant_{rid}", f.world((w / 2 + 0.45, 0, 0)), 1.1)
            elif kind == "tv":
                f.put("panel", (0, 0.06, h / 2), (w, 0.04, h), M["black"], 0.005)
                f.put("screen", (0, 0.038, h / 2), (w - 0.03, 0.005, h - 0.03), M["screen"])
            elif kind == "coffee_table":
                f.put("top", (0, 0, 0.38), (w, d, 0.035), M["wood"], 0.006)
                for a in (-1, 1):
                    for b_ in (-1, 1):
                        f.put("leg", (a * (w / 2 - 0.06), b_ * (d / 2 - 0.06), 0.18), (0.03, 0.03, 0.36), M["frame"])
                if room_opt(rid, "rug", True):
                    f.put("rug", (0, 0, 0.008), (w + 1.3, d + 1.1, 0.015), M["rug"], 0.004)
            elif kind == "dining_table":
                f.put("top", (0, 0, 0.74), (w, d, 0.045), M["wood"], 0.008)
                for a in (-1, 1):
                    for b_ in (-1, 1):
                        f.put("leg", (a * (w / 2 - 0.10), b_ * (d / 2 - 0.10), 0.36), (0.06, 0.06, 0.72), M["wood_dark"])
                f.put("runner", (0, 0, 0.765), (w * 0.7, 0.30, 0.004), M["fabric_accent"])
            elif kind == "chair":
                dark = table is None
                f.put("seat", (0, 0, 0.45), (0.44, 0.44, 0.06), M["fabric"] if not dark else M["wood"], 0.02)
                f.put("back", (0, 0.20, 0.72), (0.42, 0.04, 0.44), M["fabric"] if not dark else M["wood"], 0.015)
                for a in (-1, 1):
                    for b_ in (-1, 1):
                        f.put("leg", (a * 0.19, b_ * 0.19, 0.21), (0.03, 0.03, 0.42), M["wood_dark"])
            elif kind == "counter":
                f.put("plinth", (0, 0.03, 0.05), (w, d - 0.08, 0.10), M["black"])
                f.put("carcass", (0, 0.01, 0.46), (w, d - 0.04, 0.72), M["wood"])
                n = max(2, round(w / 0.5))
                for i in range(n):
                    lx = -w / 2 + (i + 0.5) * w / n
                    f.put("shutter", (lx, -d / 2 + 0.03, 0.46), (w / n - 0.006, 0.02, 0.68), M["wood"], 0.004)
                    f.put("handle", (lx, -d / 2 + 0.015, 0.76), (0.14, 0.015, 0.012), M["metal"])
                f.put("top", (0, 0, 0.84), (w + 0.02, d + 0.02, 0.04), M["counter"], 0.006)
                f.put("splash", (0, d / 2 + 0.005, 1.16), (w, 0.012, 0.60), M["tile_wet"])
                if w > 2.0:
                    f.put("hob", (-w * 0.22, 0, 0.865), (0.60, 0.48, 0.012), M["black"])
                    f.put("sink", (w * 0.25, 0, 0.862), (0.55, 0.42, 0.006), M["metal"])
                    f.put("tap", (w * 0.25, 0.22, 0.98), (0.025, 0.025, 0.24), M["metal"])
            elif kind == "wall_cabinet":
                f.put("carcass", (0, d / 2 - 0.175 + 0.0, h / 2), (w, 0.35, h), M["wood"])
                n = max(2, round(w / 0.5))
                for i in range(n):
                    f.put("shutter", (-w / 2 + (i + 0.5) * w / n, d / 2 - 0.36, h / 2), (w / n - 0.006, 0.02, h - 0.02), M["wood_dark"], 0.004)
            elif kind == "desk":
                f.put("top", (0, 0, 0.74), (w, d, 0.04), M["wood"], 0.006)
                for sgn in (-1, 1):
                    f.put("leg", (sgn * (w / 2 - 0.03), 0, 0.36), (0.04, d - 0.06, 0.72), M["wood_dark"])
                f.put("monitor", (0, d / 2 - 0.12, 1.02), (0.62, 0.03, 0.36), M["black"], 0.004)
                f.put("stand", (0, d / 2 - 0.12, 0.80), (0.05, 0.05, 0.10), M["frame"])
            elif kind == "car":
                longx = sx >= sy
                L, W = (sx, sy) if longx else (sy, sx)
                rzc = 0 if longx else math.pi / 2
                box(f"{pre}car_body", (at[0], at[1], z + 0.55), (L, W, 0.55), M["car"], rzc, 0.14)
                box(f"{pre}car_cabin", (at[0] - (0.15 if longx else 0), at[1] - (0 if longx else 0.15), z + 1.02), (L * 0.52, W * 0.88, 0.46), M["glass_dark"], rzc, 0.16)
                for a in (-1, 1):
                    for b_ in (-1, 1):
                        off = (a * L * 0.31, b_ * (W / 2 - 0.05)) if longx else (b_ * (W / 2 - 0.05), a * L * 0.31)
                        cyl(f"{pre}car_wheel", (at[0] + off[0], at[1] + off[1], z + 0.32), 0.32, 0.20, M["rubber"], rot=(math.pi / 2, 0, rzc))
            elif kind == "car_cabin":
                continue
            else:
                f.put("block", (0, 0, h / 2), (w, d, h), M["wood"], 0.01)


def slats(name, r, at, back, z, h, length):
    """Vertical timber slat feature wall behind a TV unit or headboard."""
    x0, y0, x1, y1 = rbounds(r)
    if back[0] == 0:
        wy = (y1 if back[1] > 0 else y0) - back[1] * 0.075
        a, b = max(x0 + 0.15, at[0] - length / 2), min(x1 - 0.15, at[0] + length / 2)
        n = int((b - a) / 0.09)
        for i in range(n):
            box(f"{name}_{i}", (a + (i + 0.5) * (b - a) / n, wy, z + h / 2), (0.045, 0.03, h - 0.02), M["accent"])
        box(f"{name}_bk", ((a + b) / 2, wy + back[1] * 0.012, z + h / 2), (b - a, 0.01, h - 0.02), M["wood_dark"])
    else:
        wx = (x1 if back[0] > 0 else x0) - back[0] * 0.075
        a, b = max(y0 + 0.15, at[1] - length / 2), min(y1 - 0.15, at[1] + length / 2)
        n = int((b - a) / 0.09)
        for i in range(n):
            box(f"{name}_{i}", (wx, a + (i + 0.5) * (b - a) / n, z + h / 2), (0.03, 0.045, h - 0.02), M["accent"])
        box(f"{name}_bk", (wx + back[0] * 0.012, (a + b) / 2, z + h / 2), (0.01, b - a, h - 0.02), M["wood_dark"])


def plant(name, at, height):
    cyl(name + "_pot", (at[0], at[1], at[2] + 0.2), 0.17, 0.4, M["pot"], r2=0.21)
    cyl(name + "_stem", (at[0], at[1], at[2] + 0.4 + height * 0.3), 0.015, height * 0.6, M["trunk"], segs=6)
    for i in range(14):
        a, t = i * 2.4, i / 13
        rr = 0.10 + 0.16 * (1 - abs(t - 0.5))
        blob(f"{name}_leaf{i}", (at[0] + rr * math.cos(a), at[1] + rr * math.sin(a), at[2] + 0.5 + t * (height - 0.45)), 0.13, M["leaf"], 0.55)


# ------------------------------------------------------------------ interior fit-out
FC_TYPES = {"living", "dining", "bedroom", "master_bedroom", "family"}


def false_ceilings():
    for r in S["rooms"]:
        if len(r["poly"]) != 4 or not room_opt(r["id"], "false_ceiling", r["type"] in FC_TYPES):
            continue
        lv = elev(r["level"])
        x0, y0, x1, y1 = rbounds(r)
        x0, y0, x1, y1 = x0 + 0.07, y0 + 0.07, x1 - 0.07, y1 - 0.07
        zc = lv["elevation"] + lv["height"] - 0.12
        zb, bw, th = zc - 0.22, 0.42, 0.08
        pre = f"{r['level']}_ceiling__fc_{r['id']}"
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        box(pre + "_s", (cx, y0 + bw / 2, zb), (x1 - x0, bw, th), M["gypsum"])
        box(pre + "_n", (cx, y1 - bw / 2, zb), (x1 - x0, bw, th), M["gypsum"])
        box(pre + "_w", (x0 + bw / 2, cy, zb), (bw, y1 - y0 - 2 * bw, th), M["gypsum"])
        box(pre + "_e", (x1 - bw / 2, cy, zb), (bw, y1 - y0 - 2 * bw, th), M["gypsum"])
        zl = zb + th / 2 + 0.012
        box(pre + "_led_s", (cx, y0 + bw - 0.03, zl), (x1 - x0 - 2 * bw, 0.015, 0.012), M["led"])
        box(pre + "_led_n", (cx, y1 - bw + 0.03, zl), (x1 - x0 - 2 * bw, 0.015, 0.012), M["led"])
        box(pre + "_led_w", (x0 + bw - 0.03, cy, zl), (0.015, y1 - y0 - 2 * bw, 0.012), M["led"])
        box(pre + "_led_e", (x1 - bw + 0.03, cy, zl), (0.015, y1 - y0 - 2 * bw, 0.012), M["led"])


def lights_fans_fixtures(mep, quality):
    watts = 22.0
    for i, p in enumerate(mep["points"]):
        r = room(p["room"]) if p.get("room") else None
        if not r:
            continue
        lv = elev(p["level"])
        zc = lv["elevation"] + lv["height"] - 0.12
        x, y = p["at"]
        open_room = r["type"] in ("terrace", "porch", "sitout", "balcony")
        if p["sys"] == "E" and p["type"] == "light" and r["type"] != "terrace":
            x0, y0, x1, y1 = rbounds(r)
            fc = len(r["poly"]) == 4 and room_opt(r["id"], "false_ceiling", r["type"] in FC_TYPES)
            edge = min(x - x0, x1 - x, y - y0, y1 - y) < 0.5
            zf = zc - (0.27 if fc and edge else 0.0)
            cyl(f"{p['level']}_ceiling__dl_{i}", (x, y, zf - 0.006), 0.055, 0.012, M["lamp"], segs=16)
            ld = bpy.data.lights.new(f"L{i}", "POINT")
            ld.energy = watts * (0.5 if open_room else 1.0)
            ld.color = (1.0, 0.86, 0.70)
            ld.shadow_soft_size = 0.06
            lo = bpy.data.objects.new(f"{p['level']}_light_{i}", ld)
            lo.location = (x, y, zf - 0.12)
            COL.objects.link(lo)
        elif p["sys"] == "E" and p["type"] == "fan":
            pre = f"{p['level']}_ceiling__fan_{i}"
            cyl(pre + "_rod", (x, y, zc - 0.15), 0.012, 0.30, M["metal"], segs=8)
            cyl(pre + "_hub", (x, y, zc - 0.32), 0.09, 0.07, M["wood_dark"], segs=16)
            for k in range(3):
                a = k * 2.0944 + 0.4
                box(pre + f"_blade{k}", (x + 0.36 * math.cos(a), y + 0.36 * math.sin(a), zc - 0.33), (0.56, 0.12, 0.012), M["wood_dark"], a, 0.004)
        elif p["sys"] == "P" and p["type"] in ("wc", "basin"):
            back = to_wall(r, p["at"])
            f = Frame(f"{p['level']}_furniture__{p['type']}_{i}", (x + back[0] * 0.05, y + back[1] * 0.05), lv["elevation"], back)
            if p["type"] == "wc":
                f.put("bowl", (0, -0.12, 0.20), (0.36, 0.50, 0.40), M["ceramic"], 0.09)
                f.put("tank", (0, 0.17, 0.52), (0.36, 0.16, 0.36), M["ceramic"], 0.03)
            else:
                f.put("vanity", (0, 0.0, 0.42), (0.60, 0.42, 0.62), M["wood"], 0.006)
                f.put("bowl", (0, 0.0, 0.80), (0.52, 0.38, 0.13), M["ceramic"], 0.05)
                f.put("mirror", (0, 0.22, 1.45), (0.55, 0.012, 0.75), M["metal"])
        elif p["sys"] == "H" and p["type"] in ("ac_indoor", "ac_outdoor"):
            back = to_wall(r, p["at"])
            if p["type"] == "ac_indoor":
                f = Frame(f"{p['level']}_furniture__ac_{i}", (x + back[0] * 0.03, y + back[1] * 0.03), lv["elevation"], back)
                f.put("unit", (0, 0, 2.35), (0.86, 0.21, 0.28), M["ceramic"], 0.03)
            else:
                box(f"{p['level']}_walls__odu_{i}", (x, y, lv["elevation"] + 0.55), (0.8, 0.3, 0.55) if back[0] == 0 else (0.3, 0.8, 0.55), M["concrete"], 0, 0.02)


def frames_shades_curtains(wd):
    walls = {w["id"]: w for w in wd["walls"]}
    proj = D["exterior"].get("sunshade_projection", 0.45)
    for i, o in enumerate(wd["openings"]):
        w = walls[o["wall"]]
        lv = elev(o["level"])
        L = w["len"]
        dx, dy = (w["b"][0] - w["a"][0]) / L, (w["b"][1] - w["a"][1]) / L
        cx, cy = w["a"][0] + dx * o["offset"], w["a"][1] + dy * o["offset"]
        rz = math.atan2(dy, dx)
        zb, zt = lv["elevation"] + o["sill"], lv["elevation"] + o["sill"] + o["height"]
        t = w["t"] + 0.03
        pre = f"{o['level']}_walls__frame_{i}"
        if o["type"] == "opening":
            continue
        mat = M["door"] if o["type"] == "door" else M["frame"]
        sec = 0.06 if o["type"] == "door" else 0.045
        for sgn in (-1, 1):
            off = sgn * (o["width"] / 2 - sec / 2)
            box(pre + f"_j{sgn}", (cx + dx * off, cy + dy * off, (zb + zt) / 2), (sec, t, zt - zb), mat, rz)
        box(pre + "_h", (cx, cy, zt - sec / 2), (o["width"] - 2 * sec, t, sec), mat, rz)
        if o["type"] != "door":
            box(pre + "_s", (cx, cy, zb + sec / 2), (o["width"] - 2 * sec, t, sec), mat, rz)
            n = max(1, round(o["width"] / 0.75))
            for k in range(1, n):
                off = -o["width"] / 2 + k * o["width"] / n
                box(pre + f"_m{k}", (cx + dx * off, cy + dy * off, (zb + zt) / 2), (0.035, 0.05, zt - zb), mat, rz)
        if w["kind"] != "ext" or "normal" not in w:
            continue
        nx, ny = w["normal"]
        if D["exterior"].get("sunshades", True) and o["type"] in ("window", "ventilator", "door"):
            pr = proj if o["type"] != "door" else proj * 1.6
            d = w["t"] / 2 + pr / 2
            box(f"{o['level']}_walls__shade_{i}", (cx + nx * d, cy + ny * d, zt + 0.14), (o["width"] + 0.5, pr, 0.08), M["concrete"], rz)
        r = next((q for q in S["rooms"] if q["level"] == o["level"] and q["type"] in FC_TYPES | {"office"}
                  and rbounds(q)[0] - 0.05 <= cx - nx * 0.3 <= rbounds(q)[2] + 0.05 and rbounds(q)[1] - 0.05 <= cy - ny * 0.3 <= rbounds(q)[3] + 0.05), None)
        if r and o["type"] == "window" and room_opt(r["id"], "curtains", True):
            d = w["t"] / 2 + 0.09
            top = min(zt + 0.25, lv["elevation"] + lv["height"] - 0.4)
            for sgn in (-1, 1):
                off = sgn * (o["width"] / 2 + 0.05)
                for k in range(4):
                    box(f"{o['level']}_furniture__curtain_{i}_{sgn}_{k}", (cx + dx * (off - sgn * k * 0.07) - nx * (d + (k % 2) * 0.03), cy + dy * (off - sgn * k * 0.07) - ny * (d + (k % 2) * 0.03),
                        (lv["elevation"] + 0.05 + top) / 2), (0.075, 0.035, top - lv["elevation"] - 0.05), M["fabric"], rz, 0.015)
            box(f"{o['level']}_furniture__rod_{i}", (cx - nx * d, cy - ny * d, top + 0.02), (o["width"] + 0.5, 0.02, 0.02), M["frame"], rz)


# ------------------------------------------------------------------ exterior
def exterior(plan):
    top = S["levels"][-1]
    rs = [r for r in S["rooms"] if r["level"] == top["id"] and r["type"] not in ("terrace",)]
    x0, y0 = min(rbounds(r)[0] for r in rs), min(rbounds(r)[1] for r in rs)
    x1, y1 = max(rbounds(r)[2] for r in rs), max(rbounds(r)[3] for r in rs)
    zt = top["elevation"] + top["height"]
    if D["exterior"].get("roof", "flat") == "sloped_tile":
        for ob in list(bpy.data.objects):
            if ob.name.startswith(f"{top['id']}_ceiling__wall_ext"):
                bpy.data.objects.remove(ob, do_unlink=True)
        ov, pitch = 0.6, math.radians(24)
        a, b, c, d = x0 - ov, y0 - ov, x1 + ov, y1 + ov
        run = min(c - a, d - b) / 2
        hgt = run * math.tan(pitch)
        if (c - a) >= (d - b):
            ridge = [(a + run, (b + d) / 2, zt + hgt), (c - run, (b + d) / 2, zt + hgt)]
        else:
            ridge = [((a + c) / 2, b + run, zt + hgt), ((a + c) / 2, d - run, zt + hgt)]
        v = [(a, b, zt), (c, b, zt), (c, d, zt), (a, d, zt)] + ridge
        faces = [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)] if (c - a) >= (d - b) else [(1, 2, 5, 4), (3, 0, 4, 5), (0, 1, 4), (2, 3, 5)]
        me = bpy.data.meshes.new("roof")
        me.from_pydata(v, [], faces + [(3, 2, 1, 0)])
        me.materials.append(M["rooftile"])
        ob = bpy.data.objects.new(f"{top['id']}_ceiling__roof_tile", me)
        COL.objects.link(ob)
        sol = ob.modifiers.new("thick", "SOLIDIFY")
        sol.thickness = 0.06
        box(f"{top['id']}_ceiling__fascia", ((a + c) / 2, (b + d) / 2, zt - 0.06), (c - a, d - b, 0.10), M["accent"])
    else:
        ov = D["exterior"].get("roof_overhang", 0.45)
        for nm, cc, ss in (("s", ((x0 + x1) / 2, y0 - ov / 2), (x1 - x0 + 2 * ov, ov)), ("n", ((x0 + x1) / 2, y1 + ov / 2), (x1 - x0 + 2 * ov, ov)),
                           ("w", (x0 - ov / 2, (y0 + y1) / 2), (ov, y1 - y0)), ("e", (x1 + ov / 2, (y0 + y1) / 2), (ov, y1 - y0))):
            box(f"{top['id']}_ceiling__eave_{nm}", (cc[0], cc[1], zt - 0.06), (ss[0], ss[1], 0.12), M["concrete"])
        t = 0.14
        for nm, cc, ss in (("s", ((x0 + x1) / 2, y0, 0), (x1 - x0 + t, t, 0.06)), ("n", ((x0 + x1) / 2, y1, 0), (x1 - x0 + t, t, 0.06)),
                           ("w", (x0, (y0 + y1) / 2, 0), (t, y1 - y0 + t, 0.06)), ("e", (x1, (y0 + y1) / 2, 0), (t, y1 - y0 + t, 0.06))):
            box(f"{top['id']}_ceiling__coping_{nm}", (cc[0], cc[1], zt + plan.get("roof", {}).get("parapet", 1.2) + 0.03), ss, M["accent"])
    # gate
    plot = plan["site"]["plot"]
    gate = next((f["at"] for f in plan["site"].get("features", []) if f["type"] == "gate"), None)
    for e in plan["site"].get("edges", []):
        if e.get("kind") != "front":
            continue
        p, q = plot[e["i"]], plot[(e["i"] + 1) % len(plot)]
        L = math.dist(p, q)
        dx, dy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        g = L / 2 if not gate else max(2.0, min(L - 2.0, (gate[0] - p[0]) * dx + (gate[1] - p[1]) * dy))
        rz = math.atan2(dy, dx)
        gx, gy = p[0] + dx * g, p[1] + dy * g
        for k in range(24):
            off = -1.75 + k * 3.5 / 23
            box(f"site_gate_bar{k}", (gx + dx * off, gy + dy * off, 0.78), (0.03, 0.03, 1.4), M["frame"], rz)
        for zz in (0.12, 0.8, 1.46):
            box(f"site_gate_rail{zz}", (gx, gy, zz), (3.56, 0.04, 0.05), M["frame"], rz)
        for sgn in (-1, 1):
            box(f"site_gate_pier{sgn}", (gx + dx * sgn * 1.92, gy + dy * sgn * 1.92, 0.9), (0.3, 0.3, 1.8), M["compound"], rz)
            cyl(f"site_gate_lamp{sgn}", (gx + dx * sgn * 1.92, gy + dy * sgn * 1.92, 1.9), 0.09, 0.18, M["lamp"], segs=12)
    # planting: from the landscape layout when it exists, otherwise a default scatter
    if LAND:
        for ob in list(bpy.data.objects):
            if ob.name.startswith("site_planting"):
                bpy.data.objects.remove(ob, do_unlink=True)
        for i, t in enumerate(LAND["trees"]):
            if t["kind"] == "palm":
                palm(f"site_palm{i}", t["at"], min(t["height_m"], 8.5), i)
            else:
                tree(f"site_tree{i}", t["at"], min(t["height_m"], 6.0), min(t["canopy_m"], 4.5))
        for i, sp in enumerate(LAND["screen"]):
            for k in range(5):
                a = k * 1.3 + i
                cyl(f"site_bamboo{i}_{k}", (sp[0] + 0.18 * math.cos(a), sp[1] + 0.18 * math.sin(a), 1.9), 0.022, 3.8, M["trunk"], segs=6)
                blob(f"site_bamboo{i}_l{k}", (sp[0] + 0.3 * math.cos(a), sp[1] + 0.3 * math.sin(a), 2.4 + 0.35 * k), 0.38, M["leaf"], 1.5)
        for i, sp in enumerate(LAND["shrubs"]):
            blob(f"site_shrub{i}", (sp[0], sp[1], 0.32), 0.30 + 0.07 * (i % 3), M["leaf"], 0.9)
        for i, l in enumerate(LAND["lights"]):
            cyl(f"site_glight{i}", (l["at"][0], l["at"][1], 0.3), 0.04, 0.6, M["frame"], segs=8)
            cyl(f"site_glight{i}_lamp", (l["at"][0], l["at"][1], 0.62), 0.05, 0.05, M["lamp"], segs=8)
        return
    xs, ys = [p[0] for p in plot], [p[1] for p in plot]
    px0, py0, px1, py1 = min(xs), min(ys), max(xs), max(ys)
    feats = [f["at"] for f in plan["site"].get("features", [])]
    spots = [(px1 - 0.9, py0 + 0.9), (px0 + 0.9, py0 + 0.9), (px1 - 0.9, py1 - 0.9), (px0 + 0.9, py1 - 0.9)]
    spots = [s for s in spots if all(math.dist(s, f) > 1.6 for f in feats)][: D["exterior"].get("palms", 3)]
    for i, s in enumerate(spots):
        palm(f"site_palm{i}", s, 6.5 + i * 0.9, i)
    for i in range(8):
        t = i / 7
        s = (px0 + 0.45, py0 + 2.5 + t * (py1 - py0 - 6)) if i % 2 == 0 else (px1 - 0.45, py0 + 2.5 + t * (py1 - py0 - 6))
        if all(math.dist(s, f) > 1.2 for f in feats):
            blob(f"site_shrub{i}", (s[0], s[1], 0.3), 0.36 + 0.08 * (i % 3), M["leaf"], 0.85)


def tree(name, at, height, canopy):
    cyl(name + "_trunk", (at[0], at[1], height * 0.3), 0.09, height * 0.6, M["trunk"], r2=0.06, segs=8)
    for k in range(7):
        a = k * 0.9
        r = canopy * 0.22
        blob(f"{name}_c{k}", (at[0] + r * math.cos(a) * (k > 0), at[1] + r * math.sin(a) * (k > 0), height * (0.62 + 0.06 * (k % 3))), canopy * 0.30, M["leaf"], 0.8)


def palm(name, at, height, seed):
    lean = (0.5 * math.cos(seed * 2.1), 0.5 * math.sin(seed * 2.1))
    segs = 7
    for k in range(segs):
        t0, t1 = k / segs, (k + 1) / segs
        cyl(f"{name}_t{k}", (at[0] + lean[0] * ((t0 + t1) / 2) ** 2, at[1] + lean[1] * ((t0 + t1) / 2) ** 2, height * (t0 + t1) / 2), 0.17 - 0.07 * t0, height / segs + 0.05, M["trunk"],
            r2=0.17 - 0.07 * t1, segs=10)
    top = Vector((at[0] + lean[0], at[1] + lean[1], height))
    for k in range(11):
        az = k * 2 * math.pi / 11 + seed
        droop = 0.55 + 0.25 * ((k * 7 + seed) % 3)
        v, f = [], []
        n = 8
        for j in range(n + 1):
            s = j / n
            r = 3.0 * s
            z = 0.9 * s - droop * 2.2 * s * s
            wdt = 0.42 * (1 - s) ** 0.6 * (0.3 + 0.7 * min(1, s * 5))
            ca, sa = math.cos(az), math.sin(az)
            v += [(r * ca - wdt * sa, r * sa + wdt * ca, z - 0.10), (r * ca, r * sa, z + 0.04), (r * ca + wdt * sa, r * sa - wdt * ca, z - 0.10)]
            if j:
                b = (j - 1) * 3
                f += [(b, b + 3, b + 4, b + 1), (b + 1, b + 4, b + 5, b + 2)]
        me = bpy.data.meshes.new(f"{name}_f{k}")
        me.from_pydata(v, [], f)
        me.materials.append(M["leaf"])
        ob = bpy.data.objects.new(f"{name}_f{k}", me)
        ob.location = top
        COL.objects.link(ob)
    for k in range(4):
        blob(f"{name}_nut{k}", (top.x + 0.16 * math.cos(k * 1.6), top.y + 0.16 * math.sin(k * 1.6), top.z - 0.22), 0.11, M["wood_dark"])


# ------------------------------------------------------------------ world, cameras, render
def world_and_sun(plan):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("kbs_sky")
    try:
        w.use_nodes = True
    except Exception:
        pass
    nt = w.node_tree
    bg = nt.nodes.get("Background") or nt.nodes.new("ShaderNodeBackground")
    if not nt.nodes.get("World Output"):
        out = nt.nodes.new("ShaderNodeOutputWorld")
        nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    tod = D["exterior"].get("time", "morning")
    el, az = {"morning": (38, 105), "noon": (72, 170), "evening": (22, 255)}.get(tod, (38, 105))
    sky = nt.nodes.new("ShaderNodeTexSky")
    try:
        kinds = [i.identifier for i in sky.bl_rna.properties["sky_type"].enum_items]
        sky.sky_type = next(k for k in ("MULTIPLE_SCATTERING", "NISHITA", "SINGLE_SCATTERING", "HOSEK_WILKIE") if k in kinds)
        sky.sun_disc = False
        sky.sun_elevation = math.radians(el)
        sky.sun_rotation = math.radians(az)
    except Exception:
        pass
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 0.22
    sc.world = w
    d = Vector((math.cos(math.radians(el)) * math.sin(math.radians(az)), math.cos(math.radians(el)) * math.cos(math.radians(az)), math.sin(math.radians(el))))
    sd = bpy.data.lights.new("sun", "SUN")
    sd.energy = 6.0 if tod != "evening" else 3.5
    sd.color = (1.0, 0.95, 0.88) if tod != "evening" else (1.0, 0.78, 0.58)
    sd.angle = math.radians(1.2)
    so = bpy.data.objects.new("site_sun", sd)
    so.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    COL.objects.link(so)


def add_cam(name, loc, look, lens=24.0, ortho=None):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cd.clip_start, cd.clip_end = 0.05, 500
    if ortho:
        cd.type = "ORTHO"
        cd.ortho_scale = ortho
    ob = bpy.data.objects.new(name, cd)
    ob.location = loc
    ob.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    COL.objects.link(ob)
    return ob


def cameras(plan, items):
    cams = {"ext": [], "int": [], "doll": []}
    x0, y0, x1, y1 = S["bounds"]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    span = max(x1 - x0, y1 - y0)
    top = S["levels"][-1]
    H = top["elevation"] + top["height"]
    cen = Vector((cx, cy, 0))
    plot = plan["site"]["plot"]
    fn = Vector((0, 1, 0))
    rw = 6.0
    for e in plan["site"].get("edges", []):
        if e.get("kind") == "front":
            p, q = plot[e["i"]], plot[(e["i"] + 1) % len(plot)]
            mid = Vector(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0))
            fn = (mid - cen).normalized()
            rw = (e.get("road") or {}).get("width", 6.0)
            front_mid = mid
            break
    else:
        front_mid = cen + fn * span / 2
    side = Vector((-fn.y, fn.x, 0))
    cams["ext"].append(add_cam("ext_1_street", front_mid + fn * (rw + 3.5) + side * span * 0.38 + Vector((0, 0, 1.6)), (cx, cy, H * 0.48), 22))
    cams["ext"].append(add_cam("ext_2_aerial", front_mid + fn * span * 0.75 - side * span * 0.85 + Vector((0, 0, span * 0.85)), (cx, cy, H * 0.3), 30))
    cams["ext"].append(add_cam("ext_3_rear", cen - fn * span * 1.15 + side * span * 0.7 + Vector((0, 0, 5.5)), (cx, cy, H * 0.45), 26))
    want = D["render"].get("interior_types", [])
    for r in S["rooms"]:
        if r["type"] not in want or len(r["poly"]) != 4:
            continue
        lv = elev(r["level"])
        a, b, c, d = rbounds(r)
        its = [i["at"] for i in items if i["room"] == r["id"] and i["kind"] in ("bed", "sofa", "dining_table", "counter", "desk", "tv_unit")]
        focus = (sum(i[0] for i in its) / len(its), sum(i[1] for i in its) / len(its)) if its else ((a + c) / 2, (b + d) / 2)
        corners = [(a + 0.45, b + 0.45), (c - 0.45, b + 0.45), (c - 0.45, d - 0.45), (a + 0.45, d - 0.45)]
        blocks = [i for i in items if i["room"] == r["id"]]

        def score(k):
            near = min((max(abs(k[0] - i["at"][0]) - i["size"][0] / 2, abs(k[1] - i["at"][1]) - i["size"][1] / 2) for i in blocks), default=9)
            return math.dist(k, focus) - (5 if near < 0.55 else 0)
        cp = max(corners, key=score)
        look = ((a + c) / 2 * 0.5 + focus[0] * 0.5, (b + d) / 2 * 0.5 + focus[1] * 0.5, lv["elevation"] + 0.95)
        cams["int"].append(add_cam(f"int_{r['id']}_{r['type']}", (cp[0], cp[1], lv["elevation"] + 1.45), look, 15))
    for i, l in enumerate(S["levels"]):
        cams["doll"].append((add_cam(f"doll_{l['id']}", (cx - span * 0.55, cy - span * 0.95, l["elevation"] + span * 1.25), (cx, cy, l["elevation"]), 32), i))
    return cams


def setup_render(quality, engine="cycles", device="auto"):
    """cycles = path-traced stills (CPU or GPU). eevee = Blender's real-time engine (needs a GPU / display)."""
    sc = bpy.context.scene
    q = QUALITY[quality]
    if engine == "eevee":
        for name in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
            try:
                sc.render.engine = name
                break
            except Exception:
                continue
        for attr, val in (("use_raytracing", True), ("taa_render_samples", max(32, q["spp"])), ("use_shadows", True), ("use_gtao", True)):
            try:
                setattr(sc.eevee, attr, val)
            except Exception:
                pass
    else:
        sc.render.engine = "CYCLES"
        sc.cycles.device = "CPU"
        if device in ("auto", "gpu"):
            try:
                prefs = bpy.context.preferences.addons["cycles"].preferences
                for kind in ("OPTIX", "CUDA", "METAL", "HIP", "ONEAPI"):
                    try:
                        prefs.compute_device_type = kind
                        prefs.get_devices()
                        gpus = [d for d in prefs.devices if d.type != "CPU"]
                        if gpus:
                            for d in prefs.devices:
                                d.use = d.type != "CPU"
                            sc.cycles.device = "GPU"
                            print("cycles GPU:", kind, [d.name for d in gpus])
                            break
                    except Exception:
                        continue
            except Exception:
                pass
        sc.cycles.samples = q["spp"]
        sc.cycles.use_adaptive_sampling = True
        sc.cycles.max_bounces = 8
        sc.cycles.diffuse_bounces = 5
        sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
        try:
            sc.cycles.use_denoising = True
        except Exception:
            pass
    sc.render.resolution_x, sc.render.resolution_y = q["res"]
    sc.render.image_settings.file_format = "PNG"
    for vt in ("AgX", "Filmic", "Standard"):
        try:
            sc.view_settings.view_transform = vt
            break
        except Exception:
            continue
    try:
        sc.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass


def set_level_visibility(upto, hide_ceiling_of):
    ids = [l["id"] for l in S["levels"]]
    for ob in bpy.data.objects:
        li = next((i for i, l in enumerate(ids) if ob.name.startswith(l + "_")), None)
        if li is None:
            ob.hide_render = False
            continue
        ob.hide_render = li > upto or (hide_ceiling_of is not None and li == hide_ceiling_of and "_ceiling__" in ob.name)


def render_all(cams, out, shots, only=None):
    sc = bpy.context.scene
    made = []

    def go(cam, exposure):
        if only and only not in cam.name:
            return
        sc.camera = cam
        sc.view_settings.exposure = exposure
        sc.render.filepath = str(out / f"{cam.name}.png")
        bpy.ops.render.render(write_still=True)
        made.append(sc.render.filepath)
        print("rendered", cam.name, flush=True)
    top = len(S["levels"]) - 1
    if "ext" in shots:
        set_level_visibility(top, None)
        for c in cams["ext"]:
            go(c, -0.7)
    if "int" in shots:
        set_level_visibility(top, None)
        for c in cams["int"]:
            go(c, 0.4)
    if "doll" in shots:
        for c, i in cams["doll"]:
            set_level_visibility(i, i)
            go(c, -0.2)
        set_level_visibility(top, None)
    return made


def export(proj, out):
    """GLB for the VR viewer (flat colours, level-prefixed names kept) and FBX for Unity."""
    for m in bpy.data.materials:
        if not m.node_tree:
            continue
        for n in m.node_tree.nodes:
            if n.type == "BSDF_PRINCIPLED":
                for l in list(n.inputs["Base Color"].links) + list(n.inputs["Normal"].links):
                    m.node_tree.links.remove(l)
    hd = proj / "10_vr" / "model_hd.glb"
    for ob in bpy.data.objects:
        ob.hide_render = False
    bpy.ops.export_scene.gltf(filepath=str(hd), export_format="GLB", export_apply=True, export_cameras=False, export_lights=False, export_yup=True)
    try:
        bpy.ops.export_scene.fbx(filepath=str(out / f"{proj.name}.fbx"), apply_unit_scale=True, use_mesh_modifiers=True, object_types={"MESH"})
    except Exception as e:  # FBX add-on missing in some builds
        print("FBX export skipped:", e)
    return hd


def build(proj, quality="draft", shots=("ext", "int", "doll"), render=True, roof=None, time=None, engine="cycles", device="auto", only=None):
    global COL, D, S, LAND
    proj = Path(proj).resolve()
    out = proj / "09_visuals" / "blender"
    (out / "renders").mkdir(parents=True, exist_ok=True)
    need = {"model": proj / "10_vr" / "model.glb", "scene": proj / "10_vr" / "scene.json", "walls": proj / "03_design" / "walls.json",
            "furn": proj / "07_interiors" / "furniture_layout.json", "mep": proj / "06_mep" / "mep.json", "plan": proj / "03_design" / "plan.json"}
    missing = [k for k, f in need.items() if not f.exists()]
    if missing:
        raise SystemExit(f"Missing pipeline outputs {missing}. Run: python3 scripts/kbs.py all {proj.name}")
    S = json.loads(need["scene"].read_text())
    lf = proj / "07b_landscape" / "landscape.json"
    LAND = json.loads(lf.read_text()) if lf.exists() else None
    plan = json.loads(need["plan"].read_text())
    df = proj / "07_interiors" / "design.json"
    user = json.loads(df.read_text()) if df.exists() else {}
    D = json.loads(json.dumps(DEFAULT_DESIGN))
    for k, v in user.items():
        if isinstance(v, dict) and isinstance(D.get(k), dict):
            D[k].update(v)
        else:
            D[k] = v
    if roof:
        D["exterior"]["roof"] = roof
    if time:
        D["exterior"]["time"] = time

    bpy.ops.wm.read_factory_settings(use_empty=True)
    COL = bpy.context.scene.collection
    bpy.ops.import_scene.gltf(filepath=str(need["model"]))
    for ob in list(bpy.data.objects):
        if "_furniture__" in ob.name or ob.type == "EMPTY":
            bpy.data.objects.remove(ob, do_unlink=True)
    make_materials()
    items = json.loads(need["furn"].read_text())["items"]
    furnish(items, None)
    false_ceilings()
    lights_fans_fixtures(json.loads(need["mep"].read_text()), quality)
    frames_shades_curtains(json.loads(need["walls"].read_text()))
    exterior(plan)
    world_and_sun(plan)
    x0, y0, x1, y1 = S["bounds"]
    cyl("site_ground_far", ((x0 + x1) / 2, (y0 + y1) / 2, -0.30), 900, 0.1, M["ground"], segs=48)
    cams = cameras(plan, items)
    setup_render(quality, engine, device)
    bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{proj.name}.blend"))
    made = render_all(cams, out / "renders", shots, only) if render else []
    hd = export(proj, out)
    stats = {"objects": len(bpy.data.objects), "meshes": len(bpy.data.meshes), "materials": len(bpy.data.materials), "renders": len(made),
             "blend": str(out / f"{proj.name}.blend"), "model_hd": str(hd), "roof": D["exterior"]["roof"], "blender": bpy.app.version_string, "engine": bpy.context.scene.render.engine, "quality": quality}
    (out / "build_info.json").write_text(json.dumps(stats, indent=1))
    print("kbs_studio:", json.dumps(stats))
    return stats


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    if not argv:
        raise SystemExit(__doc__)
    opt = {"quality": "draft", "shots": "ext,int,doll", "roof": None, "time": None, "engine": "cycles", "device": "auto", "only": None}
    render = True
    i = 1
    while i < len(argv):
        if argv[i] == "--no-render":
            render = False
            i += 1
        else:
            opt[argv[i].lstrip("-")] = argv[i + 1]
            i += 2
    build(argv[0], opt["quality"], tuple(opt["shots"].split(",")), render, opt["roof"], opt["time"], opt["engine"], opt["device"], opt["only"])
