import numpy as np
from PIL import Image
import sys
sys.argv=['x'];src=open('/home/claude/repo/docs/build_scripts/nexus_cape.py').read();exec(src[:src.index("def paint(")])
U='/mnt/user-data/uploads/'
F={'rift':'8865f640-image.png','casual':'948bd2cf-image.png','agent':'e97a4282-image.png','frost':'4fcf609d-image.png','star':'3683372a-image.png'}
# original colours, front back side
def raw(g,k='normal'):
    i=Image.open(P+f'multiverse_test/multiverse_{g}_{k}.png');a=np.array(i);p=np.array(i.getpalette()[:48]+[0]*0).reshape(-1,3);return [ (p[np.minimum(a[:,x:x+32],len(p)-1)],a[:,x:x+32]>0) for x in range(0,a.shape[1],32)]
def fit(img,g,v,rc):
    """scale and offset that lay the picture's head on ours"""
    c,m=raw(g)[v];r0,c0=rc;ys,xs=np.nonzero(m&(np.arange(32)[:,None]<18));best=None
    H,W=img.shape[:2]
    for s in np.arange(12.6,13.3,.05):
        for ox in np.arange(c0*512+512/2-16*s-60,c0*512+256-16*s+60,2):
            for oy in np.arange(r0*504-80,r0*504+60,2):
                X=(ox+(xs+.5)*s).astype(int);Y=(oy+(ys+.5)*s).astype(int)
                if X.min()<0 or Y.min()<0 or X.max()>=W or Y.max()>=H:continue
                e=np.abs(img[Y,X].astype(int)-c[ys,xs]).sum(1).clip(0,150).mean()
                if best is None or e<best[0]:best=(e,s,ox,oy)
    e,s,ox,oy=best
    for d in(1,.5):
        for ds in(-.03,0,.03):
            for dx in(-d,0,d):
                for dy in(-d,0,d):
                    X=(ox+dx+(xs+.5)*(s+ds)).astype(int);Y=(oy+dy+(ys+.5)*(s+ds)).astype(int)
                    if X.min()<0 or Y.min()<0:continue
                    e=np.abs(img[Y,X].astype(int)-c[ys,xs]).sum(1).clip(0,150).mean()
                    if e<best[0]:best=(e,s+ds,ox+dx,oy+dy)
    return best
def sample(img,b,h=34):
    _,s,ox,oy=b;o=np.zeros((h,32,3),int)
    for y in range(h):
        for x in range(32):
            Y,X=oy+(y+.5)*s,ox+(x+.5)*s;q=img[max(int(Y-3),0):int(Y+4),max(int(X-3),0):int(X+4)]
            o[y,x]=np.median(q.reshape(-1,3),0) if q.size else (110,165,105)
    return o
if __name__=='__main__':
    res={}
    for n,f in F.items():
        img=np.array(Image.open(U+f).convert('RGB'))
        for r,g in enumerate(('male','female')):
            for v in range(3):
                b=fit(img,g,v,(r,v));res[n,g,v]=sample(img,b);print(n,g,v,[round(float(q),2) for q in b],flush=True)
    import pickle;pickle.dump(res,open('ext.pkl','wb'))
    z=8;W=Image.new('RGB',(6*34*z,6*35*z))
    for c,(g,v) in enumerate((g,v) for g in('male','female') for v in range(3)):
        q,m=raw(g)[v];q=np.where(m[...,None],q,(110,165,105)).astype(np.uint8);W.paste(Image.fromarray(q).resize((32*z,32*z),0),(c*34*z,0))
        for r,n in enumerate(F):W.paste(Image.fromarray(res[n,g,v].astype(np.uint8)).resize((32*z,34*z),0),(c*34*z,(r+1)*35*z))
    W.save('/tmp/fr/d.png')
