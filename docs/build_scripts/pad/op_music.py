# The opening's own track (same tune as the trailer), 120 bpm, 13 bars. Lengths in quarter notes.
import struct
D=480
def vlq(n):
    o=[n&127];n>>=7
    while n:o.append(n&127|128);n>>=7
    return bytes(o[::-1])
class Tr:
    def __init__(s,ch,prog,vol,pan=64):s.e=[];s.ch=ch;s.add(0,bytes([0xC0|ch,prog]));s.add(0,bytes([0xB0|ch,7,vol]));s.add(0,bytes([0xB0|ch,10,pan]))
    def add(s,t,b,o=1):s.e.append((int(t*D),o,b))
    def n(s,t,k,d,v=100):s.add(t,bytes([0x90|s.ch,k,v]),2);s.add(t+d,bytes([0x80|s.ch,k,0]),0)
    def out(s,end):
        r=b'';p=0
        for t,_,b in sorted(s.e,key=lambda q:(q[0],q[1])):r+=vlq(t-p)+b;p=t
        r+=vlq(max(0,int(end*D)-p))+b'\xff\x2f\x00';return b'MTrk'+struct.pack('>I',len(r))+r
CH=[(45,(57,60,64)),(41,(53,57,60)),(48,(55,60,64)),(43,(55,59,62))]
MEL=[[(0,76,1),(1,72,.5),(1.5,74,.5),(2,76,1),(3,79,1)],[(0,77,1),(1,76,.5),(1.5,72,.5),(2,69,1),(3,72,1)],[(0,76,1),(1,79,.5),(1.5,81,.5),(2,79,1),(3,76,1)],[(0,74,1),(1,71,.5),(1.5,74,.5),(2,79,1),(3,78,1)]]
pad1=Tr(0,48,72,40);pad2=Tr(1,48,72,88);lead=Tr(2,56,92);echo=Tr(3,80,46,96);bass=Tr(4,58,100);arp=Tr(5,83,52,32);drum=Tr(9,0,104)
for b in range(13):
    t=b*4;root,ch=CH[b%4];drop=6<=b<11;fin=b>=11
    if not fin:
        pad1.n(t,ch[1],3.9,70 if b<2 else 84);pad2.n(t,ch[2] if b%2 else ch[0]+12,3.9,70 if b<2 else 84)
    if 1<=b<11:
        for q in range(16):
            n=(ch+(ch[0]+12,))[(q*3)%4]+12;arp.n(t+q*.25,n,.2,54 if b<2 else 78 if b<6 else 96)
    if 2<=b<6:
        for q in range(4):bass.n(t+q,root-12,.8,86)
        for q in range(4):drum.n(t+q,36,.2,92)
        if b>=3:
            for q in range(4):drum.n(t+q+.5,42,.1,64)
    if drop:
        for q in range(8):bass.n(t+q*.5,root-12 if q%2==0 else root,.4,108)
        for q in range(4):
            drum.n(t+q,36,.2,118);drum.n(t+q+.5,42,.1,84)
            if q%2:drum.n(t+q,38,.2,112)
        drum.n(t+3.75,36,.1,90)
        for q,n,d in MEL[b%4]:lead.n(t+q,n,d*.9,112);echo.n(t+q+.75,n,d*.6,80)
    elif 4<=b<6:
        for q,n,d in MEL[b%4][:3:2]:lead.n(t+q,n-12,1.6,84)
drum.n(0,49,2,96);drum.n(8,49,2,90);drum.n(24,57,3,118);drum.n(24,36,.3,124)
for i in range(8):drum.n(6+i*.25,40,.1,34+i*6)
for i in range(16):drum.n(20+i*.25,40,.1,46+i*4)
# last two bars: three hits and a held chord
for t,v in((44,118),(45,110),(46,124)):
    drum.n(t,36,.3,v);drum.n(t,38,.3,v-14)
    pad1.n(t,(57,60,64)[int(t-44)],.8,110);pad2.n(t,(64,67,72)[int(t-44)],.8,110);bass.n(t,33+(0,3,7)[int(t-44)],.8,118);lead.n(t,(69,72,76)[int(t-44)],.8,118)
drum.n(47,57,4,124);drum.n(47,36,.4,124);pad1.n(47,64,4.5,112);pad2.n(47,73,4.5,112);bass.n(47,33,4.5,118);lead.n(47,81,4,116)
for i,n in enumerate((69,73,76,81,85,88,93)):arp.n(47.5+i*.25,n,.24,88)
trs=[pad1,pad2,lead,echo,bass,arp,drum];END=52
tempo=b'\x00\xff\x51\x03'+struct.pack('>I',500000)[1:]+b'\x00\xff\x58\x04\x04\x02\x18\x08'+vlq(END*D)+b'\xff\x2f\x00'
open('/home/claude/repo/sound/songs/midi/mus_multiverse_opening.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,1,len(trs)+1,D)+b'MTrk'+struct.pack('>I',len(tempo))+tempo+b''.join(t.out(END) for t in trs));print('ok')
