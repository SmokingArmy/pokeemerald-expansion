from cut import *
def resize(c,m,h,w,lam=1.0,pw=1.0):
    """shrink that favours the pixels which differ from their surroundings: lines, rings, eyes and stars survive"""
    H,W=m.shape;avg,al=area(c,m,h,w)
    p=np.pad(avg,((1,1),(1,1),(0,0)));pa=np.pad(al,1);g=[1,2,1];n=0;d=0
    for dy in range(3):
        for dx in range(3):k=g[dy]*g[dx];n=n+k*p[dy:dy+h,dx:dx+w]*pa[dy:dy+h,dx:dx+w,None];d=d+k*pa[dy:dy+h,dx:dx+w]
    guide=n/np.maximum(d,1e-6)[...,None];o=np.zeros((h,w,3));sy,sx=H/h,W/w
    for y in range(h):
        a,b=y*sy,(y+1)*sy;ya=np.arange(int(a),min(H,int(np.ceil(b-1e-9))));wy=np.minimum(ya+1,b)-np.maximum(ya,a)
        for x in range(w):
            if al[y,x]<=.5:continue
            q,r=x*sx,(x+1)*sx;xa=np.arange(int(q),min(W,int(np.ceil(r-1e-9))));wx=np.minimum(xa+1,r)-np.maximum(xa,q);v=c[np.ix_(ya,xa)];k=np.outer(wy,wx)*m[np.ix_(ya,xa)]*(np.linalg.norm(v-guide[y,x],axis=2)/441+1e-3)**lam;o[y,x]=(v*k[...,None]).sum((0,1))/max(k.sum(),1e-9)
    return o,al
def vivid(rgb,s=1.12,ct=1.06):
    g=rgb.mean(2,keepdims=True);o=g+(rgb-g)*s;return np.clip((o-96)*ct+96,0,255)
INK=(24,16,36)
def finish(o,al,ink=INK):
    m=al>.5;l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if z[j]>3]);p=np.pad(m,1);e=m&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);o=o.copy();L=o.mean(2);cy=(o[...,2]>150)&(o[...,0]<150)&(o[...,1]>120)
    o[e&~cy]=np.array(ink);return o,m
if __name__=='__main__':
    im=lambda a,P,z:Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
    SD=[(20,14,32),(44,34,56),(74,54,88),(98,76,116),(130,110,150),(168,150,190),(206,192,224),(242,236,250),(240,64,150),(255,150,205),(150,36,100),(26,34,70),(38,74,140),(80,150,210),(70,220,240)]
    W=Image.new('RGB',(1900,1250),(120,176,120));y=0
    for s,hh in((2,(38,42,48)),(0,(28,31,36))):
        x=0
        for h in hh:
            for lam in(0,.6,1.2):
                r=[]
                for k in('di','li'):
                    c,m=fig(s,k);f=h/fig(s,'di')[1].shape[0];H=int(round(m.shape[0]*f));w=int(round(m.shape[1]*f));o,al=resize(c,m,H,w,lam);r.append(finish(vivid(o),al))
                (a,b),P=quant(r,seed=SD);W.paste(im(a,P,4),(x,y));W.paste(im(b,P,4),(x,y+210));W.paste(im(a,P,2),(x+120,y+420));x+=210
        y+=600
    W.save('/tmp/fr/d1.png')
