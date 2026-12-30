"""Battle background and leader pictures of the Observatory"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w','/home/claude/w/fgym'];sys.argv=['x']
from arenas import *
import env,colorsys,importlib.util
c8=lambda h:tuple(v//8*8 for v in C(h))
def dome():
    I=Image.new('RGB',(W,H),c8('303868'));d=ImageDraw.Draw(I);K=c8('101020');G=[c8(q) for q in('fff0a8','f0c048','b87828','684018')];S=[c8(q) for q in('9098c0','6870a0','485088','303868','202448')]
    rs=np.random.RandomState(3)
    for bx in(-256,0,256):
        d.rectangle((bx,0,bx+255,47),fill=S[2])
        for y in range(0,47,9):
            d.line((bx,y,bx+255,y),fill=S[3])
            for x in range((y//9%2)*8,256,16):d.line((bx+x,y,bx+x,y+8),fill=S[3])
        for cx,w,top in((64,46,-22),(192,46,-22)):            # tall arches open to the night
            cx+=bx;d.ellipse((cx-w-4,top-4,cx+w+4,top+2*w+4),fill=K);d.rectangle((cx-w-4,top+w,cx+w+4,46),fill=K);d.ellipse((cx-w-3,top-3,cx+w+3,top+2*w+3),fill=G[1]);d.rectangle((cx-w-3,top+w,cx+w+3,46),fill=G[1]);d.rectangle((cx+w+1,top+w,cx+w+3,46),fill=G[2])
            d.rectangle((cx-w,0,cx+w,46),fill=c8('101030'));d.rectangle((cx-w,16,cx+w,46),fill=c8('181848'));d.rectangle((cx-w,30,cx+w,46),fill=c8('283068'));d.rectangle((cx-w,40,cx+w,46),fill=c8('384888'))
        st=np.random.RandomState(8)
        for _ in range(60):
            x,y=st.randint(20,236),st.randint(1,36)
            if min(abs(x-64),abs(x-192))<43:d.point((bx+x,y),fill=[S[0],G[0],c8('f8f8f8')][st.randint(3)])
        d.ellipse((bx+176,5,bx+192,21),fill=G[0]);d.ellipse((bx+182,3,bx+196,17),fill=c8('101030'))
        P=[(36,10),(50,18),(64,12),(78,22),(92,14)]
        d.line([(bx+x,y) for x,y in P],fill=S[1])
        for x,y in P:d.rectangle((bx+x-1,y-1,bx+x+1,y+1),fill=G[0])
        x=bx+128;d.polygon([(x-9,46),(x-3,28),(x+3,28),(x+9,46)],fill=K);d.polygon([(x-7,46),(x-2,29),(x+2,29),(x+7,46)],fill=S[1])                               # telescope between them
        d.polygon([(x-22,38),(x-26,31),(x+20,4),(x+27,16)],fill=K);d.polygon([(x-21,36),(x-24,32),(x+19,6),(x+25,15)],fill=S[1]);d.polygon([(x-24,32),(x-23,33),(x+22,10),(x+19,6)],fill=S[0]);d.polygon([(x+14,9),(x+19,6),(x+25,15),(x+20,19)],fill=G[1]);d.ellipse((x-4,24,x+4,32),fill=K);d.ellipse((x-3,25,x+3,31),fill=G[1])
    d.rectangle((0,44,W,49),fill=K);d.rectangle((0,45,W,47),fill=G[1]);d.line((0,45,W,45),fill=G[0]);d.line((0,48,W,48),fill=G[2])
    a=np.array(I)
    for y in range(50,H):a[y]=c8('283060') if y<62 else c8('303868') if y<86 else c8('384078')
    I=Image.fromarray(a);d=ImageDraw.Draw(I);y=54.;s_=5.
    while y<H:d.line((0,int(y),W,int(y)),fill=c8('202850'));d.line((0,int(y)+1,W,int(y)+1),fill=c8('485088'));y+=s_;s_*=1.45
    for bx in(0,256):
        for k in range(-9,10):
            if k%2==0:d.line((bx+128+k*13,50,bx+128+k*13*3,H),fill=c8('202850')) if abs(k)<9 else 0
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):         # round star maps
        ell(d,cx,cy+5,rx,ry,K);ell(d,cx,cy+3,rx-1,ry-1,G[2]);ell(d,cx,cy,rx,ry,K);ell(d,cx,cy,rx-1,ry-1,G[1]);ell(d,cx,cy,rx-4,ry-2,K);ell(d,cx,cy,rx-5,ry-3,c8('384888'));ell(d,cx,cy,rx-18,ry-5,G[2]);ell(d,cx,cy,rx-20,ry-6,c8('283068'))
        q=[(cx+(rx-12)*np.cos(t),cy+(ry-4)*np.sin(t)) for t in np.arange(8)*np.pi/4+.3]
        for x,y in q:d.rectangle((int(x)-1,int(y),int(x)+1,int(y)),fill=G[0])
    return np.array(I)
def night(c):                                              # purple gown to midnight blue, blond hair to silver
    r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
    if s>.12 and .68<h<.95:h,s=.64,min(.55,s*1.5)
    elif s>.3 and .09<h<.18:h,s,l=.62,.18,min(.95,l*1.1)
    return [int(v*255) for v in colorsys.hls_to_rgb(h,l,s)]
def recolour(src,dst,f):
    i=Image.open(src);p=np.array(i.getpalette()[:48]).reshape(-1,3);n=p.copy()
    for k in range(1,16):n[k]=f(p[k])
    print([tuple(v) for v in p]);j=i.copy();j.putpalette([int(v)//8*8 for v in n.ravel()]);j.save(dst);return j
if __name__=='__main__':
    save(dome(),'star_gym');R='/home/claude/repo/graphics/';P=R+'object_events/pics/people/'
    import glob;g=glob.glob(P+'**/glacia.png',recursive=True)[0]
    a=recolour(R+'trainers/front_pics/elite_four_glacia.png',R+'trainers/front_pics/star_leader.png',night);b=recolour(g,P+'multiverse_test/star_leader.png',lambda c:{(41,41,49):[24,40,88],(82,82,99):[40,72,144],(123,123,148):[72,112,192]}.get(tuple(int(v) for v in c)) or night(c));print(a.size,b.size)
    if b.width!=288:
        q=np.array(b);n=b.width//16;o=np.zeros((32,288),np.uint8)
        for f in range(9):o[:,f*32+8:f*32+24]=q[:,(f%n)*16:(f%n)*16+16]
        c=Image.fromarray(o,'P');c.putpalette(b.getpalette());c.save(P+'multiverse_test/star_leader.png',bits=4);b=c
    open(R+'object_events/palettes/star_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(b.getpalette()[k*3:k*3+3]) for k in range(16)))
    X=Image.new('RGB',(1200,600),(120,170,130));X.paste(Image.fromarray(env.rd('star_gym')[:112,:240]).resize((720,336),0),(0,0))
    for i,x,z in((a,730,5),(b,0,4)):i.info['transparency']=0;q=i.convert('RGBA');q=q.resize((q.width*z,q.height*z),0);X.paste(q,(x,345 if x==0 else 0),q)
    X.save('/tmp/fr/z.png')
