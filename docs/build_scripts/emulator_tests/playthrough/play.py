"""Plays the story in order. usage: play.py <load.st> <save prefix> [seconds]"""
import json as J_,sys,pickle,re,time
exec(open('fplib.py').read())
import world,faulthandler,signal
faulthandler.register(signal.SIGUSR1)
order,V,CAND=pickle.load(open('plan.pkl','rb'))
import plan
B_=plan.B;clos=plan.clos
LIM=int(sys.argv[3]) if len(sys.argv)>3 else 500
load(sys.argv[1]);PRE=sys.argv[2]
cmd=lambda c,*a:(b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4])),b.step(20))
FL=pickle.load(open('flags.pkl','rb'))
# scripted doors: people, signs, tiles whose script warps
SW=[]
for m in plan.maps:
    try:j=J_.load(open(R+f'data/maps/{m}/map.json'))
    except OSError:continue
    for t,k in(('obj','object_events'),('step','coord_events'),('bg','bg_events')):
        for o in j.get(k,[]):
            for c in clos(o.get('script','0')):
                for l in B_[c][1]:
                    q=re.match(r'\s*warp\w* (MAP_\w+), (\d+), (\d+)',l)
                    if q and q[1] in world.ID:SW.append((m,t,o['x'],o['y'],world.ID[q[1]],int(q[2]),int(q[3]),o.get('script')))
print('scripted doors',len(SW))
bad=set();CNT={}
for (m,t,x,y,dm,a,c,_) in SW:
    (world.SWS if t=='step' else world.SWA).setdefault((m,x,y),[]).append((dm,a,c))

def P(*a):print('%4d'%(time.time()-T0),*a,flush=True)
def mv(k):
    a,m=b.pos,b.map
    for _ in range(40):
        b.step(1,(k,))
        if b.pos!=a or b.map!=m:break
    b.step(16);return b.pos!=a or b.map!=m
b.move=mv
def elev():
    M=world.load(b.map);x,y=b.pos;return M['d'][y*M['w']+x]>>12 if 0<=x<M['w'] and 0<=y<M['h'] else 0
MEM={}
def live():
    m=b.map;c={(m,x-7,y-7) for l,(x,y),p,g in b.objs() if not p and l!=254};px,py=b.pos
    old={t for t in MEM.get(m,()) if abs(t[1]-px)>6 or abs(t[2]-py)>4};MEM[m]=c|old
    return set().union(*MEM.values()) if len(MEM)<40 else c
ROT=[0]
def weak():
    m=SYM['gBattleMons']
    if 1<b.u16(m+182)<900 and 1<=b.rd(m+184,1)[0]<=100:b.wr(m+182,b'\1\0')
    if 0<b.u16(m+42)<=b.u16(m+46):b.wr(m+42,b.rd(m+46,2));b.wr(m+37,b'\x14\x14\x14\x14');b.wr(m+80,b'\0\0\0\0');b.wr(m+12,struct.pack('<4H',*[(53,57,129,85)[(z+ROT[0])%4] for z in range(4)]))
def battle():
    P('  battle in',b.map)
    f=0
    for i in range(700):
        if b.ow:break
        weak();cb=b.u32(SYM['gMain']+4)&~1
        if cb!=SYM['BattleMainCB2']:b.tap('B',3,20);continue
        b.tap('A',3,10)
        if i%12==11:b.tap('B',3,10)
        if i==200:b.img().save('/tmp/fr/longbattle.png')
        if i%40==39:ROT[0]+=1
        if i%100==99:b.tap('UP',3,6);b.tap('LEFT',3,6)
    if not b.ow:b.img().save('/tmp/fr/stuck_battle.png');P('  !! battle does not end');return False
    return True
def scene(n=260):
    q=0
    for i in range(n):
        if not b.ow and b.map:
            b.step(30)
            if not b.ow and (b.u32(SYM['gMain']+4)&~1)==SYM.get('BattleMainCB2',-1):battle();continue
        if b.settle(50):return True
        b.tap('B' if i%11==10 else 'A',3,16)
    b.img().save('/tmp/fr/stuck_scene.png');P('  !! scene does not end',b.map,b.pos);return False
