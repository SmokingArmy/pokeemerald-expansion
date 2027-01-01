from bot import *
b=Bot('bot.gba');b.step(60);d=open('/tmp/r_V.st','rb').read();L=[]
import subprocess,re
F=dict(re.findall(r'#define (FLAG_RIFT_BATTLE_\w+)\s+(0x\w+)',open(R+'include/constants/flags.h').read()));print(F)
b.h.retro_unserialize(d,C.c_size_t(len(d)));b.step(10)
def setflag(f):
    a=b.sb+FO+f//8;b.wr(a,bytes([b.rd(a,1)[0]|1<<(f%8)]))
import inspect;FO=int(re.search(r'sb\+(0x[0-9A-Fa-f]+)\+f',inspect.getsource(Bot.flag))[1],16)
# leave the 'who' step: cancel choosing, talk again and take turns
b.tap('A',4,60);b.tap('A',4,160)
for _ in range(4):b.tap('B',4,60)
b.step(60);L.append(b.img())
sp=int(re.search(r'zDRACINDER:\s+\.\w+\s+(\d+)',subprocess.run('cd /home/claude/repo && arm-none-eabi-gcc -Iinclude -include include/config/general.h -S -o - /tmp/sp.c',shell=True,capture_output=True,text=True).stdout)[1])
b.wr(SYM['gTestBox'],struct.pack('<5H',0xBEE3,0,0,0,0));b.step(20);b.wr(SYM['gTestBox'],struct.pack('<5H',0xBEE1,sp,70,0,0));b.step(60)
for k in F:
    if k[-7:] not in('VERDANT',):setflag(int(F[k],16))
b.tap('A',4,420);L.append(b.img());b.tap('A',4,100);b.tap('DOWN',4,30);L.append(b.img());b.tap('A',4,700);L.append(b.img())
def cmd(c,*a):b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4]))
for i in range(700):
    b.tap('A',4,26)
    if i==20:L.append(b.img())
    if b.ow:break
print('back',i,b.map)
b.step(60)
for i in range(8):
    L.append(b.img());b.tap('A',4,200)
L.append(b.img());b.step(100);print(b.lock,{k:b.flag(int(v,16)) for k,v in F.items()} if hasattr(b,'flag') else '')
S=Image.new('RGB',(4*360,3*240))
for i,p in enumerate(L[:12]):S.paste(p.resize((360,240),0),(i%4*360,i//4*240))
S.save('/tmp/fr/rt.png')
