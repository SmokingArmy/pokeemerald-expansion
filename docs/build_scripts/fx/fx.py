import numpy as np
from PIL import Image
S=4
PAL={'fire':[(40,8,24),(112,16,24),(192,32,16),(248,88,8),(248,152,16),(248,216,64),(248,248,208),(24,16,24),(56,48,56),(104,88,96),(152,136,144)],
'water':[(8,16,72),(16,48,144),(24,96,216),(64,168,248),(144,224,248),(240,248,248),(248,248,192),(120,128,200),(184,192,232),(224,232,248)],
'grass':[(8,40,24),(16,88,32),(48,144,32),(136,208,24),(216,248,72),(248,248,208),(88,40,152),(176,72,224),(248,152,248)]}
def grid(n=64,cx=32,cy=32):
    y,x=np.mgrid[0:n*S,0:n*S];x=(x+.5)/S-cx;y=(y+.5)/S-cy;return x,y,np.hypot(x,y),np.arctan2(y,x)
def ramp(I,th,idx):    # intensity -> palette index, 0 clear
    o=np.zeros(I.shape,np.uint8)
    for t,i in zip(th,idx):o[I>=t]=i
    return o
def over(a,b):a=a.copy();a[b>0]=b[b>0];return a
def down(a):           # majority of the 4x4 block; clear wins ties so edges stay crisp
    h,w=a.shape;b=a.reshape(h//S,S,w//S,S).transpose(0,2,1,3).reshape(h//S,w//S,-1);o=np.zeros(b.shape[:2],np.uint8);best=np.zeros(b.shape[:2])
    for v in range(16):
        c=(b==v).sum(2)
        m=c>best;o[m]=v;best[m]=c[m]
    return o
def vn(shape,seed,k=9):  # smooth random field 0..1, for dissolves
    g=np.random.RandomState(seed).rand(k,k);g=(g-g.min())/(g.max()-g.min());im=Image.fromarray((g*255).astype(np.uint8)).resize(shape[::-1],3);a=np.array(im).astype(float);r=a.argsort(axis=None).argsort().reshape(a.shape);return r/r.max()
def noise(a,k,seed,t=0):
    r=np.random.RandomState(seed);v=0
    for i in range(1,k+1):v=v+np.sin(a*r.randint(2,9)+r.rand()*6.28+t*r.choice([-1,1])*r.uniform(.5,1.5))/i
    return v/2
def spark(o,x,y,cx,cy,r,i,j):   # four point star
    d=np.abs(x-cx)**.6+np.abs(y-cy)**.6;o=over(o,ramp(-d,[-(r**.6),-(r*.45)**.6],[i,j]));return o
# ---- fire
FT=[.12,.28,.45,.6,.74,.87,.95];FI=[1,2,3,4,5,6,7]
def rock(x,y,R,seed,rot):
    r=np.hypot(x,y);a=np.arctan2(y,x)+rot;e=R*(1+.13*noise(a,4,seed));m=r<e;l=(-x-y)/(R*1.4)+.35*noise(a*2,3,seed+1)*(r/R)
    o=np.where(m,ramp(l+2,[0,1.75,2.15,2.55],[8,9,10,11]),0).astype(np.uint8);o[(r>e-1.1)&m]=8;return o
def meteor_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;I=1-r/(7+13*g)*(1+.25*noise(a,5,3,f*1.6));o=ramp(I,[t*.95 for t in FT],FI);o=over(o,rock(x,y,3+6*g,5,f*.5))
        for k in range(7):
            q=k*.9+f*.55;d=27-6.2*f;o=spark(o,x,y,d*np.cos(q),d*np.sin(q),3.4,4,6)
        return o
    t=f-4;u=(x-y)/2**.5;v=(x+y)/2**.5     # flying up and to the right
    L=np.clip(-(u-8)/40,0,1);w=11.5*(1-L)**.75*(1+.2*np.sin(u*.5+t*1.6));I=(1-np.abs(v+1.7*np.sin(u*.22+t*1.57)*L)/np.maximum(w,.1))*(1-L*.55);I[(u>8)]=0
    h=np.hypot(u-9,v);I=np.maximum(I,1.08-h/14);o=ramp(I,FT,FI);o=over(o,rock(x-7,y+7,8.2,5,t*.9))
    for k in range(5):
        s=((k*.21+t*.25)%1);o=spark(o,x,y,-6-22*s+4*np.sin(k*2.1),6+22*s+5*np.cos(k*1.7),2.7,4,6)
    return o
def meteor_b(f):
    x,y,r,a=grid();g=(f+1)/8;R=30*g**.55
    n=noise(a,6,11)+.5*noise(a*2,5,12);I=1.15-(r/R)*(1+.22*n);hole=np.clip((g-.42)/.58,0,1)*R*1.02*(1+.2*noise(a,6,13));I=np.where(r<hole,0,I);I=I*(1-.42*g)
    o=ramp(I,FT,FI)
    o[r>31]=0
    if g>.7:o[vn(x.shape,6,12)<(g-.7)/.34]=0
    for k in range(9):
        q=k*.7+.3;d=6+27*g**.7;px,py=d*np.cos(q),d*np.sin(q)*.85+9*g*g;rr=max(1.2,(3.6-(k%3)*.7)*(1.1-.7*g));o=over(o,rock(x-px,y-py,rr,20+k,f*.8+k))
    return o
def nova_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;arm=np.cos(2*a+r*.28-f*1.2);I=(1.0-r/(12+19*g))*(.62+.5*arm);I=np.maximum(I,1.2-r/(3+8*g));return ramp(I,FT,FI)
    t=f-4;I=1.35-r/16*(1+.05*noise(a,5,2,t*1.5));I=np.maximum(I,(1.05-r/29)*(.55+.55*np.abs(np.cos(4*a+t*.39))**2.2))
    I=I-.13*(noise(a*2+r*.3,5,9,t)>.45)*(r<14);return ramp(I,FT,FI)
def nova_b(f):   # top left quarter of 128x128
    x,y,r,a=grid(64,64,64);g=(f+1)/10;R=60*g**.5;n=noise(a*4,1,1)*0+.12*np.cos(12*a+f*.4)+.08*np.cos(20*a-f*.7)
    I=1.3-(r/R)*(1+n);hole=max(0,(g-.38)/.62)**.8*62;I=np.where(r<hole*(1+n*1.3),0,I)*(1-.3*g)
    o=ramp(I,FT,FI);s=62*min(1,g*1.7);w=4.6*(1-g)+1.1;ring=1-np.abs(r-s)/w
    if g<.75:o=over(o,ramp(ring,[.1,.4,.72],[4,6,7]))
    ray=np.abs(np.sin(6*a))**26*(r<R*1.12)*(r>hole*1.1)*(1.05-g);o=over(o,ramp(ray,[.45,.68],[6,7]))
    o[r>62.5]=0
    if g>.78:o[vn(x.shape,4,14)<(g-.78)/.26]=0
    if g>.3:
        for k in range(7):
            q=np.pi+.12+k*.22;d=(16+k%3*7)+52*(g-.3);o=spark(o,x,y,d*np.cos(q),d*np.sin(q),4.4*(1.25-g),4,6)
    return o
# ---- water
WT=[.1,.3,.5,.68,.83,.94];WI=[1,2,3,4,5,6]
def crescent(x,y,R,cut,off):
    m=(np.hypot(x,y)<R)&(np.hypot(x-off[0],y-off[1])>cut);return m
def drop(o,x,y,px,py,R):
    r=np.hypot(x-px,y-py);o=over(o,np.where(r<R,2,0).astype(np.uint8));o=over(o,np.where(r<R-.9,4,0).astype(np.uint8));return over(o,np.where(np.hypot(x-px+R*.3,y-py+R*.3)<R*.36,6,0).astype(np.uint8))
def moon_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;arm=np.cos(a*1.0-r*.22+f*1.5);I=(1.02-r/30)*(.35+.75*arm)*(r>5+6*g);o=ramp(I,[.32,.5,.66,.8],[1,2,3,5])
        R=3+9*g;o=over(o,np.where(crescent(x,y,R+1.1,R*.86-1,(R*.42,-R*.3)),8,0).astype(np.uint8));o=over(o,np.where(crescent(x,y,R,R*.86,(R*.42,-R*.3)),10,0).astype(np.uint8))
        for k in range(5):q=k*1.257-f*.7;d=26-4.5*f;o=drop(o,x,y,d*np.cos(q),d*np.sin(q),2.3)
        return o
    t=f-4;q=t*np.pi/8;u=(x-y)/2**.5;v=(x+y)/2**.5;o=np.zeros(x.shape,np.uint8)
    L=np.clip(-(u-2)/34,0,1);w=9*(1-L)*(1+.25*np.sin(u*.45+t*1.57));I=(1-np.abs(v+3*np.sin(u*.2+t*1.57)*L)/np.maximum(w,.1))*(1-L*.6);I[u>2]=0;o=ramp(I,WT,WI)
    c,s=u*np.cos(q*0)+0,v;mm=(np.hypot(u-1,v)<16)&(np.hypot(u+7,v)>14.2);o=over(o,np.where(mm,8,0).astype(np.uint8));mm=(np.hypot(u-1,v)<14.9)&(np.hypot(u+7,v)>15.2);o=over(o,np.where(mm,10,0).astype(np.uint8));mm=(np.hypot(u-1,v)<14.9)&(np.hypot(u+5.5,v)>17.2);o=over(o,np.where(mm,7,0).astype(np.uint8))
    for k in range(4):z=(k*.25+t*.25)%1;o=drop(o,x,y,-4-20*z+7*np.sin(k*2),4+20*z+7*np.cos(k*2),2.4-1.2*z)
    return o
def moon_b(f):
    x,y,r,a=grid();g=(f+1)/8;o=np.zeros(x.shape,np.uint8);yy=y-14
    e=np.hypot(x,yy*2.7);R=8+22*g**.6;I=1-np.abs(e-R)/(5.5*(1.15-g));o=ramp(I,[.1,.4,.72],[2,4,6])
    H=34*np.sin(np.pi*min(1,g*1.05))**.8
    for k in range(-3,4):
        cx=k*(3.2+5.2*g);h=H*(1-.13*abs(k));top=14-h;tt=np.clip((14-y)/max(h,1),0,1);wd=3.4*(1-tt)**.6+.6;px=cx+k*2.6*tt*tt*(1+g);m=(np.abs(x-px)<wd)&(y<14)&(y>top);sh=np.where(np.abs(x-px)<wd*.45,5,3);o=over(o,np.where(m,sh,0).astype(np.uint8))
        o=drop(o,x,y,cx+k*2.6*(1+g)*1.05,top-2-4*g,2.7-1.3*g)
    if f<4:o=over(o,ramp(1-r/(17-3*f),[.1,.4,.7],[4,5,6]))
    return o
def tide_a(f):   # the moon, rising and shining
    x,y,r,a=grid();g=min(1,(f+1)/5);R=21*g+3;p=f*.4
    I=(1.12-r/(R+10))*(.75+.25*np.cos(8*a+p));o=ramp(I,[.12,.24,.36],[1,2,3]) if f>1 else np.zeros(x.shape,np.uint8)
    m=r<R;l=(-x-y)/(R*1.4);b=np.where(m,ramp(l+2,[0,1.45,1.85,2.45],[8,9,10,7]),0).astype(np.uint8)
    for cx,cy,cr in((.35,.25,.22),(-.3,.4,.15),(.05,-.35,.13),(-.45,-.1,.12),(.5,-.3,.1)):
        d=np.hypot(x-cx*R,y-cy*R);b[(d<cr*R)&m]=9;b[(d<cr*R)&(np.hypot(x-cx*R-.9,y-cy*R-.9)>cr*R)&m]=8
    return over(o,b)
def tide_b(f):
    x,y,r,a=grid(64,64,64);g=(f+1)/10;R=60*min(1,.35+g*.8);arm=np.cos(4*a);   # four mirrored arms make a whirlpool
    sw=np.cos(8*np.abs(np.abs(a)-np.pi/2-.4)-r*.24+f*1.1);I=(1.12-(r/R)**1.7)*(.52+.55*sw);I=np.where(r>R*(1+.06*np.cos(16*a+f)),0,I);o=ramp(I,[.1,.3,.52,.7,.86,.96],[1,2,3,4,5,6])
    c=1-np.abs(r-R*.97)/(3.4+1.5*np.cos(12*a+f*1.3));o=over(o,ramp(c,[.05,.5],[5,6]))
    k=1.25-r/(9+7*np.sin(np.pi*g));o=over(o,ramp(k,[.2,.45,.7],[4,5,6]))
    if g>.55:
        q=(g-.55)/.45;o[vn(x.shape,31,14)<q*1.02]=0
        for n in range(6):z=np.pi+.15+n*.25;d=24+n%3*10+22*q;o=drop(o,x,y,d*np.cos(z),d*np.sin(z),3.3*(1.3-q))
    return o
# ---- grass
GT=[.1,.28,.48,.66,.82,.93];GI=[1,2,3,4,5,6]
def star5(x,y,R,rot,inner=.45):
    a=np.arctan2(y,x)+rot;r=np.hypot(x,y);k=np.pi/5;t=np.abs(((a+k)%(2*k))-k)/k;return r/(R*(1-(1-inner)*t))
def leaf(o,x,y,px,py,R,q,c=(1,4,5)):
    u=(x-px)*np.cos(q)+(y-py)*np.sin(q);v=-(x-px)*np.sin(q)+(y-py)*np.cos(q);w=R*.42*(1-(u/R)**2);m=(np.abs(u)<R)&(np.abs(v)<w);o=over(o,np.where(m,c[0],0).astype(np.uint8));m2=(np.abs(u)<R-.9)&(np.abs(v)<w-.8);return over(o,np.where(m2,np.where(v<0,c[2],c[1]),0).astype(np.uint8))
def seed_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;I=1-r/(6+12*g);o=ramp(I*(.8+.25*np.cos(5*a+f)),[.12,.35,.6],[7,8,9]);s=star5(x,y,5+8*g,-np.pi/2+f*.25);o=over(o,ramp(1.0-s,[0,.12,.45],[3,5,6]))
        for k in range(6):q=k*1.047+f*.6;d=27-5*f;o=leaf(o,x,y,d*np.cos(q),d*np.sin(q),4.2,q+1.6)
        return o
    t=f-4;o=np.zeros(x.shape,np.uint8);u=(x-y)/2**.5;v=(x+y)/2**.5;L=np.clip(-(u-4)/38,0,1);w=8*(1-L);I=(1-np.abs(v)/np.maximum(w,.1))*(1-L*.6);I[u>4]=0;o=ramp(I,[.1,.4,.72],[7,8,9])
    for k in (0,1):
        vv=5.5*np.sin(u*.28+t*1.57+k*np.pi);m=(np.abs(v-vv*(.4+L))<1.6*(1-L*.6))&(u<6)&(u>-30);o=over(o,np.where(m,3 if k else 4,0).astype(np.uint8))
    s=star5(x-6,y+6,13,-np.pi/2+t*.314);return over(o,ramp(1-s,[0,.1,.42],[3,5,6]))
def seed_b(f):   # a ring of vines closes round the target, then a star flower opens
    x,y,r,a=grid();g=(f+1)/8;o=np.zeros(x.shape,np.uint8);n=np.pi*min(1,g*1.7)
    for sd in(1,-1):
        for z in np.arange(0,n,.035):
            q=np.pi/2+sd*z;R=23+2.6*np.sin(z*5+(sd<0)*2);px,py=R*np.cos(q),R*np.sin(q);w=2.9-.45*z;d=np.hypot(x-px,y-py);o[(d<w)&(o!=4)&(o!=3)]=1;o[d<w-1]=3;o[np.hypot(x-px+.7,y-py+.7)<w-1.9]=4
        for k in range(4):
            z=.5+k*.72
            if z<n:q=np.pi/2+sd*z;o=leaf(o,x,y,28*np.cos(q),28*np.sin(q),min(6.5,2+7*(n-z)),q+sd*.6)
    if g>.35:
        z=min(1,(g-.3)*2);o=over(o,ramp(1.05-r/(22*z),[.1,.35],[7,8]));s=star5(x,y,20*z,-np.pi/2+g*.5,.5);o=over(o,ramp(1-s,[0,.09,.34,.66],[7,8,9,6]))
    if g>.7:o[vn(x.shape,9,12)<(g-.7)/.34]=0
    for k in range(6):
        if g>.45:q=k*1.05+.4;d=12+24*(g-.4);o=spark(o,x,y,d*np.cos(q),d*np.sin(q),4*(1.2-g)+1,5,6)
    return o
def bloom_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;I=(1.05-r/(9+16*g))*(.7+.35*np.cos(5*a-r*.2+f*1.2));o=ramp(I,[.15,.38,.62,.85],[7,8,9,6])
        for k in range(8):q=k*.785+f*.5+.2;d=28-5.5*f;o=leaf(o,x,y,d*np.cos(q),d*np.sin(q),5,q+1.2,(7,8,9) if k%2 else (1,4,5))
        return o
    t=f-4;I=1.25-r/17*(1+.12*np.cos(5*a+t*1.25));o=ramp(I,[.12,.3,.5,.72,.92],[7,8,9,5,6]);s=star5(x,y,10,-np.pi/2-t*.314);o=over(o,ramp(1-s,[0,.2],[5,6]))
    for k in range(5):q=k*1.257+t*.4;o=leaf(o,x,y,20*np.cos(q),20*np.sin(q),6,q+1.57)
    return o
def bloom_b(f):
    x,y,r,a=grid(64,64,64);g=(f+1)/10;o=np.zeros(x.shape,np.uint8);op=min(1,g*1.9);fade=max(0,(g-.6)/.4)
    for n,(R,c,ph) in enumerate(((61,(1,2,3,4),0),(48,(2,3,4,5),np.pi/8),(33,(7,8,9,9),0),(19,(8,9,6,6),np.pi/8))):
        k=np.abs(np.cos(4*(a+ph)))**.62;e=R*op*(.34+.66*k);z=r/np.maximum(e,.1);rib=np.abs(np.sin(4*(a+ph)));p=np.where(z<1,ramp(2-z+.18*(k>.93),[1,1.07,1.3,1.62],list(c)),0).astype(np.uint8);o=over(o,p)
    o=over(o,ramp(1.1-r/(9*op),[.1,.4,.75],[4,5,6]))
    if g<.55:s=62*min(1,g*2);o=over(o,ramp(1-np.abs(r-s)/3.2,[.1,.5],[9,6]))
    if fade>0:
        o[vn(x.shape,8,14)<fade*1.02]=0
        for n in range(8):q=np.pi+.1+n*.19;d=20+n%4*9+24*fade;o=leaf(o,x,y,d*np.cos(q),d*np.sin(q),6.5*(1.2-fade*.7),q+n,(7,8,9) if n%2 else (1,4,5))
    return o
M=[('meteor_spark','fire',meteor_a,8,meteor_b,8),('nova_burst','fire',nova_a,8,nova_b,10),('moon_splash','water',moon_a,8,moon_b,8),('lunar_tide','water',tide_a,8,tide_b,10),('star_seed','grass',seed_a,8,seed_b,8),('astral_bloom','grass',bloom_a,8,bloom_b,10)]
if __name__=='__main__':
    import os;D='/home/claude/repo/graphics/battle_anims/multiverse/';os.makedirs(D,exist_ok=True)
    W=Image.new('RGB',(18*130,6*134),(40,44,80));y=0
    for n,e,A,na,B,nb in M:
        P=[(0,248,0)]+PAL[e];P+=[(0,0,0)]*(16-len(P));fl=[v for c in P for v in c]
        for s,F,k in((('charge'),A,na),('burst',B,nb)):
            fr=[down(F(i)) for i in range(k)];im=Image.fromarray(np.concatenate(fr),'P');im.putpalette(fl);im.save(D+f'{n}_{s}.png',bits=4)
            for i,q in enumerate(fr):
                if s=='burst' and nb==10:q=np.block([[q,q[:,::-1]],[q[::-1],q[::-1,::-1]]])
                z=2 if q.shape[0]==64 else 1;m=Image.fromarray(((q>0)*255).astype(np.uint8)).resize((128,128),0);t=Image.fromarray(q,'P');t.putpalette(fl);W.paste(t.convert('RGB').resize((128,128),0),((i+(na if s=='burst' else 0))*130,y),m)
        y+=134
    W.save('/tmp/fr/fx.png')