PADS_=[('NebulaneBase_LaunchPad',12,11),('VerdantExpanse',20,14),('NeonCity_Port',15,14),('DrescoCity_Hangar',12,11),('ThalassaDeck',16,12)]
def sky():
    if not b.flag(FL['FLAG_JET_PACK']) or ('SkybreakEdge',5,29) in world.SWS:return
    for x in range(world.load('SkybreakEdge')['w']):world.SWS[('SkybreakEdge',x,29)]=[('SkybreakIsles',32,3)]
    for x in range(world.load('SkybreakIsles')['w']):world.SWS[('SkybreakIsles',x,1)]=[('SkybreakEdge',28,27)]
    for m,x,y,p,q in(('MountainRoad',34,7,34,2),('MountainRoad',34,2,34,7),('MountainRoad',60,2,67,2),('MountainRoad',67,2,60,2),('Emberline',41,15,41,6),('Emberline',41,6,41,15)):world.SWS[(m,x,y)]=[(m,p,q)]
import re as re_
T=open('/home/claude/repo/data/maps/CorruptedWorld/scripts.inc').read()
MS=dict(re_.findall(r'#define (METATILE_\w+)\s+(0x\w+)',open('/home/claude/repo/include/constants/metatile_labels.h').read()))
def part(n):
    s=T[T.index('CorruptedWorld_'+n+':'):];s=s[:s.index('return')]
    return [(int(x),int(y),bool(int(c,0)) if c.strip().isdigit() else c.strip()=='TRUE' or 'IMPASS' in c or c.strip()=='MAP_COLLISION_IMPASSABLE') for x,y,m,c in re_.findall(r'setmetatile (\d+), (\d+), (\w+), ([^\n]+)',s)]
ON={1:part('BlueOn'),0:part('PinkOn')}
base=None
def sync():
    global base
    M=world.load('CorruptedWorld');base=base or M['d'];d=list(base)
    if b.flag(FL['FLAG_CORRUPTED_BLUE_BRIDGES']):
        for x,y,c in ON[1]:d[y*M['w']+x]=0x3401 if c else 0x3001
    M['d']=tuple(d)
def livegrid():
    m=b.map
    if not b.ow or not m:return
    a=SYM['gBackupMapLayout'];w,h=b.u32(a),b.u32(a+4);p=b.u32(a+8);M=world.load(m)
    if w!=M['w']+15 or h!=M['h']+14 or not p:return
    g=struct.unpack('<%dH'%(w*h),b.rd(p,w*h*2))
    M['d']=tuple(g[(y+7)*w+x+7] for y in range(M['h']) for x in range(M['w']))
def ships():
    sync();sky()
    if b.var(V['VAR_SKY_STATE'])<3:
        for x in range(64):
            for y in range(64):
                dx,dy=2*x-65,2*y-66
                if dx*dx*625+dy*dy*784<625*784:STORM.add(('SkybreakIsles',x,y))
    else:STORM.clear()
    if b.var(FLV)>=1:
        M=world.load('DrescoCity_RedDoor_2F');d=list(M['d'])
        for x,y in((5,2),(6,2)):d[y*M['w']+x]=0x3001
        M['d']=tuple(d);world.SWA.pop(('DrescoCity_RedDoor_2F',5,1),0)
    M=world.load('FrostlinePass');d=list(M['d']);v_=b.var(V['VAR_FROST_CRACKS'])
    for i,y in enumerate((57,43,25)):
        if b.flag(FL['FLAG_FROST_CRACK_%d'%(i+1)]):d[y*M['w']+10+(v_>>i*5&31)]=0x3001
    M['d']=tuple(d)
    livegrid()
    for i,p in enumerate(PADS_):world.SHIP[p]=[(q[0],q[1],q[2]+2) for j,q in enumerate(PADS_) if j!=i and (j!=4 or b.var(V['VAR_THALASSA_STATE'])>0)]
def fresh():
    m=b.map;M=world.load(m)
    try:gw,gh,g=b.grid()
    except Exception:return
    if gw!=M['w']+15 or gh!=M['h']+14:return
    l=world.LAY[M['j']['layout']]
    d=tuple(g[(y+7)*gw+x+7] for y in range(M['h']) for x in range(M['w']))
    if d==M['d']:return
    M['d']=d;M['b']=world.behav(l,d)
