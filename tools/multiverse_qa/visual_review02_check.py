#!/usr/bin/env python3
"""Targeted static regression checks for Visual Review 02."""
from collections import deque
from pathlib import Path
import json, struct
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
def load(p): return json.loads((ROOT / p).read_text())
layouts = {d['name']:d for d in load('data/layouts/layouts.json')['layouts']}
def grid(name):
    d=layouts[name+'_Layout']
    w,h=d['width'],d['height']
    return w,h,struct.unpack('<'+'H'*w*h,(ROOT/d['blockdata_filepath']).read_bytes())
def walk(w,h,b,x,y):
    return 0<=x<w and 0<=y<h and not b[y*w+x]&0xc00
def reachable(w,h,b,entry):
    assert walk(w,h,b,*entry),entry
    seen={entry};q=deque([entry])
    while q:
        x,y=q.popleft()
        for p in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if p not in seen and walk(w,h,b,*p):
                seen.add(p);q.append(p)
    return seen

rails={0x25c,0x25e,0x26c,0x26e,0x264,0x266}
for name,bridges in [('LittlerootTown',[(29,13,15),(29,40,45)]),('Route102',[(32,17,24),(51,23,27)]),('EvermereLakeside',[(20,22,28)])]:
    w,h,b=grid(name)
    count=0
    for x,top,bottom in bridges:
        for y in range(top,bottom+1):
            assert walk(w,h,b,x,y),(name,x,y,'bridge deck blocked')
            for xx in (x-1,x+1):
                assert b[y*w+xx]&1023 in rails and not walk(w,h,b,xx,y),(name,xx,y,'rail not blocked')
                count+=1
        assert walk(w,h,b,x,top-1) and walk(w,h,b,x,bottom+1),(name,'bridge approaches')
    print(f'PASS {name}: {count} rail cells blocked; all deck/approach cells walkable')

w,h,b=grid('DrescoCity')
for x,y in [(13,18),(37,29),(26,51),(42,62)]:
    for dx in range(3):
        for dy in range(2):
            assert walk(w,h,b,x+dx,y+dy),(x+dx,y+dy,'truck obstructs the road')
seen=reachable(w,h,b,(14,36))
for x,y in [(28,51),(29,50),(52,38),(14,19),(43,63)]:
    # A door's warp may be impassable; its neighboring approach must be reachable.
    assert (x,y) in seen or any(p in seen for p in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]),(x,y,'unreachable from gym')
print(f'PASS Dresco: 24 playable road cells cleared; {len(seen)} tiles reachable from gym area')

w,h,b=grid('DrescoCity_RedDoor_1F')
events=load('data/maps/DrescoCity_RedDoor_1F/map.json')['warp_events']
assert [(e['x'],e['y']) for e in events]==[(5,6),(1,2)]
assert (1,2) in reachable(w,h,b,(5,6))
assert b[7*w+5]&0xc00
p=ROOT/'data/tilesets/primary/dresco_hideout'
attrs=struct.unpack('<512H',(p/'metatile_attributes.bin').read_bytes())
assert attrs[b[6*w+5]&1023]==0x65 and attrs[b[2*w+1]&1023]==0xeb
w,h,b=grid('DrescoCity_RedDoor_2F')
assert walk(w,h,b,2,2) and attrs[b[2*w+2]&1023]==0xee
assert (5,2) in reachable(w,h,b,(2,2)) or (5,3) in reachable(w,h,b,(2,2))
print('PASS Red Door: floor mat and exit match; stair return index and bookshelf approach retained')

p=ROOT/'data/tilesets/secondary/galaxy_route_sky/metatiles.bin'
m=struct.unpack('<6144H',p.read_bytes())
for i in (0x30,0x31,0x3c,0x3d):assert m[12*i+4:12*i+6]==(0,0)
w,h,b=grid('GalaxyRoute')
for x in (14,15,36,37,52,53):
    for y in (31,32,33):
        assert walk(w,h,b,x,y),(x,y,'blocked stair')
print('PASS Galaxy Route: crystal overlays removed at 3 stair bases; stairs remain walkable')

im=Image.open(ROOT/'graphics/pokemon/fizli/anim_front.png')
assert im.mode=='P' and im.size==(64,128)
for y in [49,112]:
    for x in [28,33]:
        assert tuple(im.getpixel((x+dx,y+dy)) for dy in range(4) for dx in range(3))==(1,1,1,1,12,1,1,12,1,1,1,1)
print('PASS Fizli: matching eye shapes in both animation frames; native 4bpp dimensions')
print('ALL VISUAL REVIEW 02 STATIC CHECKS PASSED')
