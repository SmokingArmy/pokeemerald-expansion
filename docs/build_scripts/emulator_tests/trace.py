from go import *
import struct,re
E='/home/claude/repo/pokeemerald.elf'
sy=subprocess.run(['arm-none-eabi-nm','-n',E],capture_output=True,text=True).stdout.split('\n')
S=[(int(l.split()[0],16),l.split()[2]) for l in sy if len(l.split())==3 and l.split()[1] in 'tTbBdD']
G={n:a for a,n in S}
import bisect
A=[a for a,_ in S]
def nm(v):
    i=bisect.bisect_right(A,v&~1)-1;return S[i][1] if i>=0 and v>>24 in(8,9) else hex(v)
L=["load key","press A 6 60","press A 6 150","press A 1 0"]
for i in range(130):L+=["wait 1","state st%d"%i]
open('g.txt','w').write('\n'.join(L)+'\n');subprocess.run(['./fe','/home/claude/w/outfit.gba','u.sav','g.txt'],stdout=subprocess.DEVNULL)
o=G['gMain']&0x7fff;last=None
for i in range(130):
    iw=open('st%d'%i,'rb').read()[0x19000:0x21000];c1,c2=struct.unpack('<2I',iw[o:o+8]);st=None
    v=(nm(c2),)
    if v!=last or 'Outfit' in v[0]: print(i,v,iw[o+0x438])
    last=v
print('---')
for i in range(20,34):
    d=open('st%d'%i,'rb').read();r=struct.unpack('<17I',d[0x20:0x20+68]);iw=d[0x19000:0x21000]
    sp=r[13]&0x7fff
    stk=[nm(v) for v in struct.unpack('<%dI'%((0x7e40-sp)//4),iw[sp:0x7e40]) if v>>24==8 and v&1] if 0x7000<sp<0x7e40 else []
    print(i,'pc',nm(r[15]),'lr',nm(r[14]),'sp',hex(r[13]),stk[:12])
print('===')
base=None
for i in range(18,25):
    iw=open('st%d'%i,'rb').read()[0x19000:0x21000];g=iw[o:o+0x40];print(i,g[:0x40].hex(' ',4))
    if base: 
        ch=[k for k in range(0x7f00) if iw[k]!=base[k]];print(len(ch),[hex(k) for k in ch[:3]],[hex(k) for k in ch if 0x7300<k<0x7a00][:20])
    base=iw
print('IO')
base=None
for i in range(20,25):
    io=open('st%d'%i,'rb').read()[0x400:0x800]
    if base: print(i,[(hex(k),base[k:k+2].hex(),io[k:k+2].hex()) for k in range(0,0x210,2) if io[k:k+2]!=base[k:k+2]])
    base=io
print('RG')
for i in (19,20,21,22):
    r=struct.unpack('<17I',open('st%d'%i,'rb').read()[0x20:0x20+68]);print(i,[hex(x) for x in r])
