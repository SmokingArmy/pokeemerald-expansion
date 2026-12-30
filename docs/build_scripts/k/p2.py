from cut2 import *
from PIL import ImageDraw
T=(120,176,120)
def show(c,m,z):
    c=c.copy();c[~m]=T;im=Image.fromarray(c.astype('uint8')).resize((c.shape[1]*z,c.shape[0]*z),0);d=ImageDraw.Draw(im)
    for v in range(0,c.shape[1],20):d.line((v*z,0,v*z,im.height),fill=(255,255,255) if v%100 else (255,0,0))
    for v in range(0,c.shape[0],20):d.line((0,v*z,im.width,v*z),fill=(255,255,255) if v%100 else (255,0,0))
    return im
W=Image.new('RGB',(1700,1500),T)
x=0
for b in M.BX['l']:
    c,m=M.cut(b);print(c.shape);W.paste(show(c,m,4),(x,0));x+=600
c,m=cut2('lum');W.paste(show(c[:75,30:125],m[:75,30:125],5),(1200,0))
x=0
for i in(0,2,4):
    c,m=M.cut((OX[i][0],OY[1][0],OX[i][1],OY[1][1]));print(c.shape);W.paste(show(c,m,5),(x,520));x+=c.shape[1]*5+10
c,m=M.cut((IX[0][0],IY[1][0],IX[0][1],IY[1][1]));W.paste(show(c,m,4),(x,520))
x=0
for k in('b34','side','back','front'):
    c,m=cut2(k);print(k,c.shape);W.paste(show(c[:80,60:180],m[:80,60:180],3),(x,1100));x+=400
W.save('/tmp/fr/k2.png')
