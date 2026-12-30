from zoom import *
import re
n='NebulaneBase';l=LAY[J[n]['layout']];hd=open(R+'src/data/tilesets/metatiles.h').read()
def mp(ts):return R+re.search(r'gMetatiles_'+ts.replace('gTileset_','')+r'\[\][^"]*"([^"]+)"',hd).group(1)
ps=[mp(l['primary_tileset']),mp(l['secondary_tileset'])];MT=[np.fromfile(p,'<u2').reshape(-1,12) for p in ps];AP=[p.replace('metatiles.bin','metatile_attributes.bin') for p in ps];AT=[np.fromfile(p,'<u2') for p in AP]
print([m.shape for m in MT],ps)
d,b=load(n);g=lambda i:MT[i>>9][i&511]
if __name__=='__main__':
    for x,y in((30,41),(31,41),(40,25),(41,25),(54,23),(55,23),(65,15),(66,15),(24,19),(25,19),(28,36),(29,36),(52,36)):
        i=int(d[y,x]&1023);print((x,y),i,[[hex(int(v)) for v in g(i)[k:k+4]] for k in(0,4,8)],'uses',int(((d&1023)==i).sum()))
    from PIL import Image as I
    for p in ps:
        t=I.open(p.replace('metatiles.bin','tiles.png'));a=np.array(t);print(t.size,t.mode);tt=a.reshape(a.shape[0]//8,8,-1,8).swapaxes(1,2).reshape(-1,64);print('empty tiles',int((tt==0).all(1).sum()),len(tt))
