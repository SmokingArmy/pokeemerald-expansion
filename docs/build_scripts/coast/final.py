import textwrap,core,json
src=open('town.py').read().split("if __name__=='__main__':")
exec(src[0]);exec(textwrap.dedent(src[1]).replace("show(t,'/tmp/fr/t.png')","0"))
L=8
def pad(d):                                            # deep forest carried past the west edge
    d=np.asarray(d);o=np.zeros((d.shape[0],d.shape[1]+L),int);o[:,L:]=d
    for y in range(d.shape[0]):
        w=[int(v)&1023 for v in d[y,:2]];F={int(v)&1023 for v in d[20:24,:2].ravel()}
        for x in range(L):o[y,x]=d[20+y%4,x%2] if y<28 or len(d)>55 else d[y,x%2] if y<40 else d[y,0]
    return o
def level(d):                                          # water one step lower than land, so only the board and surfing reach it
    for y,x in np.ndindex(d.shape):
        i=int(d[y,x])&1023;c=int(d[y,x])>>10&3;a=ATT(i)&255
        if a==EN_['MB_OCEAN_WATER'] or a==EN_['MB_POND_WATER']:d[y,x]=i|c<<10|1<<12
        elif i in WT.values():
            k=[k for k,v in WT.items() if v==i][0];d[y,x]=i|(1 if k.count('W')>1 else c)<<10|3<<12
    return d
print('water kinds',{k:ATT(v)&255 for k,v in WT.items()})
RR=level(pad(RD));TT=level(pad(t.d))
json.dump([(x+L,y) for x,y in t.lamps],open('lamps.json','w'))
def near(k,*cs):p=POOL.pals[k];return sorted({int(np.abs(p[1:]-np.array(c)).sum(1).argmin())+1 for c in cs})
json.dump({'01':near(1,GLASS,(96,160,208)),'03':near(3,(144,200,232)),'04':near(4,(112,112,240),(136,160,248)),'12':near(12,(104,136,240))},open('lit.json','w'));print(open('lit.json').read())
np.savez('final.npz',route=RR,town=TT,PM0=core.PM0,PA0=core.PA0,PM=PM,PA=PA,SM=SM,SA=SA,TP=POOL.TP,TP0=core.TP0,T=POOL.T,**{'pal%d'%k:v for k,v in POOL.pals.items()},**{'orig%d'%k:v for k,v in orig.items()})
def pic2(d,town_,path):
    P.tiles=POOL.TP if town_ else core.TP0;P.meta=(PM if town_ else core.PM0).ravel();S.meta=SM.ravel();S.tiles=POOL.T
    for k,v in(POOL.pals if town_ else {**POOL.pals,**{k:orig[k] for k in(1,3,4)}}).items():(P if k<6 else S).pals[k]=[tuple(int(q) for q in c) for c in v]
    m=Map('LAYOUT_ROUTE102');m.P=P;m.S=S;m.cache={};i=m.render(np.asarray(d)).convert('RGB');i.save(path);return i
pic2(RR,0,'/tmp/fr/r.png');pic2(TT,1,'/tmp/fr/t.png')
from PIL import ImageDraw
for d,n in((RR,'r'),(TT,'t')):
    i=Image.open(f'/tmp/fr/{n}.png');D=ImageDraw.Draw(i,'RGBA')
    for y,x in np.ndindex(d.shape):
        c=int(d[y,x])>>10&3;e=int(d[y,x])>>12
        if c:D.rectangle((x*16,y*16,x*16+15,y*16+15),fill=(255,0,0,70))
        elif e==1:D.rectangle((x*16,y*16,x*16+15,y*16+15),fill=(0,0,255,60))
    for x in range(0,d.shape[1],4):D.text((x*16+2,0),str(x),fill=(255,255,0))
    for y in range(0,d.shape[0],4):D.text((0,y*16+2),str(y),fill=(255,255,0))
    i.save(f'/tmp/fr/{n}c.png')
