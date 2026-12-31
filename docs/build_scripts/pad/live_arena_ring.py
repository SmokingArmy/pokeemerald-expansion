"""LIVE ARENA ring, second version: Nexus floor, cyan and magenta light edges that run, a crowd that moves, a scoreboard.
Colours 1-96 are the picture; 112.. are lights the game turns (src/live_arena.c: LIGHT_*)."""
from scipy import ndimage as nd
import sys
sys.argv=sys.argv[:1]
exec(open('/home/claude/repo/docs/build_scripts/pad/live_arena_art.py').read().split('# dark floor all around')[0])
Y,X=np.mgrid[0:160,0:240]
C0,M0=np.array((72,224,248)),np.array((240,80,224))
L=np.zeros((160,240),int)      # 0 or a light colour number (112 and up)
EDGE,BOARD,STICK=112,136,152   # 24 edge lights, 8 board bars, 6 sticks
P[:]=(12,12,26)
# the hall floor
dark=at(80,186,32,16).astype(float)
for y in range(39,160):
    for x in range(240):P[y,x]=(dark[(y-39)%16,x%32]*np.array((.62,.6,.86))).astype(np.uint8)
def octo(x0,y0,x1,y1,c):return (X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1)&((X-x0)+(Y-y0)>=c)&((x1-X)+(Y-y0)>=c)&((X-x0)+(y1-Y)>=c)&((x1-X)+(y1-Y)>=c)
side=octo(8,46,231,134,26);top=octo(8,41,231,128,26);P[side]=(34,30,62);P[side&~nd.binary_erosion(side)]=(16,14,30)
P[side&~top&(((X+Y*2)//3)%7==0)]=(48,42,84)
fl=at(80,98,16,16).astype(float)
r=np.hypot((X-119.5)/1.5,(Y-84.5))
for y,x in zip(*np.nonzero(top)):
    k=.74+.16*max(0,1-r[y,x]/62);k=np.floor(k*16)/16;P[y,x]=np.clip(fl[(y-41)%16,(x-8)%16]*k*np.array((.92,.92,1.08)),0,255)
# shade along the front and the inner line
inn=octo(18,50,221,119,22);l=inn&~nd.binary_erosion(inn);P[l]=(P[l]*.62+np.array((40,60,130))*.5).astype(np.uint8)
# the Nexus sign in the middle: two hexagons and the N, lying on the floor
def hexa(R):
    dx=np.abs(X-119.5)/1.28;dy=np.abs(Y-84.5)*1.18;return (dy<=R*.866)&(dx*.866+dy*.5<=R*.866)
h=hexa(29)&~hexa(26);u=((X-88)/64).clip(0,1)[...,None];col=(C0*(1-u)+M0*u)
P[hexa(31)&~hexa(29)]=(20,20,44);P[hexa(26)]=(28,30,62);P[hexa(26)&(((X//2+Y//2)%2)==0)]=(32,36,72);P[h]=(col*.82)[h].astype(np.uint8);h2=hexa(22)&~hexa(21);P[h2]=(64,72,136)
N=((np.abs(X-108)<3)|(np.abs(X-131)<3)|(np.abs((X-108)-(Y-75)*23/19)<4))&(Y>=75)&(Y<=94)&(X>=106)&(X<=133)
P[nd.binary_dilation(N)]=(16,18,40);P[N]=(col*.55+110)[N].clip(0,255).astype(np.uint8)
# lines to both sides
for s in(-1,1):
    for k,(a0,b0) in enumerate(((36,44),(48,78))):
        m=(np.abs(Y-84.5)<1)&((X-119.5)*s>=a0+4)&((X-119.5)*s<b0+8);P[m]=((C0 if s<0 else M0)*.7).astype(np.uint8)
for x,y,c in((40,62,C0),(198,62,M0),(40,106,C0),(198,106,M0)):P[y-1:y+4,x-1:x+4]=(20,20,44);P[y:y+3,x:x+3]=c
# running lights: numbered along the edge from the back middle to both sides
e=top&~nd.binary_erosion(top);e2=top&~nd.binary_erosion(top,iterations=2)&~e
ang=np.arctan2((Y-84.5)*2.2,X-119.5)
for m,off in((e,0),(e2,12)):
    for y,x in zip(*np.nonzero(m)):
        right=x>=120;t=int((ang[y,x]+np.pi)/(2*np.pi)*96)%6;L[y,x]=EDGE+off+(6 if right else 0)+t
# the crowd: two pictures, every other one of them up a little
def crowdpic(f):
    q=np.zeros((25,240,3),np.uint8);q[:]=(12,12,26)
    for x in range(0,240,80):q[5:25,x:x+80]=crowd[:,:80]
    o=q.copy()
    if f:
        for x in range(240):
            if (x//20)%2:o[2:,x]=q[:-2,x];o[:5,x]=q[:5,x]*0+np.array((12,12,26))
    return o[5:]
glow=lambda a:(a.astype(int).max(-1)>200)&(np.ptp(a.astype(int),axis=-1)>70)
def band(f):
    Q=P.copy();K=L.copy();c=crowdpic(f);Q[14:34]=c
    for y,x in zip(*np.nonzero(glow(c))):K[14+y,x]=STICK+(x//9)%6
    # scoreboard hanging in front of them
    b=(X>=92)&(X<148)&(Y>=14)&(Y<33);Q[b]=(18,20,44);Q[b&~nd.binary_erosion(b)]=(96,104,152);i=(X>=94)&(X<146)&(Y>=16)&(Y<31);Q[i]=(8,10,26)
    K[14:33,92:148]=0
    for k in range(17):
        x0=95+k*3;hh=(5,9,7,12,6,10,13,8,11,13,9,6,12,8,10,7,5)[k];mm=(X>=x0)&(X<x0+2)&(Y<30)&(Y>=30-hh)&((Y%2)==0);K[mm]=BOARD+(np.where(mm)[0]*0+min(7,0))+np.clip((29-np.where(mm)[0])//2,0,7)
    Q[34]=(70,74,110);Q[35:37]=(44,42,76);Q[37:39]=(16,14,30)
    for x in range(240):K[34,x]=EDGE+(0 if x<120 else 6)+(abs(x-120)//8)%6
    Q[:14]=(8,12,30);Q[134:]=np.where((Y[134:]>=136)[...,None],np.array((8,12,30),np.uint8),Q[134:]);return Q,K
A,KA=band(0);B,KB=band(1)
both=Image.fromarray(np.concatenate([A,B[:40]]));q=both.quantize(96,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=0);p=q.getpalette()[:288];idx=np.array(q).astype(int)+16
K=np.concatenate([KA,KB[:40]]);idx[K>0]=K[K>0]+0
PAL=[(0,0,0)]*16+[tuple(p[i*3:i*3+3]) for i in range(96)]+[(0,0,0)]*(160-112)
for k in range(6):
    a=(1,.8,.6,.48,.4,.48)[k]
    PAL[EDGE+k]=tuple(int(v*a) for v in C0);PAL[EDGE+6+k]=tuple(int(v*a) for v in M0);PAL[EDGE+12+k]=tuple(int(v*a*.5) for v in C0);PAL[EDGE+18+k]=tuple(int(v*a*.5) for v in M0)
    PAL[STICK+k]=((88,216,248),(248,96,200),(88,216,248),(248,200,72),(248,96,200),(248,200,72))[k]
for k in range(8):PAL[BOARD+k]=tuple(int(v) for v in C0*(1-k/7)+M0*(k/7))
U={bytes(64):0};TT=[np.zeros((8,8),np.uint8)]
def tile(t):
    for f,v in((0,t),(1,t[:,::-1]),(2,t[::-1]),(3,t[::-1,::-1])):
        if v.tobytes() in U:return U[v.tobytes()]|f<<10
    U[t.tobytes()]=len(TT);TT.append(t);return len(TT)-1
MP=np.zeros((32,32),np.uint16);al=np.pad(idx[:160],((0,0),(0,16)),'edge')
al[:,248:]=al[:,:1]
for y in range(20):
    for x in range(32):MP[y,x]=tile(al[y*8:y*8+8,x*8:x*8+8].astype(np.uint8))
for y in range(1,5):
    for x in range(30):MP[y+20,x]=tile(idx[160+y*8:168+y*8,x*8:x*8+8].astype(np.uint8))   # rows 21-24: the crowd, other picture
    MP[y+20,30:]=MP[y+20,29]
O='/home/claude/repo/graphics/live_arena/'
np.array(TT).tofile(O+'ring_tiles.bin');MP.astype('<u2').tofile(O+'ring_map.bin')
open(O+'ring.pal','w',newline='').write('JASC-PAL\r\n0100\r\n%d\r\n'%(len(PAL)-16)+''.join('%d %d %d\r\n'%c for c in PAL[16:]));print(len(TT),'tiles')
pa=np.array(PAL,np.uint8);W=Image.fromarray(pa[idx[:160]]);V=Image.fromarray(pa[idx[160:200]]);Z=Image.new('RGB',(240,200));Z.paste(W,(0,0));Z.paste(V,(0,160));Z.resize((1200,1000),0).save('/tmp/fr/d.png')

# small signs, in the colours of the props: 1 dark 2 white 3 green 4 yellow 5 red 6 cyan 7 deep blue
C=[tuple(map(int,l.split())) for l in open(O+'props.pal').read().replace('\r','').split('\n')[3:19]]
C[10],C[11],C[12]=(200,104,248),(248,152,48),(120,200,248)
open(O+'props.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in C))
def out(z,n):
    i=Image.fromarray(np.array(z).astype(np.uint8),'P');i.putpalette([v for c in C for v in c]);i.save(O+n+'.png',bits=4)
G9={'0':'0110 1001 1001 1001 1001 0110','1':'0010 0110 0010 0010 0010 0111','2':'0110 1001 0010 0100 1000 1111','3':'1110 0001 0110 0001 1001 0110','4':'0010 0110 1010 1111 0010 0010','5':'1111 1000 1110 0001 1001 0110','6':'0110 1000 1110 1001 1001 0110','7':'1111 0001 0010 0010 0100 0100','8':'0110 1001 0110 1001 1001 0110','9':'0110 1001 1001 0111 0001 0110'}
z=np.zeros((80,8),int)
for d,g in G9.items():
    m=np.zeros((8,8),bool)
    for y,l in enumerate(g.split()):
        for x,c in enumerate(l):m[y+1,x+1]=c=='1'
    q=z[int(d)*8:int(d)*8+8];q[nd.binary_dilation(m,np.ones((3,3)))]=1;q[m]=2
out(z,'digits')
S={ # burn poison paralysis sleep freeze weak confused strong
0:(11,'00010000 00110000 01110100 01111100 11111100 11001100 01111000 00000000'),1:(10,'00100000 00100000 01110000 11111000 11011000 11111000 01110000 00000000'),2:(4,'00111000 01110000 11111000 00110000 01100000 11000000 10000000 00000000'),3:(6,'11110000 00100000 01001110 11110010 00000100 00001000 00011110 00000000'),
4:(12,'10101000 01110000 11011000 01110000 10101000 00000000 00000000 00000000'),5:(7,'00100000 00100000 00100000 11111000 01110000 00100000 00000000 00000000'),6:(4,'01110000 10001000 00001000 00110000 00100000 00000000 00100000 00000000'),7:(5,'00100000 01110000 11111000 00100000 01110000 11111000 00000000 00000000')}
z=np.zeros((64,8),int)
for k,(c,g) in S.items():
    m=np.array([[v=='1' for v in l] for l in g.split()]);q=z[k*8:k*8+8];q[nd.binary_dilation(m,np.ones((3,3)))]=1;q[m]=c
out(z,'signs')
w=np.zeros((32,16),int);a=np.array(Image.open(O+'warning.png'));w[:16]=a[:16]
g='0011111111110000 0111111111111000 0111111111111000 0111111111111000 0111111111111000 0011111111110000 0011111111110000 0001111111100000 0000111111000000 0000011110000000'
m=np.zeros((16,16),bool)
for y,l in enumerate(g.split()):m[y+3]=[v=='1' for v in l]
m=np.roll(m,1,1);q=w[16:];q[nd.binary_dilation(m)]=1;q[m]=6;q[m&(X[:16,:16]>7)]=7;q[nd.binary_erosion(m,iterations=2)&(X[:16,:16]<=7)]=2
out(w,'warning')
Z=Image.new('RGB',(400,640))
for n,x in(('digits',0),('signs',80),('warning',200)):
    i=Image.open(O+n+'.png').convert('RGB');Z.paste(i.resize((i.width*8,i.height*8),0),(x,0))
Z.save('/tmp/fr/sg.png')
C[13]=(168,176,204)
open(O+'props.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in C))
z=np.zeros((48,8),int);yy,xx=np.mgrid[0:8,0:8];d=np.hypot(xx-3.5,yy-3.5)
for k,R in enumerate((2.6,1.9,1.1)):
    for j,(a,b) in enumerate(((2,6),(4,5))):q=z[(j*3+k)*8:(j*3+k)*8+8];q[d<R]=b;q[d<R-.9]=a
out(z,'spark')
