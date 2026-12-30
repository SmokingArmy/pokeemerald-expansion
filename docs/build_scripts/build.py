import csv,json,glob,os,collections
import numpy as np
from PIL import Image,ImageDraw
B='/home/claude/lib/01_EXTRACTION_AND_ATLASES/'
O=B+'01_ORIGINAL_EXTRACTION/Unbound_v8.6/'
rows=list(csv.DictReader(open(O+'04_CHARACTER_ANIMATION_INDEX/CHARACTER_ASSEMBLY_INDEX.csv')))
out={};bad=[]
for r in rows:
    d=r['definition']
    fr=sorted(glob.glob(O+f'01_ORIGINAL_INDEXED_FRAMES/{d}_slot_*.png'))
    if not fr: bad.append((d,'noframes'));continue
    F=[np.array(Image.open(f)) for f in fr]
    prev=[p for p in glob.glob(B+f'02_CHARACTER_REVIEW/characters/{d}/*/*') if 'palette_candidate' in p or 'overworld_main_TAG' in p]
    best=None
    for p in prev:
        P=np.array(Image.open(p).convert('RGBA')).astype(int)
        key=(P[...,0]<<16)|(P[...,1]<<8)|P[...,2]
        key=np.where(P[...,3]==0,-1,key)
        f=F[0];h,w=f.shape
        for y in range(P.shape[0]-h+1):
            for x in range(P.shape[1]-w+1):
                c=key[y:y+h,x:x+w]
                # quick test: each index -> single colour
                ok=True;pal={}
                for i in np.unique(f):
                    if i==0: continue
                    u=c[f==i]
                    if u.min()!=u.max() or u[0]==-1: ok=False;break
                    pal[int(i)]=int(u[0])
                if ok and len(set(pal.values()))>=min(6,len(pal)-2):
                    best=(p,x,y,pal);break
            if best:break
        if best:break
    if not best: bad.append((d,'nomatch',len(prev)));continue
    p,x0,y0,pal=best
    # extend with other frames by locating them anywhere on a horizontal grid
    P=np.array(Image.open(p).convert('RGBA')).astype(int);key=(P[...,0]<<16)|(P[...,1]<<8)|P[...,2]
    for f in F[1:]:
        h,w=f.shape;done=False
        for y in range(P.shape[0]-h+1):
            for x in range(P.shape[1]-w+1):
                c=key[y:y+h,x:x+w]
                m=np.zeros_like(f,bool);good=True
                for i,v in pal.items():
                    s=c[f==i]
                    if s.size and (s!=v).any(): good=False;break
                if good:
                    for i in np.unique(f):
                        if i and int(i) not in pal:
                            s=c[f==i]
                            if s.min()==s.max(): pal[int(i)]=int(s[0])
                    done=True;break
            if done:break
    out[d]=dict(tag=r['palette_tags'],dim=r['dimensions'],n=len(F),slots=[int(f[-7:-4]) for f in fr],pal=pal)
json.dump(out,open('/home/claude/w/lib.json','w'))
print(len(out),len(bad),bad[:40]);print(collections.Counter(len(v['pal']) for v in out.values()))
