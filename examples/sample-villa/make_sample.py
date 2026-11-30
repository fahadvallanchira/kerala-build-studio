#!/usr/bin/env python3
"""Writes plan.json for the sample: a 4-bedroom G+1 house on a 12.2 x 18.3 m (5.5 cent) plot, road on the north."""
import json
from pathlib import Path

OX, OY = 1.2, 1.8  # building origin inside the plot (west yard 1.2 m, rear yard 1.8 m)


def R(i, name, typ, lvl, u, v, w, d):
    return {"id": i, "name": name, "type": typ, "level": lvl, "rect": [round(OX + u, 3), round(OY + v, 3), w, d]}


def O(typ, lvl, u, v, w, **kw):
    return {"type": typ, "level": lvl, "at": [round(OX + u, 3), round(OY + v, 3)], "width": w, **kw}


rooms = [
    R("GF-POR", "Car Porch", "porch", "GF", 0, 8.6, 3.2, 4.6), R("GF-SIT", "Sit-out", "sitout", "GF", 3.2, 11.0, 2.4, 2.2),
    R("GF-LIV", "Living", "living", "GF", 5.6, 8.6, 4.2, 4.6), R("GF-OFF", "Home Office", "office", "GF", 3.2, 8.6, 2.4, 2.4),
    R("GF-HAL", "Hall", "hall", "GF", 3.2, 3.8, 2.4, 4.8), R("GF-STR", "Stair", "stair", "GF", 0, 5.4, 3.2, 3.2),
    R("GF-DIN", "Dining", "dining", "GF", 5.6, 4.8, 4.2, 3.8), R("GF-KIT", "Kitchen", "kitchen", "GF", 5.6, 1.6, 4.2, 3.2),
    R("GF-WRK", "Work Area", "work_area", "GF", 5.6, 0, 4.2, 1.6), R("GF-BD3", "Bedroom 3", "bedroom", "GF", 0, 0, 3.2, 3.8),
    R("GF-T3", "Bed 3 Bath", "toilet", "GF", 0, 3.8, 2.0, 1.6), R("GF-POO", "Pooja", "pooja", "GF", 2.0, 3.8, 1.2, 1.6),
    R("GF-PAS", "Passage", "lobby", "GF", 3.2, 2.0, 2.4, 1.8), R("GF-T1", "Common Bath", "toilet", "GF", 3.2, 0, 2.4, 2.0),
    R("FF-MBR", "Master Bedroom", "master_bedroom", "FF", 5.6, 8.6, 4.2, 4.6), R("FF-MT", "Master Bath", "toilet", "FF", 3.2, 11.0, 2.4, 2.2),
    R("FF-DRS", "Dressing", "dressing", "FF", 3.2, 9.8, 2.4, 1.2), R("FF-PAS", "Passage", "lobby", "FF", 3.2, 8.6, 2.4, 1.2),
    R("FF-BD2", "Bedroom 2", "bedroom", "FF", 0, 8.6, 3.2, 4.6), R("FF-STR", "Stair", "stair", "FF", 0, 5.4, 3.2, 3.2),
    R("FF-LOB", "Lobby", "lobby", "FF", 3.2, 3.8, 2.4, 4.8), R("FF-FAM", "Family Lounge", "family", "FF", 5.6, 4.8, 4.2, 3.8),
    R("FF-LAU", "Laundry", "laundry", "FF", 0, 3.8, 1.2, 1.6), R("FF-T2", "Common Bath", "toilet", "FF", 1.2, 3.8, 2.0, 1.6),
    {"id": "FF-TER", "name": "Open Terrace", "type": "terrace", "level": "FF",
     "polygon": [[OX + u, OY + v] for u, v in [(0, 0), (9.8, 0), (9.8, 4.8), (5.6, 4.8), (5.6, 3.8), (0, 3.8)]]},
]
openings = [
    O("door", "GF", 5.6, 12.1, 1.1, tag="MD"), O("opening", "GF", 7.7, 8.6, 2.4, height=2.4), O("door", "GF", 4.4, 8.6, 0.9),
    O("opening", "GF", 5.6, 6.8, 1.8, height=2.4), O("opening", "GF", 3.2, 6.0, 1.0, height=2.4), O("door", "GF", 7.7, 4.8, 1.0),
    O("door", "GF", 8.8, 1.6, 0.9), O("door", "GF", 9.8, 0.8, 0.9), O("door", "GF", 3.2, 4.6, 0.8), O("opening", "GF", 4.4, 3.8, 1.2, height=2.4),
    O("door", "GF", 3.2, 2.9, 0.9), O("door", "GF", 4.4, 2.0, 0.75), O("door", "GF", 1.0, 3.8, 0.75),
    O("window", "GF", 7.7, 13.2, 1.8), O("window", "GF", 9.8, 10.9, 1.5), O("window", "GF", 9.8, 6.7, 1.5), O("window", "GF", 9.8, 3.2, 1.2, sill=1.05, height=1.2),
    O("window", "GF", 7.7, 0, 1.0), O("window", "GF", 1.6, 0, 1.5), O("window", "GF", 0, 1.9, 1.2), O("ventilator", "GF", 0, 4.6, 0.6, sill=1.8, height=0.6),
    O("ventilator", "GF", 4.4, 0, 0.6, sill=1.8, height=0.6), O("window", "GF", 3.2, 9.8, 1.0), O("window", "GF", 0, 7.0, 1.0),
    O("door", "FF", 5.6, 9.2, 0.9), O("door", "FF", 3.2, 9.2, 0.9), O("opening", "FF", 4.4, 8.6, 1.2, height=2.4), O("door", "FF", 5.6, 10.4, 0.75),
    O("door", "FF", 4.4, 11.0, 0.75), O("opening", "FF", 5.6, 6.6, 1.8, height=2.4), O("opening", "FF", 3.2, 6.0, 1.0, height=2.4),
    O("door", "FF", 7.7, 4.8, 2.4, height=2.4), O("door", "FF", 4.4, 3.8, 0.9), O("door", "FF", 3.2, 4.6, 0.75), O("door", "FF", 0.6, 3.8, 0.75),
    O("window", "FF", 7.7, 13.2, 1.8), O("window", "FF", 9.8, 10.9, 1.5), O("ventilator", "FF", 4.4, 13.2, 0.6, sill=1.8, height=0.6),
    O("window", "FF", 1.6, 13.2, 1.5), O("window", "FF", 0, 10.9, 1.2), O("window", "FF", 9.8, 6.7, 1.5), O("ventilator", "FF", 2.2, 3.8, 0.6, sill=1.8, height=0.6),
    O("window", "FF", 0, 7.0, 1.0),
]
plan = {
    "schema": "kbs-plan/1",
    "project": {"name": "Sample Villa - Kakkanad", "client": "Sample client", "occupancy": "A1", "dwelling_units": 1, "occupants": 5,
                "location": {"lsg_type": "municipality", "lsg_name": "Thrikkakara Municipality", "district": "Ernakulam", "village": "", "survey_no": ""},
                "budget_inr": {"construction": 6500000, "interior": 1500000}},
    "site": {"plot": [[0, 0], [12.2, 0], [12.2, 18.3], [0, 18.3]],
             "edges": [{"i": 0, "kind": "rear"}, {"i": 1, "kind": "side"},
                       {"i": 2, "kind": "front", "road": {"name": "Municipal road", "width": 6.0, "class": "unnotified"}}, {"i": 3, "kind": "side"}],
             "flags": {"crz": False, "paddy_wetland": False, "airport_km": 26, "railway_m": 900, "monument_m": None, "overhead_line_kv": None, "eco_sensitive": False, "slope_deg": 2},
             "features": [{"type": "gate", "at": [2.8, 18.3]}, {"type": "septic_tank", "at": [3.2, 16.8], "size": [2.0, 0.9]},
                          {"type": "soak_pit", "at": [1.4, 16.8]}, {"type": "well", "at": [10.9, 16.9]}],
             "parking": {"cars": 1}, "paved_area": 38, "rwh_tank_litres": 0, "solar_kw": 0},
    "levels": [{"id": "GF", "name": "Ground Floor", "elevation": 0.45, "height": 3.15}, {"id": "FF", "name": "First Floor", "elevation": 3.6, "height": 3.15}],
    "rooms": rooms, "openings": openings,
    "stairs": [{"level": "GF", "rect": [OX, OY + 5.4, 3.2, 3.2]}],
    "roof": {"type": "flat", "parapet": 1.2},
    "services": {"ac_rooms": ["FF-MBR", "FF-BD2", "GF-BD3", "GF-OFF"]},
}
here = Path(__file__).parent
(here / "plan.json").write_text(json.dumps(plan, indent=1))
brief = {"client": "Sample client", "family": "2 adults, 2 children, 1 parent", "plot": "5.5 cents, 12.2 x 18.3 m, road on north (6 m)",
         "rooms": ["4 bedrooms (1 on ground floor for parent)", "home office", "pooja", "car porch for 1 car", "open terrace"],
         "style": "contemporary tropical, flat roof with deep overhangs", "budget_inr": {"construction": 6500000, "interior": 1500000},
         "priorities": ["cross ventilation", "ground-floor bedroom", "low maintenance"], "reference_images": []}
(here / "brief.json").write_text(json.dumps(brief, indent=1))
print("wrote plan.json, brief.json")
