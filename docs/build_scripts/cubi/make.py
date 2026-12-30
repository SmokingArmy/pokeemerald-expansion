import sys;sys.path.insert(0,'/home/claude/w/cubi')
from back import *
import os,colorsys,wave
G='/home/claude/repo/graphics/pokemon/'
GREEN=(120,176,120)
def shiny(c):                                        # obsidian body, silver plates, emerald crystals (amber on Cubiverse)
    r,g,b=[v/255 for v in c];h,s,v=colorsys.rgb_to_hsv(r,g,b);h*=360
    if s<.15 and v>.85:return tuple(c)
    if 18<=h<60 and s>.3:                            # gold -> silver
        k=[v*.9,v*.95,v*1.0];return tuple(int(min(1,q)*255) for q in k)
    if h<18 and s>.3 and v<.6:return (72,80,96)
    if 290<h<345:                                    # magenta -> emerald
        q=colorsys.hsv_to_rgb(152/360,min(1,s*1.05),v*.95);return tuple(int(x*255) for x in q)
    if 160<h<215 and s>.3:                           # cyan -> amber
        q=colorsys.hsv_to_rgb((24 if v<.9 else 44)/360,.85 if v<.9 else .55,1);return tuple(int(x*255) for x in q)
    q=colorsys.hsv_to_rgb(215/360,s*.6,min(1,v**1.35*.82+.03));return tuple(int(x*255) for x in q)
