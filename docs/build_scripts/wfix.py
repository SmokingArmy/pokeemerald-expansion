# repairs: rails you can cross, open ground that blocks, lamps you can't walk behind, street ends without a barrier
import sys;sys.argv=['x']
exec(open('/home/claude/w/rails.py').read().split("if __name__=='__main__'")[0])
MB={k:i for i,k in enumerate(en)}
MAPS=['NebulaneBase','GalaxyRoute','CorruptedWorld','LittlerootTown','Route101','Route102','EvermereStarterGrove','EvermereLakeside','OldaleTown','DrescoCity']
NAME={'W':'MB_IMPASSABLE_WEST','E':'MB_IMPASSABLE_EAST','S':'MB_IMPASSABLE_SOUTH','N':'MB_IMPASSABLE_NORTH','ES':'MB_IMPASSABLE_SOUTHEAST','SW':'MB_IMPASSABLE_SOUTHWEST'}
MAN={'NebulaneBase':{469:'S',491:'S',748:'S'}}
KEEP={('LittlerootTown',x,40) for x in(28,29,30)}     # story: the south bridge is closed with a message
BASE={'EvermereOutdoors','BellinOutdoors'}
def save(m):
    for t in(m.P,m.S):t.meta.astype('<u2').tofile(R+t.paths[0]);t.attr.astype('<u2').tofile(R+t.paths[1])
def pixels(m,ents):            # composite of 4 entries -> (rgb,mask)
    o=np.zeros((16,16,3),int);k=np.zeros((16,16),bool)
    for q,v in enumerate(ents):
        v=int(v);ti=v&1023;T=(m.P if ti<512 else m.S).tiles;c=T[ti%512];c=c[:,::-1] if v&1024 else c;c=c[::-1] if v&2048 else c
        pl=np.array((m.P if (v>>12)<6 else m.S).pals[v>>12]);y,x=q//2*8,q%2*8;o[y:y+8,x:x+8][c>0]=pl[c[c>0]];k[y:y+8,x:x+8]|=c>0
    return o,k
# --- Nebulane lamps: head and post go in front of whoever stands behind them
m=Map(J['NebulaneBase']['layout']);E=m.P.meta
if E[179*12+8]==0:
    E[179*12+8:179*12+12]=E[179*12+4:179*12+8];E[179*12+4:179*12+8]=0
    used={int(v)&1023 for t in(m.P,m.S) for v in t.meta};free=[i for i in range(1,1000) if i not in used and (i<512 or i-512<len(m.S.tiles))][:4]
    assert len(free)==4,free
    a,_=pixels(m,E[156*12+4:156*12+8]);g,_=pixels(m,E[262*12+4:262*12+8]);b=m.metat(23).astype(int);s=m.metat(194).astype(int)
    same=(np.abs(a-g).sum(2)<40);lamp=np.zeros((16,16),bool);lamp[:]=same                 # the lamp is what both pictures share
    lamp[:, :2]=lamp[:,14:]=False
    pal=None
    for p in range(1,13):
        pl=np.array((m.P if p<6 else m.S).pals[p][1:]);er=np.abs(a[lamp][:,None]-pl[None]).sum(2).min(1).max()
        if pal is None or er<pal[0]:pal=(er,p)
    p=pal[1];pl=np.array((m.P if p<6 else m.S).pals[p][1:]);idx=np.zeros((16,16),np.uint8);idx[lamp]=np.abs(a[lamp][:,None]-pl[None]).sum(2).argmin(1)+1
    print('lamp head tiles',free,'palette',pal)
    for q,f in enumerate(free):
        t=m.P if f<512 else m.S;fn=R+t.dir+'tiles.png';im=Image.open(fn);A_=np.array(im);y,x=q//2*8,q%2*8;f0=f%512;A_[f0//16*8:f0//16*8+8,f0%16*8:f0%16*8+8]=idx[y:y+8,x:x+8]
        n=Image.fromarray(A_);n.putpalette(im.getpalette());n.save(fn,bits=4)
    def ground(i):t=m.P if i<512 else m.S;return t.meta[i%512*12:i%512*12+12].copy()
    for i,gr in((156,23),(262,194),(522,463)):
        t=m.P if i<512 else m.S;e=ground(gr);e[8:12]=[f|p<<12 for f in free];t.meta[i%512*12:i%512*12+12]=e
    save(m)
