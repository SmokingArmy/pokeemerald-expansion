"""LIVE ARENA: the ring of the Neon City arena, filling the screen; HP bars, warning signs, shadows, a shield"""
from scipy import ndimage as nd
src=open('/home/claude/repo/docs/build_scripts/pad/op_art.py').read()
exec(src[:src.index("S=[pic(")].replace("graphics/multiverse_opening/","graphics/live_arena/"))
sys.path.insert(0,'/home/claude/emu');from seams import *
a=np.array(view('NeonCity_Arena',7,6,14 if 0 else 16,14).convert('RGB'))
# the hall: map tile (x,y) starts at pixel ((x+1)*16,(y+1)*16)
def at(x,y,w,h):return a[y+16:y+16+h,x+16:x+16+w]
P=np.zeros((160,240,3),np.uint8);P[:]=(16,14,28)
crowd=at(4,17,80,20);wall=at(2,25,52,6)
G=(72,240,144);DG=(24,120,88)
for x in range(0,240,80):
    w=80;P[14:34,x:x+w]=crowd[:,:w]
P[34:37]=(72,72,92);P[34]=G;P[37:39]=(24,22,40)
# dark floor all around
dark=at(80,186,32,16)
for y in range(39,160):
    for x in range(240):P[y,x]=dark[(y-39)%16,x%32]
Y,X=np.mgrid[0:160,0:240]
def octo(x0,y0,x1,y1,c):return (X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1)&((X-x0)+(Y-y0)>=c)&((x1-X)+(Y-y0)>=c)&((X-x0)+(y1-Y)>=c)&((x1-X)+(y1-Y)>=c)
side=octo(8,46,231,134,26);top=octo(8,41,231,128,26);P[side]=(40,36,64);P[side&~nd.binary_erosion(side)]=(20,18,34)
fl=at(80,98,16,16)
for y,x in zip(*np.nonzero(top)):P[y,x]=fl[(y-41)%16,(x-8)%16]
e=top&~nd.binary_erosion(top,iterations=2);P[e]=DG;P[top&~nd.binary_erosion(top)]=G
inn=octo(18,50,221,119,22);l=inn&~nd.binary_erosion(inn);P[l]=(96,104,144)
# the ball in the middle
r=np.hypot((X-119.5),(Y-84.5)*1.15);P[(r<27)&(r>=22)]=G;P[(r<28)&(r>=27)|(r<22)&(r>=21)]=(24,28,48);P[(r<21)]=(56,60,88);m=(np.abs(Y-84.5)<1.5)&(r>=9)&(r<100)&((r<21)|(r>28));P[m]=G;P[(r<9)]=(24,28,48);P[r<7]=(216,224,240);P[r<3.6]=G
for x,y in((40,62),(198,62),(40,106),(198,106)):P[y:y+3,x:x+3]=(88,208,248)
P[:14]=(8,12,30);P[134:]=np.where((Y[134:]>=136)[...,None],np.array((8,12,30),np.uint8),P[134:])
im=pic(Image.fromarray(P),'ring',96,240,160);im.resize((960,640),0).save('/tmp/fr/d.png')
# props, 16 colours: 1 dark 2 white 3 green 4 yellow 5 red 6 cyan 7 deep blue 8 empty bar 9 shadow
C=[(0,0,0),(16,16,32),(248,248,248),(88,224,136),(248,208,56),(240,72,64),(88,216,248),(32,64,144),(56,56,80),(24,22,44)]+[(0,0,0)]*6
def out(z,n):
    i=Image.fromarray(z.astype(np.uint8),'P');i.putpalette([v for c in C for v in c]);i.save(OUT+n+'.png',bits=4)
z=np.zeros((13*8,32),int)
for k in range(13):
    y=k*8;z[y+1:y+6,3:29]=1;z[y+2:y+5,4:28]=8;c=3 if k>6 else 4 if k>3 else 5;z[y+2:y+5,4:4+k*2]=c
    if k:z[y+2,4:4+k*2]=2 if c==3 else c
out(z,'hp_bar')
z=np.zeros((16,16),int);z[1:15,5:11]=1;z[2:10,6:10]=5;z[2:9,6]=4;z[2:9,7]=4;z[11:14,6:10]=5;z[11:14,6:8]=4;out(z,'warning')
z=np.zeros((8,16),int);yy,xx=np.mgrid[0:8,0:16];z[((xx-7.5)/7)**2+((yy-3.5)/2.6)**2<1]=9;out(z,'shadow')
z=np.zeros((32,32),int);yy,xx=np.mgrid[0:32,0:32];r=np.hypot(xx-15.5,yy-15.5);z[(r<15.5)&(r>13)]=6;z[(r<14.6)&(r>13.6)]=2;z[(r<=13)&(r>11.5)&((xx+yy)%2==0)]=7;out(z,'shield')
open(OUT+'props.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in C))
