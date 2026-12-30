"""Things drawn for Meridian City: the astronomical clock, the tram, cafe tables, river walls and bridges"""
import sys;sys.path[:0]=['/home/claude/w/mount','/home/claude/w']
from kit import *
RGBA=lambda w,h:Image.new('RGBA',(w,h),(0,0,0,0))
K=C('282430');ST=[C(c) for c in('f0e8d0','d8c8a8','b8a488','907c68','605048')];SL=[C(c) for c in('a8b8c8','7888a0','586880','384458')];GO=[C(c) for c in('f8e898','e0b040','a87028')];BL=[C(c) for c in('203060','304890','5078c0')]
def dial(f,n=8):                                          # 48 x 48: sun and moon go round the blue sky, a ring of golden marks turns
    i=RGBA(48,48);d=ImageDraw.Draw(i);d.rectangle((0,0,47,47),fill=ST[1])
    d.ellipse((0,0,47,47),fill=K);d.ellipse((1,1,46,46),fill=GO[1]);d.arc((1,1,46,46),120,300,fill=GO[0],width=2);d.arc((1,1,46,46),-40,100,fill=GO[2],width=2);d.ellipse((5,5,42,42),fill=K);d.ellipse((6,6,41,41),fill=BL[1]);d.ellipse((12,12,35,35),fill=BL[0])
    for k in range(12):
        t=k*np.pi/6+f*np.pi/6/n;x,y=23.5+np.cos(t)*14.8,23.5+np.sin(t)*14.8;d.rectangle((x-.6,y-.6,x+.6,y+.6),fill=GO[0] if k%3==0 else BL[2])
    for x,y in((17,19),(29,17),(20,29),(30,28),(24,15)):d.point((x,y),fill=ST[0])
    t=-np.pi/2+.9;d.line((23.5,23.5,23.5+np.cos(t)*15,23.5+np.sin(t)*15),fill=GO[1],width=2);d.line((23.5,23.5,23.5-9,23.5-4),fill=ST[0],width=2);d.ellipse((21,21,26,26),fill=K);d.ellipse((22,22,25,25),fill=GO[0]);return i
