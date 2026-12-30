# everything drawn over the player, on any map we made
import sys
exec(open('doors.py').read().split("AN=en.index")[0])
from PIL import ImageDraw
MP=['LittlerootTown','EvermereStarterGrove','Route101','OldaleTown','Route102','DrescoCity','GalaxyRoute','NebulaneBase','LittlerootTown_BrendansHouse_1F','LittlerootTown_BrendansHouse_2F','DrescoCity_RedDoor_1F','DrescoCity_RedDoor_2F','DrescoCity_RedDoor_Lab','Route102_OldMansHouse']
def scan():
    U={}
    for n in MP:
        l=LAY[J[n]['layout']];pt,st=l['primary_tileset'],l['secondary_tileset']
        try:A,B=TS(pt),TS(st)
        except Exception as e:print('skip',n,e);continue
        d,b=load(n);h,w=d.shape;c=d>>10&3
        for y in range(h):
            for x in range(w):
                i=int(d[y,x]&1023);r=(A if i<512 else B)['m'][i&511]
                if not r[8:].any():continue
                k='walk' if not c[y,x] else 'above' if y+1<h and not c[y+1,x] else None
                if k:U.setdefault((pt if i<512 else st,i),dict(n=n,where=[],k=set()))
                if k:u=U[pt if i<512 else st,i];u['where'].append((n,x,y));u['k'].add(k)
    return U
if __name__=='__main__':
    U=scan();K=sorted(U,key=lambda k:(k[0],k[1]));W=Image.new('RGB',(12*110,(len(K)+11)//12*130),'black');Dw=ImageDraw.Draw(W);R_={}
    from zoom import full
    for j,k in enumerate(K):
        u=U[k];n,x,y=u['where'][0];l=LAY[J[n]['layout']];im=R_.setdefault(n,full(n));A,B=TS(l['primary_tileset']),TS(l['secondary_tileset']);pals=A['pal'][:6]+B['pal'][6:13]
        r=(A if k[1]<512 else B)['m'][k[1]&511];o=np.array(im.crop((x*16,y*16,x*16+16,y*16+16)))//3
        for q in range(4):
            v=int(r[8+q]);i=v&1023;t=(A if i<512 else B)['t'][i&511]
            if v>>10&1:t=t[:,::-1]
            if v>>11&1:t=t[::-1]
            s=(slice(q//2*8,q//2*8+8),slice(q%2*8,q%2*8+8));
            if v:o[s]=np.where(t[...,None]>0,pals[v>>12][t],o[s])
        W.paste(Image.fromarray(o.astype(np.uint8)).resize((96,96),0),(j%12*110,j//12*130));Dw.text((j%12*110,j//12*130+97),f"{k[1]} {k[0][9:21]}\n{'/'.join(sorted(u['k']))} {len(u['where'])}",fill='white')
    W.save('/tmp/fr/lay.png');print(len(K))
