import json,re,os,sys
import numpy as np
from PIL import Image
R='/home/claude/repo/'
LAY={l['id']:l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if l}
H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();MT=open(R+'src/data/tilesets/metatiles.h').read()
def pal(p):
    L=open(p).read().split('\n')[3:19];return [tuple(int(v) for v in x.split()) for x in L]
class TS:
    def __init__(s,name):
        b=re.search(r'const struct Tileset '+name+r'\s*=\s*\{(.*?)\};',H,re.S).group(1)
        f=lambda k:re.search(r'\.'+k+r'\s*=\s*&?(\w+)',b).group(1)
        s.name=name;t=f('tiles')
        p=re.search(re.escape(t)+r'\[\]\s*=\s*\w+\("([^"]+)"',G).group(1);s.dir=os.path.dirname(p)+'/'
        png=R+s.dir+'tiles.png';im=Image.open(png);a=np.array(im)
        if im.mode!='P': a=15-(np.array(im.convert('L'))>>4)
        s.tiles=(a&15).reshape(a.shape[0]//8,8,a.shape[1]//8,8).swapaxes(1,2).reshape(-1,8,8)
        s.pals=[pal(R+s.dir+'palettes/%02d.pal'%i) for i in range(16)]
        m=re.search(re.escape(f('metatiles'))+r'\[\]\s*=\s*\w+\("([^"]+)"',MT).group(1);s.meta=np.fromfile(R+m,'<u2')
        a=re.search(re.escape(f('metatileAttributes'))+r'\[\]\s*=\s*\w+\("([^"]+)"',MT).group(1);s.attr=np.fromfile(R+a,'<u2');s.paths=(m,a)
class Map:
    def __init__(s,lid):
        l=LAY[lid];s.l=l;s.w,s.h=l['width'],l['height'];s.d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(s.h,s.w)
        s.P=TS(l['primary_tileset']);s.S=TS(l['secondary_tileset']);s.cache={}
    def metat(s,i,np_=512,nt=512,npal=6):
        i=int(i)
        if i in s.cache:return s.cache[i]
        t=s.P if i<np_ else s.S;k=i if i<np_ else i-np_;n=12
        o=np.zeros((16,16,3),np.uint8);o[:]=s.P.pals[0][0]
        if (k+1)*n<=len(t.meta):
            for q,v in enumerate(t.meta[k*n:k*n+n]):
                v=int(v);ti=v&1023;p=v>>12
                T=(s.P.tiles if ti<nt else s.S.tiles);ti=ti if ti<nt else ti-nt
                if ti>=len(T):continue
                c=T[ti]
                if v&1024:c=c[:,::-1]
                if v&2048:c=c[::-1]
                pl=np.array((s.P if p<npal else s.S).pals[p],np.uint8)
                y,x=(q%4)//2*8,(q%4)%2*8;b=o[y:y+8,x:x+8];b[c>0]=pl[c[c>0]]
        s.cache[i]=o;return o
    def render(s,d=None,**k):
        d=s.d if d is None else d
        return Image.fromarray(np.block([[[s.metat(v&1023,**k)] for v in r] for r in d]) if 0 else np.concatenate([np.concatenate([s.metat(v&1023,**k) for v in r],1) for r in d],0))
