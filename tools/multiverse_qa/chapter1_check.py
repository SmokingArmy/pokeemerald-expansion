#!/usr/bin/env python3
"""Static Chapter 1 regression checks from the checkout root (requires Pillow)."""
from pathlib import Path
from collections import deque
import json
import re
import struct
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
def read(path): return (ROOT / path).read_text()
def load(path): return json.loads(read(path))
def fail(message): raise AssertionError(message)

layouts = {x["id"]: x for x in load("data/layouts/layouts.json")["layouts"]}
groups = load("data/maps/map_groups.json")

def grid_for(name):
    event = load(f"data/maps/{name}/map.json")
    layout = layouts[event["layout"]]
    w,h=layout["width"],layout["height"]
    raw=(ROOT/layout["blockdata_filepath"]).read_bytes()
    assert len(raw)==2*w*h, (name,"layout size")
    a=struct.unpack(f"<{w*h}H",raw)
    def walk(x,y):
        return 0<=x<w and 0<=y<h and (a[y*w+x]&0xC00)==0
    return event,layout,walk,a

def check_map(name, entry):
    event,layout,walk,a=grid_for(name)
    assert any(name in group for key,group in groups.items() if key!="group_order")
    assert walk(*entry), (name,"entry is blocked")
    w,h=layout["width"],layout["height"]
    assert all(not walk(x,y) for x in range(w) for y in (0,h-1) if (x,y) not in [(7,16),(8,16),(9,16)])
    assert all(not walk(x,y) for y in range(h) for x in (0,w-1))
    todo=deque([entry]); seen={entry}
    while todo:
        x,y=todo.popleft()
        for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if p not in seen and walk(*p):seen.add(p);todo.append(p)
    def adjacent(x,y):
        return any(p in seen for p in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)])
    for e in event["object_events"]:
        assert walk(e["x"],e["y"]), (name,e["script"],"object on collision")
        assert adjacent(e["x"],e["y"]), (name,e["script"],"inaccessible object")
    for s in event["bg_events"]:
        assert adjacent(s["x"],s["y"]), (name,s["script"],"inaccessible sign")
    for c in event["coord_events"]:
        assert (c["x"],c["y"]) in seen, (name,c["script"],"unreachable trigger")
    scripts=read(f"data/maps/{name}/scripts.inc")
    assert f"{name}_MapScripts::" in scripts
    assert f'data/maps/{name}/scripts.inc' in read("data/event_scripts.s")
    for e in event["bg_events"]+event["object_events"]+event["coord_events"]:
        assert re.search(r"^"+re.escape(e["script"])+r"::?$",scripts,re.M), (name,"missing script",e["script"])
    print(f"PASS {name}: {w}x{h}, {len(seen)} reachable tiles, all interactions and exit reachable")

check_map("DrescoCity_Gym",(8,15))
check_map("EvermereRiftPocket",(10,19))
for name,xy in [("DrescoCity",(14,36)),("EvermereLakeside",(31,8))]:
    _,_,walk,_=grid_for(name)
    assert walk(*xy),(name,"blocked return")
    print(f"PASS {name}: return point {xy} walkable")

# All custom creatures, including the one defined in species_info.h rather than the family file.
species=re.findall(r"\[SPECIES_([A-Z0-9_]+)\]\s*=\s*\{",read("src/data/pokemon/species_info/multiverse_families.h"))+["OMNEXION"]
for name in species:
    p=ROOT/"graphics/pokemon"/name.lower()
    for fn,size in [("anim_front.png",(64,128)),("back.png",(64,64)),("icon.png",(32,64)),("overworld.png",None)]:
        a=Image.open(p/fn)
        assert a.mode=="P" and a.getextrema()[0]==0 and a.getextrema()[1]<=15,(name,fn,"invalid indexed sprite")
        assert size is None or a.size==size,(name,fn,"incorrect dimensions")
        if size is None:
            assert a.height in (16,32,48,64) and a.width==a.height*(16 if name=="OMNEXION" else 6),(name,fn,"incorrect frame layout")
    for fn in ["normal.pal","shiny.pal","overworld_normal.pal","overworld_shiny.pal"]:
        lines=(p/fn).read_text().splitlines()
        assert lines[0]=="JASC-PAL" and int(lines[2])==16 and len(lines[3:])==16,(name,fn,"invalid palette")
        assert all(len(l.split())==3 and all(0<=int(c)<=255 for c in l.split()) for l in lines[3:]),(name,fn,"invalid RGB")
print(f"PASS {len(species)} custom species: front/back, overworld, icon and normal/shiny palettes")

world=load("src/data/wild_encounters.json")
pocket=next(e for g in world["wild_encounter_groups"] for e in g.get("encounters",[]) if e.get("map")=="MAP_EVERMERE_RIFT_POCKET")
assert len(pocket["land_mons"]["mons"])==12
for e in pocket["land_mons"]["mons"]:
    assert e["species"].removeprefix("SPECIES_") in species and 9<=e["min_level"]<=e["max_level"]<=12
    assert e["species"]!="SPECIES_NEXSPARK"
print("PASS rift pocket encounter table: 12 entries, no story-only Nexspark")
print("ALL CHAPTER 1 STATIC CHECKS PASSED")
