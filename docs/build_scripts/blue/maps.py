from gb import *
import sys
def town(f=0):
    p=Pic(26,23,0,'ground')
    rng=np.random.RandomState(3)
    # meadow: light tufts, paths stay bare
    path=set()
    def road(x0,y0,x1,y1):path.update((x,y) for x in range(x0,x1+1) for y in range(y0,y1+1))
    road(0,10,23,11);road(6,7,7,20);road(18,9,19,16);road(8,16,18,17);road(12,12,13,16);road(4,18,7,18)
    for y in range(23):
        for x in range(26):
            if (x,y) in path:
                p.px(x*16,y*16,['........']*3+['...1....']+['........']*7+['...........1....'],'ground')
            else:
                p.rp[y*16:y*16+16,x*16:x*16+16]=RN.index('grass')
                for i in range(4):p.px(x*16+i%2*8,y*16+i//2*8,TUFT if (i+x+y)%2 else ['........']*8,'grass')
    # soft corners where the meadow meets the road
    for (x,y) in path:
        for dx,dy in((-1,-1),(1,-1),(-1,1),(1,1)):
            if (x+dx,y) not in path and (x,y+dy) not in path and 0<=x+dx<26 and 0<=y+dy<23:
                X=x*16+(0 if dx<0 else 11);Y=y*16+(0 if dy<0 else 11)
                for j in range(5):
                    for i in range(5):
                        a=i if dx<0 else 4-i;b=j if dy<0 else 4-j
                        if a+b<4:p.rp[Y+j,X+i]=RN.index('grass');p.sh[Y+j,X+i]=1 if a+b==3 else 0
    T=lambda x,y:p.bl(x,y,TREE,'tree',True)
    for x in range(26):
        if x not in range(16,23):T(x,0)
        if x<14 or x>21:T(x,22)
    for y in range(1,22):
        if y not in(10,11):T(0,y)
        if y<17:T(25,y)
    for x,y in((1,1),(2,1),(1,2),(12,1),(13,1),(12,2),(24,1),(24,2),(1,20),(2,21),(1,21),(3,21),(10,21),(11,21),(9,21),(1,13),(1,14),(24,13),(24,14),(1,8),(1,7),(13,3),(10,1),(11,1),(10,20),(24,3),(8,21),(2,20)):T(x,y)
    tower(p,16,2,7,7,19)
    house(p,3,4,5,4,'red',(6,7),2,(3*16+8,5*16+13,'PC'))
    house(p,9,5,4,3,'roof2',(10,7),2)
    house(p,2,13,4,3,'roof',(4,15),2)
    p.beh.pop((4,15));p.beh[4,15]='MB_NON_ANIMATED_DOOR'
    # a road from that door
    for x in range(14,24):
        if x not in(18,19):p.bl(x,12,FENCE,'wood',True) if x in(20,21,22,23) else None
    for x in(9,10,11):p.bl(x,18,FENCE,'wood',True)
    W_={(x,y) for x in range(14,26) for y in range(18,23)}-{(14,18),(15,18),(14,19),(20,18)}
    W_|={(24,17),(25,17)}
    water(p,W_,f)
    for x,y in((8,10),(8,8),(20,10)):p.bl(x,y,SIGN,'wood',True) if (x,y)!=(8,10) else None
    p.bl(16,10,SIGN,'wood',True);p.free(20,10);
    # flower beds
    for x,y in((2,17),(3,17),(2,18),(9,9),(10,9),(11,9),(22,13),(23,13),(22,14),(15,13),(15,14),(16,13),(9,13),(10,13),(9,14),(10,14),(9,19),(11,20)):
        for i in range(2):p.px(x*16+i*8,y*16+i*8,FLOWER[f//2%2],'flower')
    for x,y in((21,15),(22,15),(23,15),(22,16),(23,16),(20,14),(21,14),(16,15),(15,15),(8,14),(8,13),(11,14),(3,9),(4,9),(5,9)):
        for i in range(4):p.px(x*16+i%2*8,y*16+i//2*8,BLADES,'grass')
    # grave stones by the tower
    for x,y in((14,3),(14,5),(14,7)):p.bl(x,y,GRAVE,'stone',True)
    p.free(20,8)
    return p,W_
def room(w,h,wall='wall',floor='floor',wh=2,style=0):
    p=Pic(w,h,0,floor)
    for y in range(h*2):
        for x in range(w*2):
            X,Y=x*8,y*8
            if style==0:p.sh[Y+7,X:X+8]=1;p.sh[Y:Y+8,X+7]=1          # small tiles
            elif style==1:                                             # boards
                p.sh[Y+7,X:X+8]=1;p.sh[Y:Y+8,X+(3 if y%2 else 7)]=1 if (x+y//2)%2 else 0
            else:                                                      # tower stone
                if (x//2+y//2)%2:p.rect(X,Y,8,8,1);p.sh[Y+y%2*7,X:X+8]=1
                p.sh[Y+7,X:X+8]=1 if y%2 else p.sh[Y+7,X:X+8]
    p.rect(0,0,w*16,wh*16,1,wall)
    for j in range(0,wh*16,8):
        p.sh[j+7,:]=2
        for i in range((j//8%2)*8,w*16,16):p.sh[j:j+8,i]=2
    p.sh[0:3,:]=3;p.sh[3,:]=0;p.sh[wh*16-2,:]=3;p.sh[wh*16-1,:]=2;p.sh[wh*16-8:wh*16-2,:]=0;p.sh[wh*16-8,:]=3
    p.solid(0,0,w,wh);return p
def mat(p,x,y,n=2):
    for i in range(n):
        p.rect((x+i)*16,y*16+2,16,12,2,'red');p.sh[y*16+4:y*16+12,(x+i)*16:(x+i)*16+16]=1;p.sh[y*16+2,(x+i)*16:(x+i)*16+16]=3;p.sh[y*16+13,(x+i)*16:(x+i)*16+16]=3;p.beh[x+i,y]='MB_SOUTH_ARROW_WARP'
    p.sh[y*16+2:y*16+14,x*16]=3;p.sh[y*16+2:y*16+14,(x+n)*16-1]=3
def box(p,x,y,w,h,ramp='wood',top=6,c=1):    # table, counter, shelf seen from the front
    X,Y,A,B=x*16,y*16,w*16,h*16;p.frame(X,Y+2,A,B-2,3,2,ramp);p.rect(X+1,Y+3,A-2,B-2-top-3,c);p.sh[Y+3,X+1:X+A-1]=0;p.sh[Y+B-top-1,X:X+A]=3
    for i in range(X+8,X+A-1,16):p.sh[Y+B-top+1:Y+B-2,i]=3
    p.solid(x,y,w,h)
def shelf(p,x,y,w=1):
    for i in range(w):
        X,Y=(x+i)*16,y*16;p.frame(X,Y,16,32,3,1,'wood')
        for k in range(3):
            Yk=Y+3+k*9;p.rect(X+2,Yk,12,7,3)
            for q in range(4):p.rect(X+3+q*3,Yk+1+(q*k+i)%2,2,6-(q*k+i)%2,(q+k+i)%2,('red','water','grass','cream')[(q+k)%4])
        p.solid(x+i,y,1,2)
def picture(p,x,y):p.frame(x*16+2,y*16+5,12,14,3,0,'cream');p.px(x*16+4,y*16+8,['..33....','.3113...','311113.3','31111333'],'grass')
def window(p,x,y):p.frame(x*16+1,y*16+4,14,17,3,0,'water');p.sh[y*16+4:y*16+21,x*16+7:x*16+9]=3;p.sh[y*16+11:y*16+13,x*16+1:x*16+15]=3;p.sh[y*16+6:y*16+8,x*16+3:x*16+6]=1
def center():
    p=room(14,9,'wall','floor',2,0)
    box(p,4,2,6,2,'red',9)
    # the machine
    p.frame(4*16+2,1*16+2,28,30,3,1,'stone');p.frame(4*16+5,1*16+6,22,12,3,0)
    for i in range(3):
        for k in range(2):p.px(4*16+5+2+i*7,1*16+18+k*6+2,['.33.','3113','.33.'],'red')
    window(p,2,0);window(p,11,0);picture(p,8,0)
    for x,y in((0,2),(13,2),(0,7),(13,7)):p.bl(x,y,PLANT,'grass',True)
    box(p,10,5,3,1,'cream',4);box(p,1,5,2,1,'cream',4)
    shelf(p,12,1) if 0 else None
    # ball on the floor
    X,Y=6*16,5*16;yy,xx=np.mgrid[0:32,0:32];r=np.hypot(xx-15.5,yy-15.5)
    s=p.sh[Y:Y+32,X:X+32];s[(r<15)]=1;s[(r<15)&(r>=13.4)]=2;s[(r<13.4)&(yy>16)]=0;s[(abs(yy-15.5)<1.5)&(r<13.4)]=2;s[r<5]=2;s[r<3.4]=0
    mat(p,6,8);return p
def oldman():
    p=room(11,9,'wall','wood',2,1);shelf(p,0,0,2);shelf(p,9,0,2);window(p,4,0);picture(p,6,0)
    box(p,3,4,4,2,'wood',7);X,Y=3*16,4*16
    p.px(X+20,Y+3,['.33333.','3000003','3033303','3000003','.33333.'],'cream')
    for x,y in((2,4),(7,4),(2,5),(7,5)):p.frame(x*16+2,y*16+3,12,11,3,1,'red');p.rect(x*16+4,y*16+5,8,5,0)
    p.bl(0,7,PLANT,'grass',True);p.bl(10,7,PLANT,'grass',True);p.bl(10,3,URN,'stone',True)
    mat(p,5,8);return p
def rater():
    p=room(11,9,'wall','floor',2,0);window(p,2,0);window(p,8,0);shelf(p,5,0,2)
    box(p,1,3,3,1,'cream',5);box(p,7,3,3,1,'cream',5)
    X,Y=1*16,3*16;p.frame(X+4,Y-6,18,14,3,0,'stone');p.rect(X+7,Y-3,12,7,2);p.px(X+9,Y-2,['0.00.0','000..0'],'stone')
    X=7*16;p.px(X+6,Y+3,['333333333','300000003','303330303','300000003','333333333'],'cream')
    p.rect(4*16+4,4*16+8,40,40,1,'red');p.frame(4*16+4,4*16+8,40,40,3);p.frame(4*16+7,4*16+11,34,34,2,0);p.frame(4*16+10,4*16+14,28,28,3,1)
    p.bl(0,7,PLANT,'grass',True);p.bl(10,7,PLANT,'grass',True);mat(p,5,8);return p
def candle(p,x,y):p.px(x*16+4,y*16+1,'...33...|..3003..|..3003..|...33...|..3003..|..3003..|..3113..|..3113..|..3113..|.333333.|31111113|33333333|..3223..|..3223..|.333333.'.split('|'),'cream');p.solid(x,y)
def floor1():
    p=room(18,15,'tower','floor',2,2)
    for x in(3,6,11,14):
        for y in(4,7,10):p.bl(x,y,GRAVE,'stone',True)
    for x in(4,13):
        for y in(4,10):p.bl(x,y,GRAVE,'stone',True)
    box(p,7,2,4,1,'tower',6)
    for x in(0,17):
        for y in(2,8,13):p.bl(x,y,URN,'stone',True)
    for x in(6,11):candle(p,x,2)
    for x in range(8,10):p.rect(x*16,4*16,16,10*16,1,'red');
    for y in range(4,14):p.sh[y*16:y*16+16,8*16]=3;p.sh[y*16:y*16+16,8*16+2]=0;p.sh[y*16:y*16+16,10*16-1]=3;p.sh[y*16:y*16+16,10*16-3]=0
    p.sh[4*16,8*16:10*16]=3
    p.bl(16,3,STAIRU,'stone');p.beh[16,3]='MB_LADDER'
    mat(p,8,14);return p
def graves(p,rows):
    for y,l in enumerate(rows):
        for x,c in enumerate(l):
            if c=='G':p.bl(x,y,GRAVE,'stone',True)
            if c=='U':p.bl(x,y,URN,'stone',True)
            if c=='C':candle(p,x,y)
            if c=='^':p.bl(x,y,STAIRU,'stone');p.beh[x,y]='MB_LADDER'
            if c=='v':p.bl(x,y,STAIRD,'stone');p.beh[x,y]='MB_LADDER'
F2=['##################','##################','U................U','..GG.GGGGG.GGG..v.','..G......G...G....','..G.GGGG.G.G.GGGG.','..G.G..G.G.G....G.','....G..G...GGGG.G.','.GGGG.GGGGGG..G...','.G..G......G..GG..','.G..GGGG.G.G.....G','.G.......G.GGGG.GG','.^GG.GG.GG.......U','U................U']
F3=['##################','##################','UC.....C^C......CU','..G..G......G..G..','.................v','..G..G.G..G.G..G..','..................','..GGGGG....GGGGG..','.......G..G.......','..GGG........GGG..','....G...GG...G....','.G..............G.','U................U']
def floor2():p=room(18,14,'tower','floor',2,2);graves(p,F2);return p
def floor3():
    p=room(18,13,'tower','floor',2,2);graves(p,F3);return p
def top(f=0):
    """the roof: the tiles come apart around the hole"""
    p=room(16,13,'tower','floor',2,2)
    for x in(0,15):
        for y in(2,6,11):p.bl(x,y,URN,'stone',True)
    for x in(3,12):candle(p,x,2)
    p.bl(2,9,STAIRD,'stone');p.beh[2,9]='MB_LADDER'
    G=set()
    for y in range(2,7):
        for x in range(3,13):
            if np.hypot((x-7.5)/1.4,(y-3.9))<2.75:G.add((x,y))
    for x,y in((3,6),(13,6),(11,8),(5,7),(2,4),(14,4),(12,10)):G.add((x,y))
    glitch(p,G,f);return p,G
def glitch(p,cells,f):
    rng=np.random.RandomState(11+f);keep=np.random.RandomState(5)
    for x,y in sorted(cells):
        for i in range(4):
            X,Y=x*16+i%2*8,y*16+i//2*8;k=keep.randint(0,7);q=(k+f*(1+i%2))%7
            if q==0:t=rng.randint(0,2,(8,8))*3
            elif q==1:t=np.tile([[0,3],[3,0]],(4,4))
            elif q==2:t=np.repeat(rng.randint(0,4,(8,1)),8,1)
            elif q==3:t=np.repeat(rng.randint(0,4,(1,8)),8,0)
            elif q==4:t=np.full((8,8),3)
            elif q==5:t=np.kron(rng.randint(0,4,(4,4)),np.ones((2,2),int))
            else:t=np.array([[int(c) for c in l] for l in ('33330000','30030330','33330330','30030000','30033333','00003003','03303333','00003003')])
            p.sh[Y:Y+8,X:X+8]=t;p.rp[Y:Y+8,X:X+8]=RN.index(('flower','water','tower','stone')[(k+i)%4])
if __name__=='__main__':
    L=[town()[0],center(),oldman(),rater(),floor1(),floor2(),floor3(),top()[0]]
    W=Image.new('RGB',(1300,1500),(40,40,40));x=y=m=0
    for q in L:
        for a in((q.gray(),q.color()) if q is L[0] else (q.gray(),)):
            i=Image.fromarray(a.astype(np.uint8));
            if x+i.width>1300:x=0;y+=m+6;m=0
            W.paste(i,(x,y));x+=i.width+6;m=max(m,i.height)
    W.crop((0,0,1300,y+m)).save('/tmp/fr/bl.png')