STORM=set()
def gate():
    return STORM
def walk(goal,n=400,label=''):
    """goal(map,x,y); real steps only"""
    for t in range(n):
        if time.time()-T0>LIM:return False
        scene(60) if b.lock or not b.ow else None
        if t>20 and t%3==0:MEM.clear();b.step(110);scene(40)
        fresh();ships();s=(b.map,*b.pos,elev())
        if goal(*s[:3]):return True
        if t%25==24:P('   ..walking',s,'step',t)
        r=world.search(s,goal,blocked=live()|gate(),bad=bad,surf=bool(b.flag(FL['FLAG_HOVERBOARD'])))
        if r is None:return None
        for m,x,y,k,dm in r:
            if (b.map,*b.pos)!=(m,x,y):break
            if k[0]=='F':
                i=[p[0] for p in PADS_].index(dm);b.var(0x40FD,i);b.warp(dm,PADS_[i][1],PADS_[i][2]+2);b.step(60);scene();P('   ship',m,'->',b.map,b.pos);break
            b.step(1);kk=k[1:].split('>')[0] if k[0] in 'AWS' else k
            if k[0]=='A':
                b.tap(kk,3,10);b.tap('A',3,30);scene()
                if b.map!=dm or (dm==m and b.pos==(x,y)):bad.add((m,x,y,k))
                if b.map==m:pass
                else:P('   door by script',m,(x,y),'->',b.map)
                break
            if k[0]=='S':
                b.tap(kk,3,12);b.tap('A',3,30);scene();b.step(30)
                if b.pos==(x,y):
                    if b.move(kk):pass
                    else:bad.add((m,x,y,k));P('   cannot board',m,(x,y),k)
                break
            ok=b.move(kk)
            if dm!=m and b.map==m and k[0]!='W':
                for _ in range(40):
                    b.step(12)
                    if b.map!=m or(not b.lock and _>4):break
                if b.map!=m:b.step(60);scene(60);break
                if b.map==m:
                    CNT[m,x,y,k]=CNT.get((m,x,y,k),0)+1
                    if CNT[m,x,y,k]>1:bad.add((m,x,y,k));P('   door does not open',m,(x,y),k,'->',dm)
                    break
            if k[0]=='W':
                b.step(20);scene();b.step(60);scene(60)
                if b.map!=dm:bad.add((m,x,y,k))
                else:P('   way by script',m,(x,y),'->',b.map)
                break
            if b.map!=m:b.step(60);scene(60);break
            q_=world.load(m)['b'][b.pos[1]*world.load(m)['w']+b.pos[0]]
            if world.FD.get(q_) or q_==world.MB['MB_ICE'] or world.load(m)['b'][y*world.load(m)['w']+x]==world.MB['MB_ICE']:
                for _ in range(40):
                    p_=b.pos;b.step(12)
                    if p_==b.pos:break
                break
            if b.lock or not b.ow:
                fightq=not b.ow;scene()
                CNT[m,x,y,k,0]=CNT.get((m,x,y,k,0),0)+1
                if CNT[m,x,y,k,0]>2 and not fightq:bad.add((m,x,y,k));P('   turned back at',m,(x,y),k)
                break
            if not ok:
                ok=b.move(kk)
                if not ok and (b.map,*b.pos)==(m,x,y):bad.add((m,x,y,k));break
    return False
def beside(m,x,y,far=True):
    return lambda a,c,d:a==m and (abs(c-x)+abs(d-y)==1)
def front(x,y):
    c,d=b.pos;return 'RIGHT' if x>c else 'LEFT' if x<c else 'DOWN' if y>d else 'UP'
def obj_pos(m,x,y,s):
    j=world.load(m)['j'];lid=[i for i,o in enumerate(j['object_events'],1) if o.get('script')==s and (o['x'],o['y'])==(x,y)]
    if b.map==m and lid:
        for l,(a,c),p,g in b.objs():
            if l==lid[0]:return a-7,c-7,True
        return x,y,False
    return x,y,None