LAMP={'NebulaneBase':{156,262,522}}
for n in MAPS:
    m=Map(J[n]['layout']);name=m.P.name[9:]
    ids={int(v)&1023 for v in m.d.ravel()};cnt=0
    for i in ids:
        r=''.join(sorted(rail(m,i).replace('S?','')+MAN.get(n,{}).get(i,'')));r=''.join(sorted(set(r)))
        if not r:continue
        t=m.P if i<512 else m.S;b=int(t.attr[i%512]);w=MB[NAME[r]]
        if b&255==0:t.attr[i%512]=(b&0xff00)|w;cnt+=1
        elif b&255!=w:print('  keep behaviour',n,i,en[b&255],r)
    save(m)
    bin_=R+m.l['blockdata_filepath'];d=m.d.copy();h,w=d.shape;tot=0
    if name in BASE:           # lamps: open head and post when they are drawn over the player
        for y in range(h-2):
            for x in range(w):
                i,j,k=[int(d[y+q,x])&1023 for q in range(3)]
                if (i,j,k) in((264,272,280),(266,274,282),(607,615,623),(716,724,732)):
                    for q in(0,1):d[y+q,x]=(int(d[y+q,x])&0x3ff)|0x3000
                    tot+=2
    for y in range(h):
        for x in range(w):
            if int(d[y,x])&1023 in LAMP.get(n,()):d[y,x]=(int(d[y,x])&0x3ff)|0x3000
    if n=='NebulaneBase':d[28,62]=(int(d[28,62])&0x3ff)|0x3000
    d.astype('<u2').tofile(bin_)
    for rnd in range(6):
        dd,b,el,seen,bl=solve(n);col=(dd>>10)&3;m=Map(J[n]['layout']);d=m.d.copy()
        ids={}
        for x,y in seen:i=int(dd[y,x])&1023;ids[i]=ids.get(i,0)+1
        crown={i for i in ids if over(m,i).sum()>50};okid={i for i in ids if i not in crown and not rail(m,i).replace('S?','') and i not in(343,821)}
        doors={(q['x'],q['y']) for q in J[n]['warp_events']}|{(q['x'],q['y']) for q in J[n]['bg_events']}
        good=lambda x,y:0<=x<w and 0<=y<h and col[y,x] and (x,y) not in seen and (x,y) not in doors and (n,x,y) not in KEEP
        done=set();op=set();bar=set()
        for x0,y0 in seen:
            for a,c in D.values():
                p=(x0+a,y0+c)
                if p in done or not good(*p) or int(dd[p[1],p[0]])&1023 not in okid:continue
                comp={p};q=[p]
                while q:
                    x,y=q.pop()
                    for e,f in D.values():
                        z=(x+e,y+f)
                        if z not in comp and good(*z) and int(dd[z[1],z[0]])&1023 in okid:comp.add(z);q.append(z)
                done|=comp
                if any(x in(0,w-1) or y in(0,h-1) for x,y in comp):bar|={(x,y) for x,y in comp if any((x+e,y+f) in seen for e,f in D.values())}
                else:op|=comp
        for y in range(h):
            for x in range(w):
                if not good(x,y) or int(dd[y,x])&1023 not in crown or x in(0,w-1) or y in(0,h-1):continue
                i=int(dd[y,x])&1023;ov=over(m,i);c0,c1=ov[:,0:2].any(),ov[:,14:].any()
                part=[(x+1,y)] if c1 and not ov[8:,0:1].any() else [(x-1,y)] if c0 and not ov[8:,15:].any() else []
                near=part or [(x-1,y),(x+1,y)]
                if any(z in seen or z in op for z in near+[(x,y-1)]):op.add((x,y))
        if not op:break
        tot+=len(op)
        for x,y in op:d[y,x]=(int(d[y,x])&0x3ff)|0x3000
        d.astype('<u2').tofile(bin_)
    print(n,'rail tiles',cnt,'opened',tot,'street/map ends',sorted(bar) if n!='DrescoCity' else len(bar))
    if n=='DrescoCity':json.dump(sorted(bar),open('/tmp/dresco_ends.json','w'))
