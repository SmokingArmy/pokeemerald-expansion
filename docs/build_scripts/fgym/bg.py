"""Battle background and leader pictures of the Emberline Gym"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w'];sys.argv=['x']
from arenas import *
import env,colorsys
c8=lambda h:tuple(v//8*8 for v in C(h));TX=np.arange(W)*2*np.pi/256
def forge():
    I=Image.new('RGB',(W,H),c8('4c2c30'));d=ImageDraw.Draw(I)
    for y in range(0,46,6):
        d.line((0,y,W,y),fill=c8('301c24'))
        for x in range((y//6%2)*8,W,16):d.line((x,y,x,y+5),fill=c8('301c24'));d.line((x+1,y+1,x+9,y+1),fill=c8('6c4440'))
    for y in(3,):d.rectangle((0,y,W,y+4),fill=c8('302028'));d.rectangle((0,y+1,W,y+3),fill=c8('8880a0'));d.line((0,y+1,W,y+1),fill=c8('c8c0d0'))
    for bx in(-256,0,256):
        for X in(10,74,138,202):d.rectangle((bx+X,1,bx+X+6,9),fill=c8('302028'));d.rectangle((bx+X+1,2,bx+X+5,8),fill=c8('706478'));d.line((bx+X+1,2,bx+X+1,8),fill=c8('c8c0d0'))
        for cx,w,h in((40,17,28),(120,24,33),(216,17,28)):
            cx+=bx;y0=46-h;d.ellipse((cx-w-5,y0-6,cx+w+5,y0+w),fill=c8('302028'));d.rectangle((cx-w-5,y0+8,cx+w+5,46),fill=c8('302028'));d.ellipse((cx-w-3,y0-4,cx+w+3,y0+w),fill=c8('a85838'));d.rectangle((cx-w-3,y0+9,cx+w+3,46),fill=c8('a85838'))
            for q in range(y0+12,46,6):d.line((cx-w-3,q,cx-w,q),fill=c8('5c3838'));d.line((cx+w,q,cx+w+3,q),fill=c8('5c3838'))
            d.ellipse((cx-w,y0,cx+w,y0+w),fill=c8('301018'));d.rectangle((cx-w,y0+9,cx+w,46),fill=c8('301018'))
            for s,c in((1.,'982018'),(.8,'d04820'),(.58,'f08828'),(.34,'f8c850')):
                hh=(h-7)*s;d.polygon([(cx-w*s,46)]+[(cx-w*s+2*w*s*k/8,46-hh*(.55+.45*np.sin(np.pi*k/8))*(1 if k%2 else .62)) for k in range(1,8)]+[(cx+w*s,46)],fill=c8(c))
            for q in range(-w+4,w,8):d.rectangle((cx+q,37,cx+q+1,46),fill=c8('302028'))
            d.line((cx-w,37,cx+w,37),fill=c8('302028'))
    d.rectangle((0,45,W,47),fill=c8('706478'));d.line((0,45,W,45),fill=c8('c8c0d0'));d.rectangle((0,48,W,49),fill=c8('302028'))
    a=np.array(I);LV=[c8(q) for q in('982018','c03818','e06828','f09838')]
    for y in range(50,H):                                     # the lake of lava, waves wider towards you
        t=(y-50)/62
        for x in range(W):
            v=np.sin(TX[x]*round(9-5*t)+2.0*np.sin(y*.75))+np.sin((y-50)**.62*4.0+1.2*np.sin(TX[x]*2+y*.12));a[y,x]=LV[3] if v>1.55 else LV[2] if v>.35 else LV[1] if v>-1.45 else LV[0]
    I=Image.fromarray(a);d=ImageDraw.Draw(I);K,sd,md,tp,lt=[c8(q) for q in('302028','5c5060','706478','9088a0','b0a8c0')]
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):
        ell(d,cx,cy+8,rx+2,ry,c8('f8c850'));ell(d,cx,cy+6,rx,ry,K);ell(d,cx,cy+4,rx-1,ry-1,sd);ell(d,cx,cy,rx,ry,K);ell(d,cx,cy,rx-1,ry-1,c8('f0b030'));ell(d,cx,cy,rx-5,ry-2,K);ell(d,cx,cy,rx-6,ry-3,tp);ell(d,cx,cy,rx-18,ry-5,md);ell(d,cx,cy,rx-20,ry-6,tp)
        A=np.array(I)
        for y in range(max(0,cy-ry),min(H,cy+ry+1)):          # hazard stripes on the rim
            for x in range(max(0,cx-rx),cx+rx+1):
                if tuple(A[y,x])==c8('f0b030') and ((x+y)//5)%2:A[y,x]=K
        I=Image.fromarray(A);d=ImageDraw.Draw(I)
    return np.array(I)
def smith(c):                                                 # green cloth turns to a dark apron, blond hair to embers
    r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
    if s>.25 and .2<h<.45:h,s,l=.06,.42,l*.72
    elif s>.35 and .1<h<.15:h,l,s=.035,l*.78,1.
    return [int(v*255) for v in colorsys.hls_to_rgb(h,l,s)]
def recolour(src,dst,f):
    i=Image.open(src);p=np.array(i.getpalette()[:48]).reshape(-1,3);n=p.copy()
    for k in range(1,16):n[k]=f(p[k])
    j=i.copy();j.putpalette([int(v)//8*8 for v in n.ravel()]);j.save(dst);return j
if __name__=='__main__':
    save(forge(),'ember_gym');R='/home/claude/repo/graphics/';P=R+'object_events/pics/people/'
    a=recolour(R+'trainers/front_pics/leader_lt_surge_frlg.png',R+'trainers/front_pics/ember_leader.png',smith);b=recolour(P+'lt_surge.png',P+'multiverse_test/ember_leader.png',smith);print(a.size,b.size,a.mode,b.mode)
    if b.width!=288:                                          # walking pictures come as nine frames of 32 x 32
        q=np.array(b);n=b.width//16;o=np.zeros((32,288),np.uint8)
        for f in range(9):s=q[:,(f%n)*16:(f%n)*16+16] if q.shape[0]==32 else q[:32];o[:,f*32+8:f*32+24]=s
        c=Image.fromarray(o,'P');c.putpalette(b.getpalette());c.save(P+'multiverse_test/ember_leader.png',bits=4);b=c
    open(R+'object_events/palettes/ember_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(b.getpalette()[k*3:k*3+3]) for k in range(16)))
    X=Image.new('RGB',(1200,600),(120,170,130));X.paste(Image.fromarray(env.rd('ember_gym')[:112,:240]).resize((720,336),0),(0,0))
    for i,x,z in((a,730,5),(b,0,4)):i.info['transparency']=0;q=i.convert('RGBA');q=q.resize((q.width*z,q.height*z),0);X.paste(q,(x,345 if x==0 else 0),q)
    X.save('/tmp/fr/env.png')