def use(m,t,x,y,s):
    """go there on foot and do it"""
    if t=='step':
        r=walk(lambda a,c,d:(a,c,d)==(m,x,y));scene();return r
    if t=='enter':
        if b.map==m:return False
        r=walk(lambda a,c,d:a==m);scene();return r
    for _ in range(4):
        r=walk(lambda a,c,d:a==m) if b.map!=m else True
        if not r:return r
        X,Y,seen=obj_pos(m,x,y,s) if t=='obj' else (x,y,True)
        near=lambda:b.map==m and abs(b.pos[0]-x)<=6 and abs(b.pos[1]-y)<=4
        if seen is False and near():return 'hidden'
        if seen is False:
            r=walk(lambda a,c,d:a==m and abs(c-x)<=5 and abs(d-y)<=4)
            if not r:return r
            b.step(5);X,Y,seen=obj_pos(m,x,y,s)
            if seen is False:return 'hidden'
        r=walk(beside(m,X,Y))
        if r is None:# over a counter
            r=walk(lambda a,c,d:a==m and ((c==X and abs(d-Y)==2) or (d==Y and abs(c-X)==2)))
        if not r:return r
        X2,Y2,seen=obj_pos(m,x,y,s) if t=='obj' else (x,y,True)
        if (X2,Y2)!=(X,Y):continue
        b.tap(front(X,Y),3,10);b.tap('A',3,30);scene();return True
    return False
def key():return tuple(b.var(V[v]) for v in order)

