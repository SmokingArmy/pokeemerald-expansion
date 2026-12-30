from PIL import Image,ImageDraw
import numpy as np
D='/home/claude/repo/graphics/neon_delivery/'
P=['a0cc8c','10101a','282834','40405a','7884a4','d4dcf0','ffffff','48d8f8','1880b0','f0c048','a87020','f048a8','901860','e8c890','b08850','0c2438']
pal=[tuple(int(c[i:i+2],16)//8*8 for i in(0,2,4)) for c in P]
def new(w,h):i=Image.new('P',(w,h),0);i.putpalette([v for c in pal for v in c]);return i
i=new(64,32);d=ImageDraw.Draw(i)                       # panel, parcel on the left
d.rounded_rectangle((0,3,63,28),3,fill=1);d.rounded_rectangle((1,4,62,27),2,fill=7);d.rounded_rectangle((2,5,61,26),2,fill=15);d.line((3,26,60,26),fill=8)
d.rectangle((5,9,19,22),fill=1);d.rectangle((6,10,18,21),fill=13);d.rectangle((6,17,18,21),fill=14);d.line((6,10,18,10),fill=6);d.rectangle((11,10,13,21),fill=11);d.line((11,10,11,21),fill=12);d.rectangle((8,18,9,19),fill=1)
i.save(D+'panel.png',bits=4)
F={'0':"0110100110011001100110010110",'1':"0010011000100010001000100111",'2':"0110100100010010010010001111",'3':"1110000100010110000100011110",'4':"1001100110011111000100010001",'5':"1111100010001110000100011110",'6':"0110100010001110100110010110",'7':"1111000100010010010001000100",'8':"0110100110010110100110010110",'9':"0110100110010111000100010110"}
c=new(8,16*24);d=ImageDraw.Draw(c)                     # ten digits, ten red ones, stop waiting, stop done
for k in range(24):
    y=k*16;d.rectangle((0,y,7,y+15),fill=15)
    if k<20:
        s=F[str(k%10)];s+='0'*(28-len(s))
        for r in range(7):
            for x in range(4):
                if s[r*4+x]=='1':
                    d.rectangle((1+x,y+1+r*2,2+x,y+2+r*2),fill=6 if k<10 else 11)
    else:
        d.ellipse((1,y+4,5,y+9),fill=1,outline=4) if k%2==0 else (d.ellipse((1,y+4,5,y+9),fill=9,outline=10),d.rectangle((2,y+5,3,y+6),fill=6))
        if k>21:d.line((6,y,6,y+15),fill=7);d.line((7,y,7,y+15),fill=1)
c.save(D+'cells.png',bits=4)
a=new(16,64)                                           # arrow: down, up, left, right
q=Image.new('L',(16,16),0);d=ImageDraw.Draw(q);d.polygon([(1,4),(14,4),(14,6),(8,13),(7,13),(1,6)],fill=1);d.polygon([(2,5),(13,5),(8,11),(7,11)],fill=9);d.line((3,5,12,5),fill=6);d.polygon([(8,11),(13,6),(12,5),(10,8)],fill=10)
for k,r in enumerate((0,180,270,90)):a.paste(q.rotate(r),(0,k*16))
a.save(D+'arrow.png',bits=4)
W=Image.new('RGB',(64*8+200,64*8),(60,60,80))
def big(i,z):
    m=np.array(i);r=np.array(i.convert('RGB'));r[m==0]=(60,60,80);return Image.fromarray(r).resize((i.width*z,i.height*z),0)
p=i.copy();ca=lambda k:c.crop((0,k*16,8,k*16+16))
for x,k in((3,7),(4,2),(5,21),(6,20),(7,22)):p.paste(ca(k),(x*8-(4 if x>4 else 0)-0,8)) if 0 else p.paste(ca(k),(x*8,8))
W.paste(big(p,8),(0,0));W.paste(big(a,8),(560,0))
for k in range(20):W.paste(big(ca(k),3),(k*25,280))
W.save('/tmp/fr/hud.png')
