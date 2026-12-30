import sys;sys.path.insert(0,'/home/claude/w/fx')
from fx import *
import fx as FX
PAL.update(dream=[(40,8,72),(96,24,152),(168,32,232),(232,96,240),(248,176,248),(248,240,248),(248,224,120),(72,144,240),(152,232,248)],
void=[(8,8,16),(32,32,48),(72,72,96),(128,128,152),(192,192,216),(248,248,248),(96,48,176),(168,96,240)],
arc=[(56,32,0),(144,88,0),(224,152,0),(248,216,24),(248,248,160),(248,248,248),(24,120,200),(48,232,240),(184,248,248),(96,104,136),(200,200,216)],
flare=PAL['fire'])
DI=[1,2,3,4,5,6]
def ringi(r,R,w):return 1-np.abs(r-R)/w
# --- Dream Pulse: rings of thought that open one after another
def dream_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;o=ramp(1.1-r/(5+9*g),[.1,.35,.6,.8],[3,4,5,6])
        for k in(0,1):R=29-7*f-k*9;o=over(o,ramp(ringi(r,abs(R),2.2),[.1,.5],[2+k,4+k])) if R>4 else o
        for k in range(4):q=k*1.57+f*.6;d=25-5*f;o=spark(o,x,y,d*np.cos(q),d*np.sin(q),3.6,7,6)
        return o
    t=f-4;u=(x-y)/2**.5;v=(x+y)/2**.5;o=np.zeros(x.shape,np.uint8)
    for k in range(3):
        c=8-13*((k+t/4)%3)-2;s=1-.24*((k+t/4)%3);e=np.hypot((u-c)*2.1,v);o=over(o,ramp(ringi(e,15*s,3.4*s),[.08,.45,.75],[[2,3,4],[3,4,5],[2,3,4]][k%3]))
    o=over(o,ramp(1.1-np.hypot(u-12,v)/8,[.1,.4,.7],[4,5,6]));return spark(o,x,y,-6+4*np.cos(t*1.57),8+4*np.sin(t*1.57),4,7,6)
def dream_b(f):
    x,y,r,a=grid(64,64,64);g=(f+1)/10;o=np.zeros(x.shape,np.uint8)
    for k,(c,w) in enumerate((([1,2,3],8),([2,3,4],6.5),([3,4,5],5),([8,9,9],3.6))):
        z=g*1.35-k*.17
        if 0<z<1.05:o=over(o,ramp(ringi(r*(1+.05*np.cos(8*a+k)),62*z**.8,w*(1.15-z*.75)),[.08,.4,.74],c))
    p=np.abs(np.cos(4*a))**9*(r<58*min(1,g*1.5))*(r>8)*(1.1-g);o=over(o,ramp(p,[.35,.62],[4,6]))
    if g<.75:o=over(o,ramp(1.1-r/(20*np.sin(np.pi*min(1,g*1.25))+1),[.1,.35,.6,.8],[3,4,5,6]))
    for k in range(6):
        q=np.pi+.16+k*.25;d=10+48*g-(k%3)*7
        if d>4:o=spark(o,x,y,d*np.cos(q),d*np.sin(q),5*(1.2-g)+.6,7,6)
    if g>.72:o[vn(x.shape,41,14)<(g-.72)/.31]=0
    o[r>63]=0;return o
# --- Void Current: a tear that drags the light in
def void_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;arm=np.cos(3*a+r*.36+f*1.5);I=(1.1-r/(12+18*g))*(.5+.6*arm);o=ramp(I,[.12,.3,.5,.7],[3,4,5,6]);o=over(o,np.where(r<2+6.5*g,8,0).astype(np.uint8));return over(o,np.where(r<1+5.5*g,1,0).astype(np.uint8))
    t=f-4;u=(x-y)/2**.5;v=(x+y)/2**.5;L=np.clip(-(u-6)/38,0,1);o=np.zeros(x.shape,np.uint8)
    for k in range(3):
        vv=(11*(1-L)+3)*np.sin(u*.21+t*1.57+k*2.09)*(1-.2*L);w=3.4*(1-L*.75);m=1-np.abs(v-vv)/w;m[(u>7)|(u<-33)]=0;o=over(o,ramp(m,[.05,.4,.7],[[2,3,4],[3,5,6],[7,8,6]][k]))
    h=np.hypot(u-9,v);q=np.arctan2(v,u-9);o=over(o,ramp(ringi(h,11.5+1.2*np.cos(5*q+t*1.57),3.2),[.05,.4,.75],[7,8,6]));return over(o,np.where(h<10,1,0).astype(np.uint8))
