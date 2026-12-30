# battle backs for the Cubi line, built on the approved front silhouettes (fronts are never changed)
from PIL import Image,ImageDraw
import numpy as np
from collections import deque
S='/tmp/cubi/originals_library/cubi_line/'
def load(n,raw=False):
    i=Image.open(S+n+'/Battle/front.png');a=np.array(i)
    if n=='Cubilume' and not raw:a=np.load('/home/claude/w/cubi/small.npy').copy()   # smaller redraw, see small.py
    return a,np.array(i.getpalette()[:48]).reshape(16,3)
def comps(m):
    s=np.zeros(m.shape,int);k=0
    for y,x in zip(*np.where(m)):
        if s[y,x]:continue
        k+=1;q=deque([(y,x)]);s[y,x]=k
        while q:
            v,u=q.popleft()
            for b in(-1,0,1):
                for a in(-1,0,1):
                    j,i=v+b,u+a
                    if 0<=j<64 and 0<=i<64 and m[j,i] and not s[j,i]:s[j,i]=k;q.append((j,i))
    return s,k
R=dict(ink=(29,23,52),d0=(45,31,82),d1=(65,43,109),d2=(79,54,131),m=(99,70,157),l=(137,101,190),br=(174,100,47),go=(240,171,62),gl=(255,221,116),bo=(116,69,64),k0=(128,36,115),k1=(222,65,174),k2=(255,145,230),c1=(15,171,211),c2=(145,255,255))
def lin(pts,x):return np.interp(x,[p[0] for p in pts],[p[1] for p in pts])
SP={
 'Cubilume':dict(up=[(16,17),(21,21),(43,23),(50,14)],lo=[(16,24),(21,27),(43,28),(50,22)],e=(21,43),bot=lambda x,y:y>=46),
 'Cubivault':dict(up=[(16,28),(20,25),(41,25),(46,25)],lo=[(16,32),(20,33),(41,34),(46,30)],e=(20,41),bot=lambda x,y:y>=51),
 'Cubiverse':dict(up=[(15,21),(21,24),(42,25),(49,21)],lo=[(15,28),(21,32),(42,33),(49,28)],e=(21,42),bot=lambda x,y:y>=50),
}
def near(pal,c):return int(((pal[1:]-np.array(c))**2).sum(1).argmin())+1
def back(n):
    a,pal=load(n);C={k:near(pal,v) for k,v in R.items()};s,_=comps(a>0);big=np.bincount(s.ravel())[1:].argmax()+1;B=s==big;o=a.copy()
    P=np.pad(B,1);edge=B&~(P[:-2,1:-1]&P[2:,1:-1]&P[1:-1,:-2]&P[1:-1,2:]);q=SP[n];e0,e1=q['e']
    for y in range(64):
        for x in range(64):
            if not B[y,x]:continue
            u,l=round(lin(q['up'],x)),round(lin(q['lo'],x))
            if y<u:                                    # cap: clear the gem that stood in front of it
                if (a[y,x] in(C['k0'],C['k1'],C['k2'],11,13,C['gl'],C['go'],C['br']) and n!='Cubiverse' and 22<x<40) or (y>u-4 and not edge[y,x]):o[y,x]=C['d1'] if y>=u-1 else C['d2']
                if n=='Cubiverse' and y<17:o[y,x]=a[y,x]
                continue
            if edge[y,x]:
                o[y,x]=C['bo'] if u<=y<=l else C['ink'];continue
            if y<=l:                                   # band wraps the head, no gem behind
                f=(y-u)/max(1,l-u);c='gl' if f<.3 else 'go' if f<.68 else 'br'
                if x>e1:c={'gl':'go','go':'br','br':'br'}[c]
                if x in(e0,e1):c='br'
                o[y,x]=C[c];continue
            if y==l+1:o[y,x]=C['d0'];continue
            if q['bot'](x,y) and a[y,x] not in(C['d0'],C['d1'],C['d2'],C['m'],C['l']):continue   # crystal foot stays
            t=(x-e0)/(e1-e0)
            if x<e0:c='l' if x==e0-1 else 'm'
            elif x>e1:c='d1' if x<e1+4 else 'd0'
            elif x==e1:c='d0'
            else:
                w=(x-e0)+(y-l)*.55;c='l' if w<7 else 'm' if w<17 else 'd2'
                if x-e0<1:c='l'
            if y==l+2 and x<=e1:c={'l':'m','m':'d2','d2':'d1'}.get(c,c)
            o[y,x]=C[c]
    # lower chin planes turn away from the light
    for x in range(64):
        ys=np.where(B[:,x])[0]
        if len(ys):
            for y in range(ys.max()-3,ys.max()):
                if B[y,x] and not edge[y,x] and o[y,x] in(C['l'],C['m'],C['d2']):o[y,x]={C['l']:C['m'],C['m']:C['d2'],C['d2']:C['d1']}[o[y,x]]
    return a,o,pal,C
if __name__=='__main__':
    W=Image.new('RGB',(3*770,770),(150,190,140))
    for k,n in enumerate(SP):
        a,o,pal,C=back(n)
        for j,z in enumerate((a,o)):
            r=np.zeros((64,64,4),np.uint8);r[...,:3]=pal[z];r[...,3]=(z>0)*255;i=Image.fromarray(r);i=i.resize((384,384),0) if j==0 else i.resize((640,640),0);W.paste(i.resize((320,320),0) if j==0 else i.resize((448,448),0),(k*770+(0 if j==0 else 320),200),i.resize((320,320),0) if j==0 else i.resize((448,448),0))
    W.save('/tmp/fr/bk.png')