def jump(m):
    j=world.load(m)['j'];w=j['warp_events'];x,y=(w[0]['x'],w[0]['y']) if w else (world.MP[m]['w']//2,world.MP[m]['h']//2)
    b.warp(m,x,y);b.step(100);scene()
POOL={}
for m in plan.maps:
    try:j=J_.load(open(R+f'data/maps/{m}/map.json'))
    except OSError:continue
    for t,k in(('obj','object_events'),('step','coord_events'),('bg','bg_events')):
        for o in j.get(k,[]):
            z=o.get('script','0')
            if z not in B_:continue
            fs={q for c in clos(z) for l in B_[c][1] for q in re.findall(r'^\s*setflag (FLAG_\w+)',l) if 'TEMP' not in q}
            vs={(q[0],q[1]) for c in clos(z) for l in B_[c][1] for q in re.findall(r'^\s*(?:setvar|addvar) (VAR_\w+), (\w+)',l) if not re.search('TEMP|RESULT|0x800|OBJ_GFX|TRACKED',q[0])}
            if fs or vs or 'setmetatile' in str([B_[c][1] for c in clos(z)]) or 'trainerbattle' in str([B_[c][1] for c in clos(z)]):POOL.setdefault(m,[]).append((m,t,o['x'],o['y'],z,fs,vs))
FLV=V['VAR_DRESCO_LAB_STATE'] if 'VAR_DRESCO_LAB_STATE' in V else plan.V['VAR_DRESCO_LAB_STATE']
DONE=set();NAMES_TRIED={}
LAST=[None,None]
for i_,(x_,y_) in enumerate(((4,12),(22,1),(36,14)),1):POOL.setdefault('SilverLake',[]).append(('SilverLake','step',x_,y_,'SLake_Mast%d'%i_,{'FLAG_SILVER_MAST_%d'%i_},set()))
def explore(maxmaps=14,only=None,exact=False):
    fresh()
    near=[]
    def g(m,x,y):
        if m not in near:near.append(m)
        return len(near)>=maxmaps
    world.search((b.map,*b.pos,elev()),g,blocked=live()|gate(),bad=bad,surf=bool(b.flag(FL['FLAG_HOVERBOARD'])),maxn=60000)
    if only:
        exact=exact or '_' in only
        o=only.split('_')[0];near=[only]+[m for m in POOL if m.split('_')[0]==o and m!=only and not exact]
    for m in near:
        for q in POOL.get(m,[]):
            if q[1]=='step' and 'Mast' not in q[4]:continue
            if q[:5] in DONE or re.search('Race|Arena|Arcade|Courier|Attendant|Nurse|Colos|Drone',q[4]):continue
            if q[5] and all(b.flag(FL.get(f,0)) if f in FL else True for f in q[5]) and not q[6]:continue
            if time.time()-T0>LIM:return False
            DONE.add(q[:5]);k0=key();a=[b.flag(FL[f]) for f in q[5] if f in FL]
            bad.clear();CNT.clear();r=use(*q[:5])
            n=[f for f in q[5] if f in FL and b.flag(FL[f])]
            if r is not True and 'Gym' in m and 'eader' in q[4]:
                P('   puzzle in',m,'skipped (tested on its own)');b.warp(m,q[2],q[3]+1,120);b.step(20);b.move('UP');r=use(*q[:5])
            if r in(None,False) and b.map not in NAMES_TRIED.setdefault(q[:5],[]) and len(NAMES_TRIED[q[:5]])<3:DONE.discard(q[:5]);NAMES_TRIED[q[:5]].append(b.map)
            for _ in range(9): # clams, wind and lights have their own time
                if r is not True or q[1]!='bg' or not q[5] or any(b.flag(FL[f]) for f in q[5] if f in FL):break
                b.step((37+_*23)*(3 if 'Turbine' in q[4] else 1));b.tap('A',3,30);scene()
            save(PRE+'.st') if r is True else 0
            if r not in(None,'hidden',False):P('  tried',q[1],m,q[2:4],q[4],n[:4])
            if key()!=k0 or a!=[b.flag(FL[f]) for f in q[5] if f in FL]:DONE.clear() if key()!=k0 else 0;return True
    return False
def stroll(n=70):
    import random
    for i in range(n):
        if b.lock or not b.ow:scene()
        b.move(random.choice(['UP','DOWN','LEFT','RIGHT']))
def frontier():
    o=[]
    for v in order:
        c=b.var(V[v]);vals=sorted({int(n) for q in CAND for a,n in q[5] if a==v and n.isdigit()})
        n=[n for n in vals if n>c]
        if n:o.append((v,n[0],c))
        if len(n)>1 and n[1]==n[0]+1 and v not in('X',):o.append((v,n[1],c))
    return o
NAMES=set(world.ID.values())
ROUND={'VAR_EVERMERE_RIFT_STATE':['DrescoCity_Gym','NebulaneBase_HQ','DrescoCity_Gym','NebulaneBase_HQ','EvermereLakeside','EvermereRiftPocket']}
CHAIN=[('FRIEND',5),('SIGNAL',6),('RIVER',5),('MOUNTAIN',6),('MERIDIAN',6),('THALASSA',4),('KANTO',6),('SKY',4),('BLUE',8),('SILVER',8),('RING',12),('WIND',6),('FROST',7),('CROWN',18),('LEAGUE',12)]
def ordered():
    g=lambda n:b.var(V['VAR_%s_STATE'%n]);last=[i for i,(n,_) in enumerate(CHAIN) if g(n)>0]
    for i in range(max(last,default=0)):
        if g(CHAIN[i][0])<CHAIN[i][1]:P('   !! ORDER:',CHAIN[max(last)][0],'begun while',CHAIN[i][0],'is only',g(CHAIN[i][0]))
REG=dict(FRIEND='Tidehaven_Gym Route103Coast',SIGNAL='SignalPlatform Tidehaven_HarborOffice',RIVER='Willowmere RiverRoad',MOUNTAIN='Emberline EmberlineTunnel MountainRoad CrystalCavern',MERIDIAN='Meridian Emberline_Station',THALASSA='Meridian_Museum Thalassa',KANTO='NebulaneBase_HQ KantoSaffron KantoSilph_1F',SKY='VerdantExpanse SkybreakEdge SkybreakIsles',BLUE='NebulaneBase_HQ BlueTown BlueTower1F',SILVER='NebulaneBase_HQ SilverLake',RING='SignalPlatform MountainRoad Emberline NebulaneBase_HQ MirrorPlain MirrorStation',WIND='Windward Aerie AeriePeak',FROST='FrostlinePass Northveil',CROWN='SummitRoad Crownreach CrownGym NebulaneBase_HQ CorruptedWorld Stillworld StillHouse StillControl',LEAGUE='ChampionHalls LeagueSquare PalaceLobby')
def regions():
    for n,z in CHAIN:
        if b.var(V['VAR_%s_STATE'%n])<z:return REG[n].split()
    return [b.map]
def main():
    if b.var(FLV)>=1:world.SWA[('DrescoCity_RedDoor_2F',5,1)]=[('DrescoCity_RedDoor_Lab',7,11)]
    rnd=0;J=set();LAST[:]=["-",b.map]
    while time.time()-T0<LIM:
        F=frontier()
        if not F:P('ALL DONE');return
        prog=False;away=[]
        RG=regions();reg=[q.split('_')[0] for q in RG];LAST[1]=RG[0]
        F.sort(key=lambda q:(not any((q[0],str(q[1])) in c_[5] and c_[0].split('_')[0] in reg for c_ in CAND),q[0]!=LAST[0],q[0] in('VAR_NEBULANE_HQ_STATE',)))
        for v,n,c in F:
            L=[q for q in CAND if (v,str(n)) in q[5]]
            L.sort(key=lambda q:({'step':0,'obj':1,'bg':2,'enter':3}[q[1]]))
            seen=set()
            for q in L[:6]:
                m,t,x,y,s=q[:5]
                if q[1] in('step','enter') and isinstance(q[6],tuple) and q[6][0] in V and q[6][0] in order and str(q[6][1]).isdigit() and b.var(V[q[6][0]])!=int(q[6][1]):continue
                k0=key();r=use(m,t,x,y,s)
                if key()==k0 and b.map==m and ('Gym' in m or 'Tunnel' in m) and r is not True:
                    P('   puzzle in',m,'skipped (tested on its own)');b.warp(m,x,y+1,120);b.step(20);b.move('UP');r=use(m,t,x,y,s)
                if key()!=k0:prog=True;MEM.clear();ordered();[P('   !! STEP BACK',o,p,'->',q_) for o,p,q_ in zip(order,k0,key()) if q_<p];LAST[:]=[v,b.map];bad.clear();CNT.clear();P('OK  ',v[4:],c,'->',b.var(V[v]),'by',t,m,(x,y),s,'| now',b.map,b.pos);save(PRE+'.st');break
                if r is None:away.append((v,n,m))
                if time.time()-T0>LIM:return
            if not prog and v in ROUND:
                for m_ in ROUND[v]:
                    if explore(only=m_,exact=True):prog=True;break
            if prog:break
            if v!=LAST[0] and len(LAST)>1 and LAST[1]:
                m_=LAST[1];LAST[1]=None
                for _ in range(40):
                    k9=key()
                    if not any(explore(only=z_) for z_ in RG):break
                    prog=True
                    if key()!=k9:break
                if prog:LAST[1]=m_;break
        if prog:rnd=0;continue
        if explore():
            save(PRE+'.st');bad.clear();CNT.clear();continue
        if 'Gym' in b.map or 'Tunnel' in b.map:
            g=b.map;o=[(m,w['x'],w['y']) for m in plan.maps if m!=g and m in NAMES for w in world.load(m)['j']['warp_events'] if world.ID.get(w['dest_map'])==g] or [(q[4],q[5],q[6]) for q in SW if q[0]==g]
            if o:P('   out of',g,'->',o[0]);b.warp(o[0][0],o[0][1],o[0][2]+1,120);b.step(60);scene();continue
        rnd+=1
        if 'jump' not in sys.argv:P('STUCK',away[:5]);b.img().save('/tmp/fr/noprog.png');return
        P('no progress on foot from',b.map,b.pos,'unreachable:',away[:6]);b.img().save('/tmp/fr/noprog.png')
        for v,n,m in away:
            if (v,n,m) not in J:J.add((v,n,m));P('  JUMP to',m,'for',v[4:],n);jump(m);break
        else:
            P('STUCK');return
if __name__=='__main__':
    if 'fresh' in sys.argv:cmd(0xBEE3);cmd(0xBEE1,448,100);b.step(30)
    main();P('stop at',b.map,b.pos,dict(zip([o[4:] for o in order],key())))
