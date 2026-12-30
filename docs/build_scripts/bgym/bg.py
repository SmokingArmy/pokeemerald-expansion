"""Battle background and leader pictures of the Willowmere Gym"""
import sys;sys.path[:0]=['/home/claude/w/bg'];sys.argv=['x']
from arenas import *
import env,colorsys,shutil
c8=lambda h:tuple(v//8*8 for v in C(h))
def plat(d,cx,cy,rx,ry,cols):
    O,side,rim,top,mid=cols;ell(d,cx,cy+5,rx,ry,O);ell(d,cx,cy+3,rx-1,ry-1,side);ell(d,cx,cy,rx,ry,O);ell(d,cx,cy,rx-1,ry-1,rim);ell(d,cx,cy,rx-4,ry-2,top);ell(d,cx,cy,rx-18,ry-5,mid);ell(d,cx,cy,rx-20,ry-6,top)
def bloom():
    I=Image.new('RGB',(W,H),c8('90d0f0'));d=ImageDraw.Draw(I)
    for y in range(0,44):d.line((0,y,W,y),fill=c8(('90d0f0','a8dcf4','c0e8f8','d8f4f8')[min(3,y//10)]))
    r=np.random.RandomState(4);L=[(x,r.randint(9,21),r.randint(2),r.rand(),r.randint(0,9),r.randint(3)) for x in range(-6,256,11)]
    for bx in(-256,0,256):
        for x,h,g,p,q,c in L:
            X=bx+x;d.ellipse((X-3,44-h,X+16,44+h),fill=(c8('48a858'),c8('287840'))[g]);d.ellipse((X+1,46-h,X+8,51-h),fill=c8('78d068'))
            if p<.7:d.rectangle((X+q,48-h,X+q+2,50-h),fill=(c8('e84840'),c8('f0c030'),c8('4880e8'))[c])
    for bx in(0,256):
        for x in range(0,256,32):
            X=bx+x;d.rectangle((X-1,0,X+1,46),fill=c8('f8f8f0'));d.line((X+2,0,X+2,46),fill=c8('88b8b8'))
            for k in(0,1,2):d.line((X+12+k,18,X+20+k,5),fill=c8('f8f8f0'))
    for y in(0,21):d.rectangle((0,y,W,y+2),fill=c8('f8f8f0'));d.line((0,y+3,W,y+3),fill=c8('88b8b8'))
    d.rectangle((0,44,W,46),fill=c8('d89860'));d.rectangle((0,47,W,51),fill=c8('986038'));d.line((0,49,W,49),fill=c8('784828'));d.line((0,52,W,52),fill=c8('583820'))
    a=np.array(I)                                          # clay tiles running towards you
    for y in range(53,H):
        t=(y-53)/59.;row=int((t**.7)*7)
        for x in range(W):
            u=int((x-256)/(16+t*16*0)+1000)
            a[y,x]=c8('e8c090') if (u+row)%2 else c8('d8a878')
        if y>53 and row!=int((((y-1)-53)/59.)**.7*7):a[y]=c8('b88058')
    a[53:55]=c8('b88058');I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for bx in(0,256):
        for x,c in((10,'e84840'),(40,'f0c030'),(118,'4880e8'),(146,'e84840'),(226,'f0c030'),(248,'4880e8')):   # pots along the wall
            X=bx+x;d.polygon([(X-6,50),(X+6,50),(X+4,60),(X-4,60)],fill=c8('583820'));d.polygon([(X-5,51),(X+5,51),(X+3,59),(X-3,59)],fill=c8('b87848'));d.line((X-5,51,X+5,51),fill=c8('d89860'))
            for q,h in((-6,40),(-3,36),(0,34),(3,36),(6,40)):d.line((X,50,X+q,h),fill=c8('287840'),width=2);d.point((X+q,h),fill=c8('78d068'))
            for q,h in((-4,40),(2,36),(5,42)):d.rectangle((X+q-1,h-1,X+q+2,h+2),fill=c8(c))
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):plat(d,cx,cy,rx,ry,[c8(q) for q in('185830','287840','78d068','48a858','287840')])
    return np.array(I)
def recolour(src,dst,f):
    i=Image.open(src);p=np.array(i.getpalette()[:48]).reshape(-1,3);n=p.copy()
    for k in range(1,16):n[k]=f(p[k])
    j=i.copy();j.putpalette([int(v)//8*8 for v in n.ravel()]);j.save(dst);return j
def warm(c):                                            # red cloth turns marigold, blue turns leaf green
    r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
    if s>.25 and (h<.035 or h>.93) and l<.85:h=.105;l=min(.8,l*.95);s=max(s,.95)
    elif s>.12 and .48<h<.76:h=.37;s=min(1,s*1.1)
    return [int(v*255) for v in colorsys.hls_to_rgb(h,l,s)]
def cap(c):
    r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
    if s>.12 and .3<h<.5:h=.105;s=.9;l=min(.8,l*1.35)
    elif s>.12 and .5<=h<.78:h=.37
    return [int(v*255) for v in colorsys.hls_to_rgb(h,l,s)]
if __name__=='__main__':
    save(bloom(),'bloom_gym');R='/home/claude/repo/graphics/';X=Image.new('RGB',(1536,560),(120,170,130));X.paste(Image.fromarray(env.rd('bloom_gym')[:112]).resize((1536,336),0),(0,0))
    a=recolour(R+'trainers/front_pics/pokemon_breeder_f.png',R+'trainers/front_pics/bloom_leader.png',warm);import glob;s=glob.glob(R+'object_events/pics/people/**/picnicker.png',recursive=True)[0];t=glob.glob(R+'object_events/pics/people/**/tide_leader.png',recursive=True)[0].replace('tide_leader','bloom_leader');b=recolour(s,t,cap);open(R+'object_events/palettes/bloom_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(b.getpalette()[k*3:k*3+3]) for k in range(16)));print(s,t)
    for i,x,z in((a,0,3),(b,210,3)):i.info['transparency']=0;q=i.convert('RGBA');q=q.crop((0,0,min(288,q.width),64 if q.height>=64 else q.height)).resize((min(288,q.width)*z,min(64,q.height)*z),0);X.paste(q,(x,345),q)
    X.save('/tmp/fr/env.png')
