from layers import *
import layers
DOWN={'gTileset_EvermereOutdoors':[3,4,5,6,40,43,216,235,280,299,323,343,356,368,388,394,399],'gTileset_BellinOutdoors':[2,3,4,5,136,139],'gTileset_BellinTown':[548,549,550,551,732],'gTileset_EvermereTown':[555,634]}
PAIR={'gTileset_EvermereOutdoors':'gTileset_EvermereTown','gTileset_BellinOutdoors':'gTileset_BellinTown'};PAIR.update({v:k for k,v in list(PAIR.items())})
U=scan();left=[];made={}
for ts,ids in DOWN.items():
    prim='Outdoors' in ts;A,B=(TS(ts),TS(PAIR[ts])) if prim else (TS(PAIR[ts]),TS(ts));own=A if prim else B;lo_=0 if prim else 512
    pals=A['pal'][:6]+(B['pal'][6:13] if not prim else []);
    pl=[(i,p) for i,p in enumerate(A['pal'][:6]+B['pal'][6:13]) if not prim or i<6]
    PF=A['pal'][:6]+B['pal'][6:13]
    used={int(v)&1023 for z in(A['m'],B['m']) for v in z.ravel()}
    def til(v):
        i=v&1023;t=(A if i<512 else B)['t'][i&511]
        if v>>10&1:t=t[:,::-1]
        if v>>11&1:t=t[::-1]
        return t
    for i in ids:
        r=own['m'][i&511]
        for q in range(4):
            v=[int(r[k+q]) for k in(0,4,8)]
            if not v[2]:continue
            nz=[z for z in v if z and til(z).any()]
            if len(nz)==3:
                op=((til(nz[1])>0)|(til(nz[2])>0)).all()
                if op:nz=nz[1:]
                elif not (til(nz[0])>0).all():left.append((i,q));continue
                else:
                    key=(ts,nz[1],nz[2])
                    if key not in made:
                        rr=np.zeros((8,8,3),float);o=np.zeros((8,8),bool)
                        for z in nz[1:]:t=til(z);rr=np.where(t[...,None]>0,PF[z>>12][t],rr);o|=t>0
                        e,pi=min(((((rr[:,:,None]-P[None,None,1:])**2).sum(3).min(2)*o).sum(),pi) for pi,P in pl)
                        fr=next((f for f in range(1,len(own['t'])) if not own['t'][f].any() and lo_+f not in used and not(not prim and 745<=lo_+f<=760)),None)
                        if fr is None or e/64>500:left.append((i,q,round(e/64),fr));continue
                        own['t'][fr]=np.where(o,((rr[:,:,None]-PF[pi][None,None,1:])**2).sum(3).argmin(2)+1,0);used.add(lo_+fr);own['dirty']=1;made[key]=(lo_+fr)|pi<<12
                    nz=[nz[0],made[key]]
            nz+=[0]*(3-len(nz));r[q],r[4+q],r[8+q]=nz
print('merged tiles',len(made),'left',left)
for t in ALL.values():
    if t.get('dirty'):
        q=t['p'].replace('metatiles.bin','tiles.png');g_=Image.open(q);o=Image.fromarray(t['t'].reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128).astype(np.uint8),'P');o.putpalette(g_.getpalette());o.save(q,bits=4)
    t['m'].tofile(t['p'])
# elevation: every step he can take must be on the same height
for n in MP:
    d,b=load(n);c=d>>10&3;el=d>>12;h,w=d.shape;cnt={}
    for y in range(h):
        for x in range(w):
            if not c[y,x]:cnt.setdefault(int(el[y,x]),[]).append((x,y))
    print(n,{k:(len(v),v[:4] if len(v)<40 else '',sorted({b[y,x] for x,y in v})[:3]) for k,v in cnt.items()})
