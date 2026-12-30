"""Battle background for the service tunnel"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w'];sys.argv=['x']
from arenas import *
import env
c8=lambda h:tuple(v//8*8 for v in C(h))
def tun():
    I=Image.new('RGB',(W,H),c8('4c545c'));d=ImageDraw.Draw(I)
    d.rectangle((0,0,W,6),fill=c8('181a20'))
    for y in range(6,48,7):
        d.line((0,y,W,y),fill=c8('30363c'));d.line((0,y+1,W,y+1),fill=c8('606a74'))
        for x in range((y//7%2)*8,W,16):d.line((x,y,x,y+6),fill=c8('30363c'))
    d.rectangle((0,9,W,18),fill=c8('202428'))
    for k,c in enumerate(('d89858','d89858','b87038','b87038','b87038','905028','683820')):d.line((0,10+k,W,10+k),fill=c8(c))
    d.rectangle((0,21,W,24),fill=c8('202428'));d.line((0,22,W,22),fill=c8('88b0b8'));d.line((0,23,W,23),fill=c8('507880'))
    for bx in(-256,0,256):
        for x in(22,86,150,214):d.rectangle((bx+x,7,bx+x+7,20),fill=c8('202428'));d.rectangle((bx+x+1,8,bx+x+6,19),fill=c8('d89858'));d.rectangle((bx+x+4,8,bx+x+6,19),fill=c8('905028'))
        for x in(44,188):d.rectangle((bx+x,29,bx+x+15,37),fill=c8('202428'));d.rectangle((bx+x+1,30,bx+x+14,36),fill=c8('f8e8a8'));d.line((bx+x+2,31,bx+x+13,31),fill=c8('f8f8f0'))
        cx,cy=bx+118,28                                       # the turbine, far behind
        d.rectangle((cx-34,4,cx+34,49),fill=c8('182028'));d.rectangle((cx-32,6,cx+32,49),fill=c8('38485c'));d.line((cx-32,6,cx+32,6),fill=c8('88a0b0'));ell(d,cx,cy,20,20,c8('182028'));ell(d,cx,cy,19,19,c8('a8b8c0'));ell(d,cx,cy,17,17,c8('202c38'))
        for k in range(8):
            t=k*np.pi/4;d.polygon([(cx,cy),(cx+16*np.cos(t),cy+16*np.sin(t)),(cx+16*np.cos(t+.42),cy+16*np.sin(t+.42))],fill=c8('88a0b0'));d.line((cx,cy,cx+16*np.cos(t),cy+16*np.sin(t)),fill=c8('d0dce0'))
        ell(d,cx,cy,5,5,c8('182028'));ell(d,cx,cy,4,4,c8('d88838'));ell(d,cx-1,cy-1,1,1,c8('f8d078'))
        for s in(-27,27):d.rectangle((cx+s-4,12,cx+s+4,44),fill=c8('182028'));d.rectangle((cx+s-3,13,cx+s+3,43),fill=c8('a05820'));d.rectangle((cx+s-3,13,cx+s-1,43),fill=c8('d88838'))
    d.rectangle((0,46,W,51),fill=c8('202428'))
    for x in range(-8,W,8):d.polygon([(x,51),(x+4,46),(x+8,46),(x+4,51)],fill=c8('c89838'))
    a=np.array(I)
    for y in range(52,H):a[y]=c8('606870') if y<56 else c8('707880') if y<80 else c8('788088')
    I=Image.fromarray(a);d=ImageDraw.Draw(I);y=55.;s=5.
    while y<H:d.line((0,int(y),W,int(y)),fill=c8('586068'));d.line((0,int(y)+1,W,int(y)+1),fill=c8('8c949c'));y+=s;s*=1.5
    for bx in(0,256):
        for k in range(-5,6):
            if abs(k*52)<=128+26:d.line((bx+128+k*26,52,bx+128+k*52,H),fill=c8('586068'))
        for x0,x1,c,c2 in((20,-12,'f07860','a83828'),(236,262,'70b8f0','3068a8')):d.line((bx+x0,52,bx+x1,H),fill=c8('30383e'),width=4);d.line((bx+x0,52,bx+x1,H),fill=c8(c2),width=2);d.line((bx+x0-1,52,bx+x1-1,H),fill=c8(c))
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):
        ell(d,cx,cy+4,rx,ry,c8('202428'));ell(d,cx,cy,rx,ry,c8('202428'));ell(d,cx,cy,rx-1,ry-1,c8('c89838'));ell(d,cx,cy,rx-4,ry-2,c8('484f56'));ell(d,cx,cy,rx-5,ry-3,c8('8c949c'));ell(d,cx,cy,rx-18,ry-5,c8('788088'))
    return np.array(I)
if __name__=='__main__':
    save(tun(),'service_tunnel');Image.fromarray(env.rd('service_tunnel')[:112,:240]).resize((960,448),0).save('/tmp/fr/env.png')
