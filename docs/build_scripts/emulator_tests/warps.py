from bot import *
import sys,re
b=Bot('bot.gba','u.sav')
from go import BOOT
b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300)
ML='LittlerootTown LittlerootTown_BrendansHouse_1F LittlerootTown_BrendansHouse_2F LittlerootTown_MaysHouse_1F LittlerootTown_MaysHouse_2F LittlerootTown_ProfessorBirchsLab EvermereStarterGrove Route101 OldaleTown OldaleTown_House1 OldaleTown_House2 OldaleTown_Mart OldaleTown_PokemonCenter_1F Route102 Route102_OldMansHouse DrescoCity DrescoCity_RedDoor_1F DrescoCity_RedDoor_2F DrescoCity_RedDoor_Lab GalaxyRoute NebulaneBase'.split()
print('boot',b.map,b.pos,b.ow);JS={m:json.load(open(R+f'data/maps/{m}/map.json')) for m in ML};IDN={json.load(open(R+f'data/maps/{m}/map.json'))['id']:m for m in MAPS.values()}
def prep():
    b.var(0x4083,5);b.var(0x4092,7);b.flag(0x860,1);b.flag(0x51,1);b.var(0x40F9,2);b.step(2)
prep();S=[];bad=[]
def clear():
    for _ in range(30):
        if b.settle(30):return
        b.tap('B',4,12)
def enter(m,x,y,label,want=None):
    global bad
    o=None
    b.warp(m,x,y) if 0 else None
    for d,(dx,dy) in DV.items():
        p=(x-dx,y-dy)
        b.warp(m,*p);clear()
        w,h,g=b.grid()
        if b.map!=m or b.pos!=p:continue
        if not(0<=p[0]<w-14 and 0<=p[1]<h-13):continue
        v=g[(p[1]+7)*w+p[0]+7]
        if v>>10&3:continue
        for _ in range(3):
            b.step(20,(d,));b.step(20)
            if b.map!=m or b.lock:break
        b.step(170);clear()
        if b.map==m and b.pos==(x,y):
            for k in('DOWN','LEFT','RIGHT','UP'):
                b.step(24,(k,));b.step(150);clear()
                if b.map!=m or b.pos!=(x,y):break
        if b.map!=m or (want==m and b.pos not in(p,(x,y))):
            o=(d,b.map,b.pos);break
    if not o:bad.append(f'{m} {label} ({x},{y}): could not get through');print('FAIL',bad[-1]);return
    free=[k for k,(dx,dy) in DV.items() if (b.pos[0]+dx,b.pos[1]+dy) in b.open_()]
    ok=(want is None or b.map==want) and free
    print('ok  ' if ok else 'BAD ',m,label,(x,y),'->',o[1],o[2],'free',len(free));S.append(b.img())
    if not ok:bad.append(f'{m} {label} ({x},{y}) -> {o[1]} {o[2]} want {want} free {free}')
sel=sys.argv[1:] or ML
for m in sel:
    j=JS[m]
    for i,w in enumerate(j['warp_events']):
        if m=='LittlerootTown' and i==3:continue
        enter(m,w['x'],w['y'],f'warp{i}',IDN.get(w['dest_map']))
    seen=set()
    for c in j['coord_events']:
        s=c.get('script','')
        if s in seen or not any(k in s for k in('_To','Portal','Gate','NorthClosed')):continue
        n0=len(bad);enter(m,c['x'],c['y'],s)
        if len(bad)==n0:seen.add(s)
        elif len(bad)>n0 and 'could not' in bad[-1] and any(q.get('script')==s and (q['x'],q['y'])>(c['x'],c['y']) for q in j['coord_events']):bad.pop()
print('\nPROBLEMS',len(bad));print('\n'.join(bad))
W=Image.new('RGB',(8*240,(len(S)+7)//8*160))
for i,q in enumerate(S):W.paste(q,(i%8*240,i//8*160))
W.save('w.png')
