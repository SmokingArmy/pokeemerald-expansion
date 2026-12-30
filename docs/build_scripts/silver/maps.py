"""Third jump: a village on a lake in the rain, in the colours of the second handheld: four colours per 8x8 tile, two of them nearly white and nearly black"""
import sys,os;sys.path[:0]=['/home/claude/w/blue','/home/claude/w']
import gb
from gb import *
K='181018'
gb.RAMP.clear();gb.RAMP.update({k:C(v) for k,v in dict(ground='f8f8e8 e8d090 b08040 '+K,path='f8f0d0 e0c080 a87838 '+K,grass='c8f088 78c840 308030 '+K,tall='c8f078 58b838 206828 '+K,tree='a0e060 389838 185030 081810',pine='78c890 287858 104038 081018',water='f8f8f8 78a8f8 3858d8 101848',gate='f8c0a0 f05030 a01828 300818',roof='f8d8b8 e88840 a84820 '+K,roof2='d8e0f8 7888e0 3840a0 '+K,red='f8d0d0 f86060 b02038 '+K,wall='f8f8f0 e0d0c0 9888a0 '+K,wood='f8e0b0 d09850 805028 281008',stone='f8f8f8 b8b8c8 686880 '+K,cream='f8f8f8 f0e0b0 c0a068 '+K,flower='f8f8f8 f878a8 c02868 '+K,floor='f8f8f0 e8d8b0 b89868 '+K,steel='f8f8f8 98b0c8 485878 '+K,tower='f8f8f8 b8b8c8 686880 '+K).items()})
gb.RN[:]=list(gb.RAMP);RN=gb.RN
def noise(sd,W,H,s):
    from scipy import ndimage as nd
    n=nd.gaussian_filter(np.random.RandomState(sd).rand(H,W),s);return (n-n.min())/(n.max()-n.min())
