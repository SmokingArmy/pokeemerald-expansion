# Evermere polish (test copy)
import re
src=open('/home/claude/w/lake.py').read()
lib=src[:src.index('# ---- cliffs (raised')].replace("W,H=42,38","W,H=24,21")
exec(lib)
mid=src[src.index('# ---- sprites: composed'):src.index('# details before trees')]
tail=src[src.index('out=base.copy();bake()'):]
keep=set()
g=Map('LAYOUT_EVERMERE_STARTER_GROVE');G0=np.fromfile(R+'data/layouts/EvermereStarterGrove/map.bin','<u2').reshape(21,24).copy()
import subprocess
G0=np.frombuffer(subprocess.run(['git','-C',R,'show','HEAD:data/layouts/EvermereStarterGrove/map.bin'],capture_output=True).stdout,'<u2').reshape(21,24)
# keep original road + portal
for y in range(H):
    for x in range(W):
        i=int(G0[y,x])&1023
        if i in range(8,27) or i in(360,361,363,704,705,712,713):base[y,x]=i;keep.add((x,y))
exec(mid)
CX,CY=11.5,9.6
dist=lambda x,y:math.hypot((x-CX)/1.08,(y-CY)/.88)
# flower ring round the portal, inside the tree circle
for k in range(16):
    a=k/16*2*math.pi+.2;x=int(round(CX+5.2*math.cos(a)));y=int(round(8.6+3.6*math.sin(a)))
    if 0<=x<W and (x,y) not in keep and base[y,x]==0 and not 9<=x<=14:base[y,x]=3+(k%4);keep.add((x,y))
for y in range(-2,H+1,2):
    for x in range(-1-((y//2)%2),W+1,2):
        c=dist(x+.5,y+1)
        if c>6.7 and not(8<=x<=14 and y>8):tryput(x,y,TREE,True)
for y in range(0,H-1):
    for x in range(W):
        if dist(x,y+.5)>6.0 and not(8<=x<=15 and y>8) and free(x,y) and random.random()<.55:tryput(x,y,PINE)
exec(tail)
core={(sx+a,sy+b) for sx,sy,S in sprites for a,b,i in S if i not in(40,43)}
b2=np.zeros((H,W),np.uint16)
for y in range(H):
    for x in range(W):
        i=int(out[y,x]);o=int(G0[y,x])
        b2[y,x]=i|(((1<<10)|(3<<12)) if (x,y) in core else (o&0xFC00) if (x,y) in keep and i==(o&1023) else (3<<12))
        if (y==20 and not 10<=x<=13):b2[y,x]|=1<<10
seen={(11,18)};q=[(11,18)]
while q:
    x,y=q.pop()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        p=(x+a,y+b)
        if 0<=p[0]<W and 0<=p[1]<H and p not in seen and not(int(b2[p[1],p[0]])>>10)&3:seen.add(p);q.append(p)
print('row13 open',[x for x in range(W) if (x,13) in seen],'touch edge',[p for p in seen if p[0] in(0,W-1) or p[1]==0])
b2.astype('<u2').tofile(R+'data/layouts/EvermereStarterGrove/map.bin');g.render(b2&1023).save('p_grove2.png')
# ---- town: path seams + stray tile
t=Map('LAYOUT_LITTLEROOT_TOWN');d=np.fromfile(R+'data/layouts/LittlerootTown/map.bin','<u2').reshape(t.h,t.w).copy()
inv={v:k for k,v in PT.items()};print('PT',PT)
f=lambda x,y:inv.get(int(d[y,x])&1023)
d[7,7]=d[7,6]&0xFC00
d[21,30]=(int(d[20,30])&0xFC00)|18
V={}
for y in range(t.h):
    for x in range(t.w):
        k=f(x,y)
        if k:
            for c,(a,b) in zip(k,((0,0),(1,0),(0,1),(1,1))):
                if c=='P':V[(x+a,y+b)]=1
n=0
for y in range(12,38):
    for x in range(t.w):
        o=int(d[y,x])&1023
        if o in inv:
            k=''.join('P' if (x+a,y+b) in V else 'g' for a,b in((0,0),(1,0),(0,1),(1,1)))
            if k in PT and PT[k]!=o:d[y,x]=(int(d[y,x])&0xFC00)|PT[k];n+=1
            elif k not in PT:print('no tile',x,y,k)
print('path cells fixed',n)
# portal hidden by default (two shrubs over open grass); script draws it when the errand is done
for x in(8,9):d[4,x]=(int(d[4,x])&0xFC00)|2|(1<<10);d[5,x]=0|(3<<12)
d.astype('<u2').tofile(R+'data/layouts/LittlerootTown/map.bin')
p=R+'data/maps/LittlerootTown/scripts.inc';u=open(p).read()
a='EvermereTown_BlockHomeBridge:\n'
if '8, 4, 704' not in u:
    assert u.count(a)==1
    u=u.replace(a,a+'    @ The grove portal is only visible once the errand is done and before a starter is chosen.\n    setmetatile 8, 4, 704, TRUE\n    setmetatile 9, 4, 705, TRUE\n    setmetatile 8, 5, 712, FALSE\n    setmetatile 9, 5, 713, FALSE\n');open(p,'w').write(u)
p=R+'data/maps/EvermereStarterGrove/scripts.inc';u=open(p).read()
u=u.replace('Then head to the store in OLDALE.\\n','Then the store in BELLIN TOWN.\\n')
if 'MomErrandDone' not in u:
    a='EvermereChapter1_MomAfter:\n';assert u.count(a)==1
    u=u.replace(a,a+'    goto_if_eq VAR_EVERMERE_CHAPTER1, 4, EvermereChapter1_MomErrandDone\n')
    u=u.replace('EvermereChapter1_NeighborMom::\n','''EvermereChapter1_MomErrandDone:
    msgbox EvermereChapter1_TextMomErrandDone, MSGBOX_DEFAULT
    setvar VAR_EVERMERE_CHAPTER1, 5
    release
    end
EvermereChapter1_NeighborMom::
''',1)
    u=u.replace('EvermereChapter1_TextMomAfter:\n','''EvermereChapter1_TextMomErrandDone:
    .string "MOM: There you are, sweetie!\\p"
    .string "You got everything from the store?\\n"
    .string "Thank you so much!\\p"
    .string "Wait… Who's this with you?\\p"
    .string "You found a POKéMON partner!\\n"
    .string "Take good care of it, honey.$"
EvermereChapter1_TextMomAfter:
''',1)
open(p,'w').write(u)
