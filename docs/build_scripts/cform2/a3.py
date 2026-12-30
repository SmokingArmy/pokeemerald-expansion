from draw import *
# ---------- FIZLI / ARCORE: the metal is gone; blades of light circle a cracked black star
P=['0c0c1c','242844','485078','8890b8','d8dcf0','060412','f8f8f8','982010','f06820','f8c850','0c5890','2098e0','90e0f8','000000','000000']
def arc(c,a,b,k=3):                     # a crooked spark between two points
    import random;random.seed(k);x0,y0=a;x1,y1=b;n=3;L=[a]
    nx,ny=-(y1-y0),(x1-x0);l=math.hypot(nx,ny) or 1
    for i in range(1,n):t=i/n;o=(1.6 if i%2 else -1.6);L.append((round(x0+(x1-x0)*t+nx/l*o),round(y0+(y1-y0)*t+ny/l*o)))
    L.append(b);i=Image.new('L',(64,64));ImageDraw.Draw(i).line(L,fill=1);m=np.array(i)>0;o=np.zeros((64,64),int);o[m]=10;c.lay(o,8)
def body(c,x,y,r):
    m=(xx-x)**2+(yy-y)**2<=r*r+1;o=np.zeros((64,64),int);h=np.hypot(xx-x+r*.42,yy-y+r*.5)/r;o[m]=2;o[m&(h<1.12)]=3;o[m&(h<.62)]=4;o[m&(h<.3)]=5;o[m&(h>1.5)]=1;c.lay(o,1)
def face(c,x,y,w=1):
    for sx in(-1,1):
        X=x+sx*4-(1 if sx<0 else 0) if w==1 else x+sx*5-(1 if sx<0 else 0)
        for j,r in enumerate(('.66.','69a6','6976','69a6','.66.') if w==1 else ('.666.','699a6','69a76','699a6','.666.')):
            for i,v in enumerate(r):
                if v!='.':c.z[y+j,X-1+i]=int(v,16)
# FIZLI
c=C('fizli',{i:0 for i in range(1,13)})
for ang,x,y in((-90,32,25),(180,13,46),(0,50,46),(90,32,63)):
    arc(c,(32+round(8*math.cos(math.radians(ang))),46+round(8*math.sin(math.radians(ang)))),(x-round(4*math.cos(math.radians(ang))),y-round(4*math.sin(math.radians(ang)))),ang)
for ang,x,y in((-90,32,25),(180,13,46),(0,51,46),(90,32,62)):cres(c,x,y,ang,11,5,56,hot=7)
body(c,32,46,7);face(c,32,45)
c.crack([(35,39),(34,41),(36,43),(35,44)],9,[(34,41)]);c.crack([(27,51),(29,50),(31,52)],9,[(29,50)]);c.crack([(38,49),(36,50)],8)
save('fizli',c,P)
# ARCORE: six blades turning into a spiral
c=C('arcore',{i:0 for i in range(1,13)})
pt=lambda a,r,ry=.93:(round(32+r*math.cos(math.radians(a))),round(37+r*ry*math.sin(math.radians(a))))
for a in(-90,-30,30,90,150,210):arc(c,pt(a,10),pt(a,19),a)
for a in(-90,-30,30,90,150,210):x,y=pt(a,25.5);cres(c,x,y,a,17,6.4,42,twist=4,hot=7)
body(c,32,37,10);face(c,32,35,2)
c.crack([(37,27),(35,30),(38,32),(36,34)],9,[(35,30)]);c.crack([(24,41),(27,43),(29,42),(31,45)],9,[(27,43)]);c.crack([(42,38),(40,41),(38,42)],9);c.crack([(34,46),(35,43)],8)
save('arcore',c,P)
if __name__=='__main__':
    import a2;show([R[k] for k in('loomi','synarel','fizli','arcore')],'/tmp/fr/a1.png',13,2)
