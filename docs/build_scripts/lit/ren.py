import json,numpy as np,os
from PIL import Image
R='/home/claude/repo/data/'
LJ={l.get('id'):l for l in json.load(open(R+'layouts/layouts.json'))['layouts'] if l}
import re
def tsdir(sym):                       # gTileset_X -> folder through headers
    g=open(R.replace('data/','src/data/tilesets/graphics.h')).read();n=sym.replace('gTileset_','gTilesetTiles_')
    m=re.search(n+r'\b[^"]*"([^"]+)/tiles',g);return '/home/claude/repo/'+m[1]
def load(m):
    mj=json.load(open(R+f'maps/{m}/map.json'));l=LJ[mj['layout']]
    dirs=[tsdir(l['primary_tileset']),tsdir(l['secondary_tileset'])]
    T=[];M=[];P=[]
    for i,d in enumerate(dirs):
        a=np.array(Image.open(d+'/tiles.png'));h,w=a.shape;T.append(a.reshape(h//8,8,w//8,8).swapaxes(1,2).reshape(-1,8,8))
        M.append(np.fromfile(d+'/metatiles.bin','<u2'))
        P.append([[tuple(map(int,x.split())) for x in open(d+f'/palettes/{k:02d}.pal').read().split('\n')[3:19]] for k in range(16)])
    att=[os.path.getsize(d+'/metatile_attributes.bin') for d in dirs]
    b=np.fromfile('/home/claude/repo/'+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])&1023
    nt=512 if not any('NUM' in x for x in()) else 512
    return dirs,T,M,P,b,att
def render(m,NT=512,NM=512,NP=6):
    dirs,T,M,P,b,att=load(m);H,W=b.shape;n=12 if len(M[0])/(att[0]/2)>=11 else 8
    pal=np.full((H*16,W*16),-1);ix=np.zeros((H*16,W*16),int)
    for y in range(H):
        for x in range(W):
            k=b[y,x];q=M[0][k*n:k*n+n] if k<NM else M[1][(k-NM)*n:(k-NM)*n+n]
            for i,v in enumerate(q):
                t=v&1023;s=T[0] if t<NT else T[1];t2=t if t<NT else t-NT
                if t2>=len(s):continue
                g=s[t2]
                if v&1024:g=g[:,::-1]
                if v&2048:g=g[::-1]
                Y=y*16+(i%4)//2*8;X=x*16+(i%2)*8;o=g>0
                pal[Y:Y+8,X:X+8][o]=v>>12;ix[Y:Y+8,X:X+8][o]=g[o]
    PA=np.array([P[0][p] if p<NP else P[1][p] for p in range(16)],np.uint8)
    rgb=PA[np.maximum(pal,0),ix];return rgb,pal,ix,dirs,PA
if __name__=='__main__':
    import sys
    for m in sys.argv[1:]:
        r,*_=render(m);print(m,r.shape,_[2]);Image.fromarray(r).save(f'/tmp/r_{m}.png')
