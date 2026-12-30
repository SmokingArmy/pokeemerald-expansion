exec(open('mom2.py').read().split("for g,h in")[0])
R4=lambda a:struct.unpack('<H',b.rd(a,2))[0]
S=S2
def d(t):
    w=S['gWeather'];print(t,'weather bytes',b.rd(w+0x6C0,40).hex());print(' fade',b.rd(S['gPaletteFade'],12).hex())
import subprocess
b.warp('Route101',20,20,150);d('start')
cmd(0xBEE3);cmd(0xBEE1,SP['CINDRITE'],5);cmd(0xBEE2,SP['DEWLUNE'],70,0);b.step(700)
for i in range(140):
    if b.ow:break
    b.tap('A',4,30)
b.step(260);print(b.map);d('first box');p=S.get('sGpuRegBuffer');print({n:hex(R4(p+a)) for n,a in dict(WININ=0x48,WINOUT=0x4a,BLDCNT=0x50,BLDALPHA=0x52,DISP=0).items()})
for i in range(8):
    b.tap('A',4,140)
    print(i,{n:hex(R4(p+a)) for n,a in dict(WININ=0x48,WINOUT=0x4a,BLDCNT=0x50,BLDALPHA=0x52,DISP=0).items()},b.rd(S['gPaletteFade'],12).hex(),b.rd(S['gWeather']+0x6C0,24).hex())