def tower():                                              # 72 x 176; the dial sits at 12,56
    i=RGBA(72,176);d=ImageDraw.Draw(i)
    d.polygon([(36,0),(38,8),(58,34),(14,34),(34,8)],fill=K);d.polygon([(36,9),(55,33),(17,33)],fill=SL[2]);d.polygon([(36,9),(36,33),(17,33)],fill=SL[1]);d.polygon([(36,9),(28,33),(17,33)],fill=SL[0])
    d.line((36,0,36,8),fill=GO[1]);d.rectangle((35,3,37,4),fill=GO[0])
    for x0 in(8,54):                                      # four little turrets, two in sight
        d.polygon([(x0+5,22),(x0+11,36),(x0-1,36)],fill=K);d.polygon([(x0+5,25),(x0+9,35),(x0+1,35)],fill=SL[1]);d.rectangle((x0-1,36,x0+11,52),fill=K);d.rectangle((x0,37,x0+10,51),fill=ST[1]);d.rectangle((x0,37,x0+3,51),fill=ST[0]);d.rectangle((x0+4,41,x0+6,48),fill=K)
    d.rectangle((18,34,54,54),fill=K);d.rectangle((19,35,53,53),fill=ST[2])                  # belfry
    for x0 in(21,38):d.rectangle((x0,40,x0+13,53),fill=K);d.ellipse((x0,36,x0+13,46),fill=K);d.polygon([(x0+6,41),(x0+10,50),(x0+3,50)],fill=GO[1]);d.point((x0+5,45),fill=GO[0])
    d.rectangle((5,52,66,175),fill=K);d.rectangle((6,53,65,174),fill=ST[1]);d.rectangle((6,53,10,174),fill=ST[0]);d.rectangle((61,53,65,174),fill=ST[2])
    for y in range(110,174,8):
        d.line((11,y,60,y),fill=ST[2])
        for x in range(11+(y//8%2)*6,60,12):d.line((x,y-7,x,y),fill=ST[2])
    for y in range(58,174,12):d.rectangle((6,y,13 if y%24 else 10,y+5),fill=ST[0]);d.line((6,y+6,13,y+6),fill=ST[3]);d.rectangle((58 if y%24 else 61,y,65,y+5),fill=ST[2]);d.line((58,y+6,65,y+6),fill=ST[3])
    for y in(52,106):d.rectangle((2,y,69,y+4),fill=K);d.rectangle((3,y+1,68,y+2),fill=ST[0]);d.line((3,y+3,68,y+3),fill=ST[3])
    i.paste(dial(0),(12,57))
    for x0 in(17,45):                                     # tall windows
        d.rectangle((x0,116,x0+9,138),fill=K);d.ellipse((x0,112,x0+9,121),fill=K);d.rectangle((x0+2,117,x0+7,136),fill=BL[2]);d.line((x0+2,126,x0+7,126),fill=K);d.line((x0+3,119,x0+3,123),fill=ST[0]);d.rectangle((x0-1,139,x0+10,140),fill=ST[0])
    d.rectangle((25,146,46,175),fill=K);d.ellipse((25,138,46,156),fill=K);d.rectangle((27,150,44,175),fill=C('704830'));d.ellipse((27,140,44,158),fill=C('704830'));d.line((35,141,35,175),fill=K);d.rectangle((29,152,33,164),outline=C('a07048'));d.rectangle((38,152,42,164),outline=C('a07048'));d.point((34,168),fill=GO[0]);d.point((37,168),fill=GO[0])
    d.rectangle((3,168,24,175),fill=K);d.rectangle((4,169,23,174),fill=ST[2]);d.rectangle((47,168,68,175),fill=K);d.rectangle((48,169,67,174),fill=ST[3]);d.line((4,169,23,169),fill=ST[0]);d.line((48,169,67,169),fill=ST[1])
    return i
def table(c):                                             # cafe table under a parasol, 32 x 40
    i=RGBA(32,40);d=ImageDraw.Draw(i);a,b,s=[C(q) for q in c]
    for x in(1,23):d.rectangle((x,26,x+7,35),fill=K);d.rectangle((x+1,27,x+6,30),fill=C('b88050'));d.rectangle((x+1,31,x+6,32),fill=C('805030'));d.point((x+1,34),fill=C('b88050'));d.point((x+6,34),fill=C('b88050'))
    d.ellipse((7,26,24,36),fill=K);d.ellipse((8,27,23,34),fill=ST[0]);d.rectangle((14,28,17,38),fill=K);d.rectangle((15,28,16,38),fill=ST[3]);d.rectangle((10,29,12,31),fill=GO[1])
    d.ellipse((1,1,30,24),fill=K);d.ellipse((2,2,29,22),fill=a)
    for k in range(4):t=k*np.pi/2+.4;d.pieslice((2,2,29,22),k*90+20,k*90+62,fill=b)
    d.arc((2,2,29,22),20,160,fill=s,width=2);d.ellipse((14,9,17,12),fill=K);d.point((15,10),fill=ST[0]);return i
def tram():                                               # 64 x 48, side view, facing right; painted cream and dark red
    i=RGBA(64,48);d=ImageDraw.Draw(i);R_=[C(q) for q in('d86050','a83038','702030')];CR=[C(q) for q in('f8f0d8','d8c8a0')];GL=[C(q) for q in('a8d8f0','5890c0')]
    d.line((24,10,34,1),fill=K);d.line((34,1,44,10),fill=K);d.line((28,1,40,1),fill=K);d.rectangle((14,8,50,11),fill=K);d.rectangle((15,9,49,10),fill=SL[1])
    d.rounded_rectangle((1,11,62,41),3,fill=K);d.rectangle((2,12,61,15),fill=SL[0]);d.line((3,12,60,12),fill=ST[0]);d.rectangle((2,16,61,28),fill=CR[0]);d.rectangle((2,29,61,38),fill=R_[1]);d.line((2,29,61,29),fill=GO[1]);d.line((2,30,61,30),fill=R_[0]);d.rectangle((2,37,61,39),fill=R_[2])
    for x in(5,13,29,37,45):d.rectangle((x,17,x+6,26),fill=K);d.rectangle((x+1,18,x+5,25),fill=GL[0]);d.line((x+1,24,x+4,18),fill=ST[0]);d.rectangle((x+1,24,x+5,25),fill=GL[1])
    d.rectangle((21,16,27,38),fill=K);d.rectangle((22,17,24,37),fill=CR[1]);d.rectangle((25,17,26,37),fill=CR[1]);d.rectangle((22,19,24,27),fill=GL[1]);d.rectangle((25,19,26,27),fill=GL[1]);d.line((24,17,24,37),fill=K)
    d.rectangle((54,17,61,27),fill=K);d.rectangle((55,18,61,26),fill=GL[0]);d.line((56,25,60,18),fill=ST[0]);d.rectangle((59,32,62,34),fill=GO[0]);d.rectangle((1,32,2,33),fill=R_[0])
    d.rectangle((33,32,49,35),fill=CR[0]);[d.rectangle((x,33,x+1,34),fill=R_[2]) for x in(35,38,41,44,47)]
    d.rectangle((5,40,58,43),fill=K)
    for x in(12,48):d.ellipse((x-5,37,x+5,47),fill=K);d.ellipse((x-3,39,x+3,45),fill=SL[1]);d.ellipse((x-1,41,x+1,43),fill=ST[0])
    return i
def stop():                                               # tram stop: glass roof on two iron posts, 48 x 48
    i=RGBA(48,48);d=ImageDraw.Draw(i)
    for x in(6,39):d.rectangle((x,14,x+3,47),fill=K);d.line((x+1,14,x+1,46),fill=SL[1])
    d.rectangle((10,20,38,36),fill=K);d.rectangle((11,21,37,35),fill=C('a8d8f0'));d.line((13,34,22,22),fill=ST[0]);d.line((17,34,26,22),fill=ST[0]);d.rectangle((11,33,37,35),fill=C('5890c0'))
    d.rectangle((9,38,39,42),fill=K);d.rectangle((10,38,38,39),fill=C('b88050'));d.rectangle((10,40,38,41),fill=C('805030'))
    d.polygon([(0,8),(6,1),(42,1),(47,8),(47,16),(0,16)],fill=K);d.polygon([(1,8),(6,2),(41,2),(46,8)],fill=C('a83038'));d.line((6,2,41,2),fill=C('d86050'));d.rectangle((1,9,46,14),fill=C('f8f0d8'))
    for x in range(1,46,8):d.rectangle((x,9,x+3,14),fill=C('d86050'))
    return i
if __name__=='__main__':
    W_=Image.new('RGB',(1400,760),(190,175,150));x=6
    for im in(tower(),tram(),stop(),table(('f8f0d8','d86050','b8a488')),table(('f8f0d8','5890c0','b8a488'))):q=im.resize((im.width*4,im.height*4),0);W_.paste(q,(x,6),q);x+=q.width+10
    W_.save('/tmp/fr/z.png')