def void_b(f):
    x,y,r,a=grid(64,64,64);g=(f+1)/10;R=60*np.sin(np.pi*min(1,.18+g*.62))
    sw=np.cos(8*np.abs(np.abs(a)-np.pi/2-.4)+r*.26-f*1.2);I=(1.12-(r/R)**1.5)*(.45+.65*sw);I=np.where(r>R*(1+.08*np.cos(12*a+f)),0,I);o=ramp(I,[.08,.25,.45,.64,.82],[2,3,4,5,6])
    c=.42*R*(1-.6*max(0,g-.6)/.4);o=over(o,ramp(ringi(r,c,5),[.05,.4,.7],[7,8,6]));o=over(o,np.where(r<c-1.6,1,0).astype(np.uint8))
    for k in range(6):q=np.pi+.18+k*.25;d=66*(1-g)+10+k%2*8;o=spark(o,x,y,d*np.cos(q),d*np.sin(q),4.2,5,6)
    if g>.7:o[vn(x.shape,42,14)<(g-.7)/.33]=0
    return o
# --- Arc Orbit: a charged core with a ring that turns round it
def bolt(o,x,y,p,q,seed,w,c):
    R=np.random.RandomState(seed);P=[np.array(p,float)];n=5
    for i in range(1,n):b=np.array(p)+(np.array(q)-np.array(p))*i/n;d=np.array(q)-np.array(p);nn=np.array([-d[1],d[0]])/max(1,np.hypot(*d));P.append(b+nn*R.uniform(-4,4))
    P.append(np.array(q,float))
    for wd,ci in((w,c[0]),(w*.45,c[1])):
        for A,B in zip(P,P[1:]):
            d=B-A;L=max(1e-6,(d**2).sum());t=np.clip(((x-A[0])*d[0]+(y-A[1])*d[1])/L,0,1);o=over(o,np.where(np.hypot(x-A[0]-t*d[0],y-A[1]-t*d[1])<wd,ci,0).astype(np.uint8))
    return o
def orb(o,x,y,R):
    r=np.hypot(x,y);o=over(o,np.where(r<R+1,1,0).astype(np.uint8));l=(-x-y)/(R*1.4);return over(o,np.where(r<R,ramp(l+2,[0,1.3,1.8,2.5],[3,3,4,5]),0).astype(np.uint8))
def arc_a(f):
    x,y,r,a=grid();o=np.zeros(x.shape,np.uint8)
    if f<4:
        g=(f+1)/4
        for k in range(4):q=k*1.57+f*.5;o=bolt(o,x,y,((29-4*f)*np.cos(q),(29-4*f)*np.sin(q)),(3*np.cos(q),3*np.sin(q)),f*7+k,2,(7,9))
        o=orb(o,x,y,3+7*g);R=15+4*g;m=ringi(r,R,2.6);m[np.abs(np.sin(2*(a-f*.4)))<.5]=0;return over(o,ramp(m,[.05,.5],[10,11]))
    t=f-4;L=(x-y)/2**.5
    for k in range(3):o=bolt(o,x,y,(4,-4),(-24+k*7,10+k*7),60+t*5+k,2.1,(8,9))
    X,Y=x-6,y+6;R_=np.hypot(X,Y);A=np.arctan2(Y,X);m=ringi(R_,17,3.2);m[np.abs(np.sin(2*(A-t*.39)))<.42]=0;o=over(o,ramp(m,[.02,.3,.7],[1,10,11]));return orb(o,X,Y,9)