PINE=mir('''.......3
......33
.....331
....3311
...33112
....3122
...33112
..331122
.3311222
...31122
..331112
.3311122
33111222
.3322222
...33322
.....322'''.split())
PINE2=mir('''..331112
.3311122
33111222
.3322223
..333332
.....322
.....322
....3332'''.split())
ROUND=mir('''.....333
...33001
..300011
.3000111
.3001111
30011121
30111112
31112111
31111112
31121122
.3112222
.3322222
..333222
....3333
.....322
....3332'''.split())
REED='''....3...3.......
...313.313...3..
...313.313..313.
...323.313..313.
....3..323..313.
....2...3...323.
.2..2...2.2..3..
..2.2.2.2.2..2..
..2.2.2.2.2.22..
..2222222222.2..'''.split()
LANT=mir('''......33
....3300
..330011
.3300112
33333333
..322222
..320033
..320333
..320033
..322222
.3333333
....3112
....3112
....3112
...33333
..311122
..333333'''.split())
STAR='''................
................
.....3333.......
...33000133.....
..3000011123....
..30001112223...
.3000111122223..
.3001111222223..
.3011112222233..
.3111222222323..
..32222233333...
...3333333......'''.split()
def torii(p,cx,y):
    """the great gate: two legs in the lake, two beams, a rope with paper and a bell. 7 blocks wide, 6 high"""
    X=cx*16-56;Y=y*16;W=112
    def bar(x,yy,w,h,r='gate'):
        p.rect(x,yy,w,h,1,r);p.sh[yy,x:x+w]=3;p.sh[yy+h-1,x:x+w]=3;p.sh[yy:yy+h,x]=3;p.sh[yy:yy+h,x+w-1]=3;p.sh[yy+1:yy+3,x+1:x+w-1]=0;p.sh[yy+h-3:yy+h-1,x+1:x+w-1]=2
    # legs
    for lx in(X+16,X+W-32):
        p.rect(lx,Y+22,16,74,1,'gate');p.sh[Y+22:Y+96,lx]=3;p.sh[Y+22:Y+96,lx+15]=3;p.sh[Y+22:Y+96,lx+1:lx+4]=0;p.sh[Y+22:Y+96,lx+10:lx+15]=2
        for q in(56,72):p.sh[Y+q,lx:lx+16]=3;p.sh[Y+q+1,lx+1:lx+15]=0
        p.rect(lx-4 if 0 else lx,Y+84,16,10,2,'stone');p.sh[Y+84,lx:lx+16]=3;p.sh[Y+85,lx+1:lx+15]=0;p.sh[Y+84:Y+94,lx]=3;p.sh[Y+84:Y+94,lx+15]=3;p.sh[Y+93,lx:lx+16]=3
    bar(X+8,Y+34,W-16,10);bar(X+W//2-6,Y+16,12,20)
    # the top beam turns up at its ends
    for i in range(W):
        d=abs(i-W/2+.5)/(W/2);u=int(round(7*max(0,d-.45)**1.6*3));yy=Y+8-u
        p.rp[yy:yy+13,X+i]=RN.index('gate');p.sh[yy:yy+13,X+i]=[3,2,2,3,0,1,1,1,1,2,2,3,3]
    # rope and paper
    p.rect(X+32,Y+46,W-64,4,1,'cream');p.sh[Y+46,X+32:X+W-32]=3;p.sh[Y+49,X+32:X+W-32]=3
    for i in range(X+33,X+W-33,4):p.sh[Y+47:Y+49,i]=2
    for i in range(X+38,X+W-40,12):p.px(i,Y+50,['3003','3003','.3003','..3003','..3003','...33'][0:1]+['3003..','.3003.','..3003','..3003','...33.'],'cream')
    # name plate
    p.frame(X+W//2-8,Y+19,16,14,3,1,'cream');p.px(X+W//2-5,Y+22,['.3.3333.3.','3333.3.333','.3.3333.3.','.3..33..3.','3.3.33.3.3'],'cream')
def hut(p,x,y,w,h,ramp,door,thatch=False):
    X,Y=x*16,y*16;Wp,Hp=w*16,h*16;rh=Hp-22
    p.frame(X+3,Y+rh-2,Wp-6,Hp-rh+2,3,0,'wall')
    for i in range(X+3,X+Wp-3,16):p.sh[Y+rh:Y+Hp-1,i]=3                      # posts
    p.sh[Y+Hp-6:Y+Hp-1,X+4:X+Wp-4]=1
    # a roof with a ridge and eaves that turn up
    for j in range(rh):
        ins=max(0,int(10-j*.55)) if j<18 else 0
        for i in range(ins,Wp-ins):
            v=(2 if (j%6==5) else 1);
            if (i+(j//6%2)*5)%10==0 and j%6<5:v=2
            if j<6:v=0 if j<3 else 1
            p.sh[Y+j,X+i]=v;p.rp[Y+j,X+i]=RN.index(ramp)
        p.sh[Y+j,X+ins]=3;p.sh[Y+j,X+Wp-1-ins]=3
    ins=10;p.sh[Y,X+ins:X+Wp-ins]=3;p.sh[Y+6,X+6:X+Wp-6]=3;p.sh[Y+rh-1,X:X+Wp]=3;p.sh[Y+rh-3:Y+rh-1,X+1:X+Wp-1]=2;p.sh[Y+rh:Y+rh+2,X+4:X+Wp-4]=2
    dx,dy=door;q,yy=dx*16,dy*16
    for i in range(x,x+w):
        if i==dx:continue
        a=i*16;p.frame(a+3,yy-1,10,10,3,0,'cream');p.sh[yy-1:yy+9,a+7]=3;p.sh[yy+3,a+3:a+13]=3
    p.frame(q+1,yy-3,14,19,3,2,'wood');p.sh[yy-2:yy+15,q+7:q+9]=3
    for j in range(yy,yy+13,4):p.sh[j,q+2:q+14]=1
    p.solid(x,y,w,h);p.free(dx,dy);p.beh[dx,dy]='MB_NON_ANIMATED_DOOR'
def shape():
    W,H=40,44;yy,xx=np.mgrid[0:H,0:W];n=noise(4,W,H,2.2)
    lake=((xx-19.5)/14.6)**2+((yy-13)/10.2)**2+(n-.5)*.55<1
    lake&=(xx>3)&(xx<36)&(yy>2);from scipy import ndimage as nd
    lake=nd.binary_opening(lake,np.ones((3,3)));l,k=nd.label(lake);s=np.bincount(l.ravel());s[0]=0;lake=nd.binary_fill_holes(l==s.argmax());return lake
def ripple(p,x,y,f,k):
    """what the rain does to the lake; k: one of 4 blocks, f: 8 pictures"""
    X,Y=x*16,y*16;p.rect(X,Y,16,16,1,'water')
    for (cx,cy,t0) in((4,4,0),(12,11,4),(11,3,2),(3,12,6)):
        t=(f+t0+k*3)%8
        if t==0:p.sh[Y+cy-1:Y+cy+1,X+cx]=0
        elif t<4:
            for a in range(24):
                u=int(round(cx+np.cos(a*.2618)*t*1.25));v=int(round(cy+np.sin(a*.2618)*t*.7));
                if 0<=u<16 and 0<=v<16:p.sh[Y+v,X+u]=0 if t<3 and v<=cy else 2
    for i in range(0,16,5):p.sh[Y+(7*i+k*5+3)%16,X+(i+k*3)%16]=2
def calmw(p,x,y,f,k):
    X,Y=x*16,y*16;p.rect(X,Y,16,16,1,'water')
    for j,(a,b) in enumerate(((3,2),(11,7),(6,12))):
        t=(f+j*3+k*2)%8;L=(3,5,6,5,3,0,0,0)[t]
        for i in range(L):p.sh[Y+b,X+(a+i-L//2)%16]=0
        for i in range(max(0,L-2)):p.sh[Y+b+1,X+(a+i-L//2+1)%16]=2
def town(f=0,gate=True,calm=False):
    lake=shape();H,W=lake.shape;p=Pic(W,H,0,'grass');n=noise(9,W,H,1.6)
    for y in range(H):
        for x in range(W):
            for i in range(4):p.px(x*16+i%2*8,y*16+i//2*8,TUFT if (i+x+y)%2 else ['........']*8,'grass')
    path=set()
    def road(x0,y0,x1,y1):path.update((x,y) for x in range(x0,x1+1) for y in range(y0,y1+1))
    road(19,24,20,41);road(6,31,33,32);road(8,29,8,31);road(30,28,30,31);road(12,33,12,37);road(27,33,27,37);road(8,37,31,38)
    path-={(x,y) for x,y in path if lake[y,x]}
    for x,y in path:p.rect(x*16,y*16,16,16,1,'path');p.px(x*16,y*16,['................','...0............','................','..........2.....','................','................','.....2..........','................','................','............0...','................','.2..............','................','.......0........'],'path')
    for x,y in path:
        for dx,dy in((-1,0),(1,0),(0,-1),(0,1)):
            if (x+dx,y+dy) in path:continue
            X,Y=x*16,y*16
            if dy==-1:p.sh[Y,X:X+16]=2;p.sh[Y+1,X:X+16]=0
            if dy==1:p.sh[Y+15,X:X+16]=2
            if dx==-1:p.sh[Y:Y+16,X]=2
            if dx==1:p.sh[Y:Y+16,X+15]=2
        for dx,dy in((-1,-1),(1,-1),(-1,1),(1,1)):
            if (x+dx,y) not in path and (x,y+dy) not in path:
                X=x*16+(0 if dx<0 else 12);Y=y*16+(0 if dy<0 else 12)
                for j in range(4):
                    for i in range(4):
                        a=i if dx<0 else 3-i;b=j if dy<0 else 3-j
                        if a+b<3:p.rp[Y+j,X+i]=RN.index('grass');p.sh[Y+j,X+i]=0
                        elif a+b==3:p.sh[Y+j,X+i]=2
    # the lake and its shore
    cells={(x,y) for y in range(H) for x in range(W) if lake[y,x]};INS={}
    for x,y in cells:
        k=(x%2)+(y%2)*2;in_=all((x+dx,y+dy) in cells for dx in(-1,0,1) for dy in(-1,0,1));(ripple if in_ and not calm else calmw)(p,x,y,f,k);p.beh[x,y]='MB_OCEAN_WATER';X,Y=x*16,y*16;nb=[(x+dx,y+dy) in cells for dx,dy in((0,-1),(0,1),(-1,0),(1,0))]
        if all(nb) and all((x+dx,y+dy) in cells for dx in(-1,1) for dy in(-1,1)):INS[x,y]=(x%2,y%2)
        if not nb[0]:p.rect(X,Y,16,7,1,'ground');p.sh[Y,X:X+16]=3;p.sh[Y+1:Y+3,X:X+16]=0;p.sh[Y+5,X:X+16]=2;p.sh[Y+6,X:X+16]=3;p.rect(X,Y+7,16,1,0,'water') if 0 else None
        if not nb[1]:p.sh[Y+14,X:X+16]=0;p.sh[Y+15,X:X+16]=3
        y0=Y if nb[0] else Y+7
        if not nb[2]:p.rect(X,y0,8,Y+16-y0,1,'ground');p.sh[Y:Y+16,X]=3;p.sh[y0:Y+16,X+1:X+3]=0;p.sh[y0:Y+16,X+5]=2;p.sh[y0:Y+16,X+6:X+8]=3;p.sh[y0:Y+16,X+7]=2
        if not nb[3]:p.rect(X+8,y0,8,Y+16-y0,1,'ground');p.sh[Y:Y+16,X+15]=3;p.sh[y0:Y+16,X+13:X+15]=0;p.sh[y0:Y+16,X+10]=2;p.sh[y0:Y+16,X+8:X+10]=3
        if not nb[1] and not(nb[2] and nb[3]):p.sh[Y+15,X:X+16]=3
    # tall grass on the shore, flowers in the village
    for y in range(H):
        for x in range(W):
            if (x,y) in cells or (x,y) in path:continue
            near=any((x+dx,y+dy) in cells for dx in(-2,-1,0,1,2) for dy in(-2,-1,0,1,2))
            if near and n[y,x]>.56 and y<25:
                for i in range(4):p.px(x*16+i%2*8,y*16+i//2*8,BLADES,'tall');
                p.beh[x,y]='MB_TALL_GRASS'
    T=lambda x,y,a=PINE,r='pine':p.bl(x,y,a,r,True)
    from scipy import ndimage as nd
    d=nd.distance_transform_edt(~lake)
    for y in range(H):
        for x in range(W):
            if (x,y) in cells or (x,y) in path:continue
            e=min(x,W-1-x);b=(y<25 and d[y,x]>3.6) or e<2 or y<1 or (y>=H-2 and not 18<=x<=21) or (e<3 and n[y,x]>.5) or (y>=H-3 and n[y,x]>.55 and not 17<=x<=22)
            if b:T(x,y,PINE if (x*7+y*13)%5 else ROUND,'pine' if (x*7+y*13)%5 else 'tree')
    for x,y in((5,27),(4,34),(15,27),(16,29),(24,29),(25,29),(33,26),(35,34),(34,35),(15,35),(24,35),(5,40),(16,40),(23,40),(33,39)):
        if (x,y) not in path:T(x,y,ROUND,'tree')
    hut(p,6,25,5,4,'red',(8,28));hut(p,28,25,5,3,'roof2',(30,27));hut(p,6,34,5,4,'roof',(8,37));hut(p,29,34,5,4,'roof2',(31,37))
    for x in range(8,13):path.add((x,38))
    p.px(6*16+27,25*16+22,['.33333333333333.','3000000000000003','3033330003333003','3030030003000003','3033330003000003','3030000003000003','3030000003333003','3000000000000003','.33333333333333.'],'cream')
    # the pier goes out to the middle, right through the gate
    P_=[(x,y) for y in range(12,26) for x in(19,20) if lake[y,x] or lake[y+1 if y<43 else y,x]]
    for x,y in P_:
        X,Y=x*16,y*16;p.rect(X,Y,16,16,1,'wood')
        for j in range(0,16,4):p.sh[Y+j+3,X:X+16]=3;p.sh[Y+j,X:X+16]=0
        if x==19:p.sh[Y:Y+16,X]=3;p.sh[Y:Y+16,X+1]=2
        else:p.sh[Y:Y+16,X+15]=3;p.sh[Y:Y+16,X+14]=2
        p.sol.discard((x,y));p.beh[x,y]='MB_NORMAL';INS.pop((x,y),None)
    for x in(18,21):
        for y in(13,16,19):
            if lake[y,x]:p.px(x*16+(8 if x==18 else 0),y*16,['.3333333'[::1] if 0 else '33333333','30012223','30012223','33333333','31122223','31122223','31122223','.333333.'],'wood')
    if gate:torii(p,20,15)
    for lx in(17,22):p.solid(lx,20) if 0 else None
    for lx in(17,18,21,22):p.solid(lx,20)
    for y in(27,30):
        for x in(17,22):
            if (x,y) not in path:p.bl(x,y-1+1,LANT[1:],'stone',True)
    for x in range(18,22):p.bl(x,42,FENCE,'wood',True) if x<=21 else None
    for x,y in((10,34),(11,35),(28,33),(33,33),(14,30),(26,33),(17,34),(22,34),(17,35),(22,35),(13,29),(5,30)):
        if (x,y) not in p.sol and (x,y) not in path:
            for i in range(2):p.px(x*16+i*8,y*16+i*8,FLOWER[f//4%2],'flower')
    p.bl(17,32+1,SIGN,'wood',True)
    for (x,y) in((5,8),(33,19),(7,18),(31,6)):
        for dx in range(3):
            q=(x+dx,y)
            if q in cells and q in INS:p.px(q[0]*16,y*16+3,REED,'tall');INS.pop(q)
    for y in range(H):
        for x in range(W):
            if x in(18,19,20,21) and y==43:T(x,y)
    p.cells=cells;p.path=path;p.INS=INS;return p
def rain(a):return np.uint8(np.clip(np.array(a).astype(float)*(.70,.76,.92),0,248)//8*8)
if __name__=='__main__':
    p=town();q=town(3,calm=True);print(len(p.INS));a=Image.fromarray(rain(p.color()));b=Image.fromarray(np.uint8(q.color()));w=Image.new('RGB',(1290,704));w.paste(a,(0,0));w.paste(b,(645,0));w.save('/tmp/fr/c.png')
