exec(open('new.py').read())
import sys,struct
o=[]
S={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3}
ptr=lambda:struct.unpack('<I',b.rd(S['sRace'],4))[0]
CLS=int(sys.argv[1]) if len(sys.argv)>1 else 0;AI=len(sys.argv)<3 or sys.argv[2]=='mid';MID=len(sys.argv)>2 and sys.argv[2]=='mid'
b.flag(0x860,1);b.flag(0x39,1);
if CLS>0:b.flag(0x3A,1)
if CLS>1:b.flag(0x3B,1)
b.warp('NeonCity',58,17,150);b.step(10,('RIGHT',));b.step(20);b.tap('A',4,60);b.tap('A',4,60)
for i in range(CLS):b.tap('DOWN',6,24)
b.tap('A',4,60)
n=0
while not ptr() and n<30:b.tap('A',4,20);n+=1
b.step(60)
OBJ=[]
import re
for m in re.finditer(r"\{\s*(\d+),\s*(-?\d+), KIND_(\w+)\}",open('/home/claude/repo/src/hover_race.c').read()):OBJ.append((int(m[1]),int(m[2]),m[3]))
CUR=[int(v) for v in re.search(r"sCurves\[CURVE_COUNT\] =\n\{(.*?)\};",open('/home/claude/repo/src/hover_race.c').read(),re.S)[1].replace('\n','').split(',') if v.strip()]
f=0;last=None;fr0=None
while ptr() and f<9000:
    P=ptr();h=b.rd(P,32);state,cls,place,cells,boost=h[4:9];timer,rt,dist,spd,x=struct.unpack('<HHiii',h[16:32]);x/=256;d=dist>>8;k=[]
    if state==1:
        if fr0 is None:fr0=(f,rt)
        k=['A'];p=d%32768
        nx=[q for q in OBJ if 0<(q[0]-p)<700];tx=0
        bars=[q for q in nx if q[2]=='BARRIER'][:2];good=[q for q in nx if q[2] in('PAD','CELL')]
        if bars and (not good or bars[0][0]<good[0][0]):
            c=[t for t in(-60,-30,0,30,60) if all(abs(t-q[1])>32 for q in bars)] or [0];tx=min(c,key=lambda t:abs(t-x))
        elif good:tx=good[0][1]
        tx+=CUR[(d+300)//512%64]*2
        if MID and (d//2200)%2:tx=CUR[(d+300)//512%64]*2
        if AI:
            if x<tx-5:k.append('RIGHT')
            elif x>tx+5:k.append('LEFT')
        if cells and not boost and f%5==0 and not bars:k.append('B')
        last=(f,rt,place,d)
    if state==2 and f%7==0 and timer>420:k=['A']
    b.step(1,tuple(k));f+=1
    if f%(90 if state!=2 else 40)==0:cap()
print(sys.argv[2:],'class',cls,'frames',last[0]-fr0[0],'race frames',last[1]-fr0[1],'place',last[2],'dist',last[3])
for i in range(3):b.step(90);cap();b.tap('A',4,30)
W=Image.new('RGB',(6*240,-(-len(o)//6)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/rc.png')