def arc_b(f):
    x,y,r,a=grid(64,64,64);g=(f+1)/10;o=np.zeros(x.shape,np.uint8)
    for k in range(5):
        q=np.pi+.1+k*.33;d=60*min(1,.45+g*.7)
        if (f+k)%3!=2:o=bolt(o,x,y,(6*np.cos(q),6*np.sin(q)),(d*np.cos(q),d*np.sin(q)),100+f*9+k,2.7*(1.2-g*.6),(8,9) if k%2 else (4,6))
    s=61*min(1,g*1.5);o=over(o,ramp(ringi(r*(1+.04*np.cos(16*a+f*2)),s,4.4*(1.15-g)),[.05,.4,.75],[7,8,9]))
    o=over(o,ramp(1.1-r/(25*np.sin(np.pi*min(1,g*1.15))+1),[.08,.3,.55,.8],[3,4,5,6]))
    if g>.7:o[vn(x.shape,43,14)<(g-.7)/.33]=0
    o[r>63]=0;return o
# --- Crest Flare: a crescent of fire
def flare_a(f):
    x,y,r,a=grid()
    if f<4:
        g=(f+1)/4;I=(1.12-r/(9+18*g))*(.7+.45*np.cos(3*a-r*.3+f*1.6));o=ramp(I,FT,FI)
        for k in range(5):q=k*1.257+f*.7;d=28-6*f;o=spark(o,x,y,d*np.cos(q),d*np.sin(q),3.4,4,6)
        return o
    t=f-4;u=(x-y)/2**.5;v=(x+y)/2**.5;R=np.hypot(u+10,v);A=np.arctan2(v,u+10);w=11*np.clip(np.cos(A*1.05),0,1)**.8*(1+.12*np.sin(A*9+t*1.57))
    I=1-np.abs(R-23+w*.35)/np.maximum(w*.75,.1);I[(np.cos(A)<.1)]=0;o=ramp(I,[.05,.22,.4,.58,.74,.9],[1,2,3,4,5,6])
    for k in range(6):s=(k*.17+t*.25)%1;o=spark(o,x,y,*(lambda U,V:((U+V)/2**.5,(V-U)/2**.5))(2-28*s,15*np.sin(k*2.4)),3*(1.2-s),4,6)
    return o
def flare_b(f):
    x,y,r,a=grid(64,64,64);g=(f+1)/10;R=61*g**.5;n=.18*np.cos(8*a-r*.12+f*.7)+.1*np.cos(20*a+f*.9);I=1.32-(r/R)*(1+n);hole=max(0,(g-.4)/.6)**.8*64;I=np.where(r<hole*(1+n),0,I)*(1-.28*g);o=ramp(I,FT,FI)
    pet=np.abs(np.cos(2*a))**5;o=over(o,ramp(np.where((r<R*(.3+.72*pet))&(r>hole),1-r/(R*(.3+.72*pet)+.01)+.12,0)*(1.05-g*.6),[.1,.3,.5],[4,5,7]))
    o[r>62.5]=0
    if g>.74:o[vn(x.shape,44,14)<(g-.74)/.29]=0
    for k in range(6):
        if g>.25:q=np.pi+.14+k*.25;d=14+k%3*8+48*(g-.25);o=spark(o,x,y,d*np.cos(q),d*np.sin(q),4.4*(1.25-g),4,6)
    return o
M=[('dream_pulse','dream',dream_a,8,dream_b,10),('void_current','void',void_a,8,void_b,10),('arc_orbit','arc',arc_a,8,arc_b,10),('crest_flare','flare',flare_a,8,flare_b,10)]
if __name__=='__main__':
    D='/home/claude/repo/graphics/battle_anims/multiverse/';W=Image.new('RGB',(18*106,4*108),(40,44,80));y=0
    for n,e,A,na,B,nb in M:
        P=[(0,248,0)]+PAL[e];P+=[(0,0,0)]*(16-len(P));fl=[v for c in P for v in c]
        for s,F_,k in(('charge',A,na),('burst',B,nb)):
            fr=[down(F_(i)) for i in range(k)];im=Image.fromarray(np.concatenate(fr),'P');im.putpalette(fl);im.save(D+f'{n}_{s}.png',bits=4)
            for i,q in enumerate(fr):
                if s=='burst':q=np.block([[q,q[:,::-1]],[q[::-1],q[::-1,::-1]]])
                m=Image.fromarray(((q>0)*255).astype(np.uint8)).resize((104,104),0);t=Image.fromarray(q,'P');t.putpalette(fl);W.paste(t.convert('RGB').resize((104,104),0),((i+(na if s=='burst' else 0))*106,y),m)
        y+=108
    W.save('/tmp/fr/fx5.png')