def wpal(p,path):open(path,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
def save(a,p,path,bits=4):
    i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([int(v) for c in p for v in c]);i.save(path,bits=bits,transparency=None) if 0 else i.save(path,bits=bits)
def shift(a,m,dx,dy,o):
    ys,xs=np.where(m)
    for y,x in zip(ys,xs):
        if 0<=y+dy<64 and 0<=x+dx<64:o[y+dy,x+dx]=a[y,x]
def second(a,n,lift=2):                               # float: body rises, the cubes ride opposite ways
    s,k=comps(a>0);cnt=np.bincount(s.ravel());big=cnt[1:].argmax()+1;o=np.zeros_like(a);c=[(np.where(s==i)[1].mean(),np.where(s==i)[0].mean(),i) for i in range(1,k+1) if i!=big]
    top=np.where(s==big)[0].min();shift(a,s==big,0,-min(lift,top),o);cx=np.where(s==big)[1].mean()
    for q,(x,y,i) in enumerate(sorted(c,key=lambda t:(t[1],t[0]))):
        up=(q+(q//2))%2==0;m=s==i;d=-2 if up else 2
        d=max(d,-np.where(m)[0].min());d=min(d,63-np.where(m)[0].max());shift(a,m,0,int(d),o)
    return o
def nearest(a,p,q):                                   # indexes of a (palette p) into palette q
    t=[0]+[int(((np.array(q)[1:]-np.array(p[i],float))**2*np.array([2,4,3])).sum(1).argmin())+1 for i in range(1,16)];return np.array(t)[a]
if __name__=='__main__':
    ip=[tuple(map(int,l.split())) for l in open('/home/claude/repo/graphics/pokemon/icon_palettes/pal6.pal').read().split('\n')[3:19]]
    for n in SP:
        d=G+n.lower();os.makedirs(d,exist_ok=True);a,b,pal,C=back(n);p=[GREEN]+[tuple(int(v) for v in c) for c in pal[1:]]
        save(np.concatenate([a,second(a,n)]),p,d+'/anim_front.png');save(b,p,d+'/back.png');wpal(p,d+'/normal.pal');wpal([GREEN]+[shiny(c) for c in p[1:]],d+'/shiny.pal')
        # walking sheet: down 0/1, up 0/1, left 0/1. Cubilume comes from the locked v1.03 file, untouched
        if n=='Cubilume':i=Image.open('/tmp/cubi/Cubilume_Float_V1/overworld.png');w=np.array(i);wp=np.array(i.getpalette()[:48]).reshape(16,3)
        else:
            fr=[];cols=None
            for dr in('down','up','left'):
                for f in('00','02'):
                    fr.append(np.array(Image.open(f'{S}{n}/Animation/{dr}/frames/{f}.png').convert('RGBA')))
            w4=np.concatenate(fr,1);u=np.unique(w4[w4[...,3]>0][:,:3],axis=0);print(n,'walking colours',len(u));assert len(u)<=15
            u=u[np.argsort(u.sum(1))];w=np.zeros(w4.shape[:2],int)
            for k,c in enumerate(u):w[(w4[...,:3]==c).all(2)&(w4[...,3]>0)]=k+1
            wp=np.zeros((16,3),int);wp[1:1+len(u)]=u
        wp=[GREEN]+[tuple(int(v) for v in c) for c in wp[1:]];save(w,wp,d+'/overworld.png');wpal(wp,d+'/overworld_normal.pal');wpal([GREEN]+[shiny(c) for c in wp[1:]],d+'/overworld_shiny.pal')
        i=Image.open(S+n+'/Party_Icons/icon.png');q=np.array(i);qp=np.array(i.getpalette()[:48]).reshape(16,3);
        if n=='Cubiverse':                            # needs blue crystals and pink eyes together: standard icon palette 0
            i0=[tuple(map(int,l.split())) for l in open('/home/claude/repo/graphics/pokemon/icon_palettes/pal0.pal').read().split('\n')[3:19]]
            def role(c):
                r,g,b=c
                if max(c)<75:return 15
                if g>r+25 and b>150:return 3 if r>150 else 12
                if r>200 and b>200:return 3 if g>200 else 10
                if r>g+60 and b>120 and r>150:return 10
                if r>b+40:return 7 if r>210 and g>150 and g<200 else 5 if r<215 else 11 if g>200 else 7
                return 9 if b>95 else 15
            t=np.array([0]+[role(tuple(int(v) for v in c)) for c in qp[1:]]);print([tuple(c) for c in qp.tolist()],t);save(t[q],i0,d+'/icon.png')
        else:save(nearest(q,qp,ip),ip,d+'/icon.png')
        f=np.zeros((16,16),np.uint8);r={'Cubilume':[(5,3,11,9),(2,11,4,13),(12,11,14,13)],'Cubivault':[(5,4,11,10),(1,2,3,4),(13,2,15,4),(1,11,3,13),(13,11,15,13)],'Cubiverse':[(5,5,11,11),(7,1,9,4),(1,2,3,4),(13,2,15,4),(1,7,3,9),(13,7,15,9),(2,12,4,14),(12,12,14,14)]}[n]
        for x0,y0,x1,y1 in r:f[y0:y1+1,x0:x1+1]=1
        Image.fromarray(f*0+f,'P');z=Image.new('P',(16,16));z.putpalette([255,255,255,0,0,0]);z.putdata([int(v) for v in f.ravel()]);z.save(d+'/footprint.png',bits=1)
    # cries: existing machine-like cries with the tone changed
    R_='/home/claude/repo/sound/direct_sound_samples/cries/'
    def rd(m):w=wave.open(R_+m+'.wav');return (np.frombuffer(w.readframes(w.getnframes()),np.uint8).astype(float)-128)/128,w.getframerate()
    for n,(m1,m2,sp,rg,gl) in dict(cubilume=('carbink','beldum',1.5,520,.35),cubivault=('carbink','metang',1.12,360,.3),cubiverse=('carbink','metagross',.86,240,.35)).items():
        a,ra=rd(m1);b,rb=rd(m2);N=int(min(len(a)/ra/sp,len(b)/rb/sp*1.1)*13379);t=np.arange(N)/13379
        g=lambda s,r,k:np.interp(t*r*k,np.arange(len(s)),s,right=0)
        x=.6*g(a,ra,sp)+.5*g(b,rb,sp);x=x*(1-gl)+gl*x*np.sin(2*np.pi*rg*t*(1+.25*t/t[-1]));env=np.minimum(1,np.minimum(t/.01,(t[-1]-t)/.12));x*=env;x=x/np.abs(x).max()*.92
        w=wave.open(R_+n+'.wav','wb');w.setparams((1,1,13379,0,'NONE',''));w.writeframes((x*127+128).round().astype(np.uint8).tobytes());w.close();print(n,'cry',round(t[-1],2),'s')
