"""Battle backgrounds: Tidehaven Gym and Glimmer Cave"""
import sys;sys.path[:0]=['/home/claude/w/bg'];sys.argv=['x']
from arenas import *
import env
c8=lambda h:tuple(v//8*8 for v in C(h))
def plat(d,cx,cy,rx,ry,cols):
    O,side,rim,top,mid=cols;ell(d,cx,cy+5,rx,ry,O);ell(d,cx,cy+3,rx-1,ry-1,side);ell(d,cx,cy,rx,ry,O);ell(d,cx,cy,rx-1,ry-1,rim);ell(d,cx,cy,rx-4,ry-2,top);ell(d,cx,cy,rx-18,ry-5,mid);ell(d,cx,cy,rx-20,ry-6,top)
def tide():
    I=Image.new('RGB',(W,H),c8('285878'));d=ImageDraw.Draw(I);d.rectangle((0,0,W,3),fill=c8('183850'));d.rectangle((0,39,W,42),fill=c8('38a8b0'));d.line((0,39,W,39),fill=c8('70d8d0'));d.rectangle((0,43,W,46),fill=c8('184868'))
    r=np.random.RandomState(3)
    for bx in(0,256):
        for x0 in(8,72,136,200):
            x1=x0+48;X=bx+x0;d.rounded_rectangle((X-2,5,X+50,37),4,fill=c8('183850'));d.rounded_rectangle((X-1,6,X+49,36),3,fill=c8('88a8b8'))
            for y in range(8,35):d.line((X+1,y,X+47,y),fill=c8(('58c0e0','48a8d8','3890c8','3078b8','2868a8')[min(4,(y-8)//5)]))
            for q in(8,24,38):d.polygon([(X+q,8),(X+q+4,8),(X+q+1,24),(X+q-1,24)],fill=c8('70c8e8'))
            d.rectangle((X+1,32,X+47,34),fill=c8('d0b878'));rr=np.random.RandomState(x0)
            for k in range(5):
                q=X+4+rr.randint(0,40);h=rr.randint(5,13)
                for t in range(h):d.point((q+(t//2)%2,32-t),fill=c8('48b868'));d.point((q+1+(t//2)%2,32-t),fill=c8('186048'))
            for k in range(3):fx,fy=X+6+k*14+rr.randint(-2,3),12+rr.randint(0,14);c=[c8('f8a040'),c8('f8e060'),c8('f078a0')][(k+x0//8)%3];d.ellipse((fx,fy,fx+6,fy+3),fill=c);d.polygon([(fx+6,fy+1),(fx+8,fy-1),(fx+8,fy+4)],fill=c);d.point((fx+1,fy+1),fill=c8('183850'))
    a=np.array(I)                                          # the basin, waves get wider towards you
    for y in range(47,H):
        t=(y-47)/65;w=8+t*30
        for x in range(W):
            p=2*np.pi/256*round(256/ (w*2));v=np.sin(x*p+2.2*np.sin(y*.9))+np.sin((y-47)**.62*4.2+1.2*np.sin(x*2*np.pi/128+y*.13));k=0 if abs(v)<.09 else 1 if abs(v)<.3 else 2 if abs(v)<1.3 else 3
            a[y,x]=c8(('90d0f0','58a8e0','3888d0','3078c0')[k])
    a[47:49]=c8('205090');I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for bx in(0,256):
        for i in range(16):x=bx+i*16+8;ell(d,x,52,3,2,c8('b03038') if i%2 else c8('a8b8c8'));ell(d,x,51,2,1,c8('e85858') if i%2 else c8('f8f8f8'))
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):plat(d,cx,cy,rx,ry,[c8(q) for q in('184868','507c98','70d8d0','c8e0e8','38a8b0')])
    return np.array(I)
def cave():
    I=Image.new('RGB',(W,H),c8('181828'));d=ImageDraw.Draw(I);r=np.random.RandomState(6)
    x=np.arange(W)
    a=np.array(I)
    for base,amp,c1,c2,sd in((8,5,'202440','282c50',1),(18,7,'303860','384474',2)):   # rock behind rock
        s=np.random.RandomState(sd);f=sum(np.sin(x*2*np.pi/256*k+s.rand()*6)*amp/(1+k*.35) for k in(1,2,5,9))
        for i in x:
            y0=int(base+f[i]*.7);a[max(0,y0):56,i]=c8(c1);a[max(0,y0):max(0,y0)+2,i]=c8(c2)
            for y in range(max(0,y0)+2,56):
                if np.sin(i*2*np.pi/256*24+np.sin(y*.35)*1.3)>.72:a[y,i]=c8(c2)
    lawn=[c8('4c5480'),c8('545c8c'),c8('5c6898')]
    for y in range(54,H):
        for i in x:v=np.sin(i*2*np.pi/256*6+y*.7)+np.sin(i*2*np.pi/256*14-y*1.3);a[y,i]=lawn[0 if y<62 and v<1.2 else 2 if v>1.45 else 1 if v>-1.2 else 0]
    a[52:54]=c8('282c50');I=Image.fromarray(a);d=ImageDraw.Draw(I)
    def crystal(X,Y,h,w,hue):
        K,dk,md,lt=[c8(q) for q in hue]
        for cx in(X,X+256):
            for g,cc in((w+13,'34486c'),(w+7,'3c6488')):ell(d,cx,Y,g,max(2,g//4),c8(cc))
            for dx,hh in((-w,h*.55),(w,h*.65),(0,h)):
                q=w*.62;b=cx+dx;d.polygon([(b-q-1,Y+1),(b-q-1,Y-hh*.75),(b,Y-hh-1),(b+q+1,Y-hh*.75),(b+q+1,Y+1)],fill=K);d.polygon([(b-q,Y),(b-q,Y-hh*.74),(b,Y-hh),(b+q,Y-hh*.74),(b+q,Y)],fill=md);d.polygon([(b-q,Y),(b-q,Y-hh*.74),(b,Y-hh),(b,Y)],fill=lt);d.polygon([(b+q*.4,Y),(b+q*.4,Y-hh*.8),(b+q,Y-hh*.74),(b+q,Y)],fill=dk)
    B=('203060','3058c0','40a0f0','90f0f8');G_=('183850','208898','38c0c8','a0f8e8')
    for X,Y,h,w,hu in((14,55,26,5,B),(52,54,16,3,G_),(92,56,34,6,G_),(122,54,14,3,B),(150,54,18,4,B),(196,55,30,6,B),(228,54,17,4,G_)):crystal(X,Y,h,w,hu)
    for _ in range(26):i,y=r.randint(0,256),r.randint(3,46);[d.point((i+q,y),fill=c8('90f0f8')) for q in(0,256)]
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):plat(d,cx,cy,rx,ry,[c8(q) for q in('202440','384474','60c8e8','7080b0','5c6898')])
    return np.array(I)
if __name__=='__main__':
    save(tide(),'tide_gym');save(cave(),'glimmer_cave');X=Image.new('RGB',(1536,680))
    for i,n in enumerate(('tide_gym','glimmer_cave')):X.paste(Image.fromarray(env.rd(n)[:112]).resize((1536,336),0),(0,i*344))
    X.save('/tmp/fr/env.png')
