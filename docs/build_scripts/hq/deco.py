# second pass on the professor's lab: wall dressing, floor inlays, extra furniture (exec'd inside hq.py)
WT_=(248,248,248,255);YL=(232,192,88,255)
def pod():                                            # restoring pod, 32x44
    o=Image.new('RGBA',(32,44),(0,0,0,0));d=ImageDraw.Draw(o)
    d.rounded_rectangle((0,8,31,43),4,fill=K);d.rounded_rectangle((1,9,30,42),4,fill=S1);d.rounded_rectangle((1,8,30,36),4,fill=S3);d.line((4,9,27,9),fill=S5);d.rounded_rectangle((4,12,27,33),3,fill=K);d.rounded_rectangle((5,13,26,32),3,fill=(16,72,104,255))
    for i in range(6):
        x,y=8+(i%3)*7,15+(i//3)*9;d.ellipse((x-1,y-1,x+5,y+5),fill=(16,40,72,255),outline=CD);d.rectangle((x+1,y+1,x+3,y+3),fill=CY);d.point((x+2,y+2),fill=WT_)
    d.rectangle((6,0,25,10),fill=S2,outline=K);d.rectangle((8,2,23,7),fill=(16,40,72,255));d.line((10,5,12,5),fill=CY);d.line((13,3,13,6),fill=CY);d.line((14,5,21,5),fill=CY)
    for x in range(5,27,4):d.point((x,39),fill=(CY,MG)[x//4%2])
    return o
def cell(c):                                          # energy cell in its cradle, 16x30
    o=Image.new('RGBA',(16,30),(0,0,0,0));d=ImageDraw.Draw(o)
    d.rectangle((1,22,14,29),fill=S1,outline=K);d.line((2,23,13,23),fill=S4);d.rectangle((3,6,12,22),fill=K);d.rectangle((4,6,11,21),fill=c[0]);d.rectangle((5,6,8,21),fill=c[1]);d.line((5,8,5,19),fill=c[2]);d.line((4,13,11,13),fill=S2)
    d.ellipse((2,1,13,8),fill=S4,outline=K);d.line((5,3,10,3),fill=S5);d.point((4,26),fill=c[2]);d.point((7,26),fill=c[2]);return o
def chart():                                          # star map of the known worlds, 40x26
    o=Image.new('RGBA',(40,28),S2);d=ImageDraw.Draw(o);d.rectangle((0,0,39,27),outline=K);d.line((1,1,38,1),fill=S4);d.rectangle((2,2,37,25),fill=(8,16,40,255),outline=K)
    pts=[(8,18),(15,9),(22,16),(30,7),(32,20)]
    for a,b in((0,1),(1,2),(2,3),(2,4)):d.line(pts[a]+pts[b],fill=(40,80,144,255))
    for q,(x,y) in enumerate(pts):
        c=(CY,(96,176,96,255),YL,MG,(160,88,216,255))[q];d.ellipse((x-2,y-2,x+2,y+2),fill=c);d.point((x-1,y-1),fill=WT_)
    return o
def screenw(k):                                       # wall display 30x20
    o=Image.new('RGBA',(30,20),S1);d=ImageDraw.Draw(o);d.rectangle((0,0,29,19),outline=K);d.line((1,1,28,1),fill=S3);d.rectangle((3,3,26,16),fill=(16,40,72,255))
    if k:
        d.ellipse((6,4,16,14),outline=CD);d.line((11,4,11,14),fill=CD);d.line((6,9,16,9),fill=CD);d.point((14,7),fill=MG)
        for q in range(3):d.line((19,6+q*3,24-q,6+q*3),fill=CY)
    else:
        for q,v in enumerate((3,6,4,8,5,9,7,4,6,3)):d.line((5+q*2,15-v,5+q*2,15),fill=(CY,CD)[q%2])
    return o
def emblem():                                         # hexagon N set into the floor, 48x44
    o=Image.new('RGBA',(48,44),(0,0,0,0));d=ImageDraw.Draw(o);hx=lambda r:[(23.5+r*np.cos(np.radians(a)),21.5+r*.92*np.sin(np.radians(a))) for a in range(0,360,60)]
    d.polygon(hx(23),fill=S1);d.polygon(hx(21),fill=CD);d.polygon(hx(19),fill=S1);d.polygon(hx(17),fill=S2)
    d.polygon([(15,31),(15,12),(19,12),(28,25),(28,12),(32,12),(32,31),(28,31),(19,18),(19,31)],fill=CY);return o
def cable(pts,c=(24,24,40,255)):
    for a,b in zip(pts,pts[1:]):
        x0,y0,x1,y1=min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1]);DF.rectangle((x0-1,y0-1,x1+2,y1+2),fill=c)
    for a,b in zip(pts,pts[1:]):DF.line(a+b,fill=S2)
def shadow(x0,y0,x1,y1):RM.shade(s.b,(x0,y0,x1,y1),.72)
DF=ImageDraw.Draw(s.b)
# ---- floor: vents, cables, path lights, emblem
s.top=False
VENT=cut(ne,45,342,73,356)
for x,y in((146,98),(262,114),(330,180)):P(s,VENT,x,y)
cable([(24,94),(24,128),(40,128),(40,136)]);cable([(60,94),(60,136)]);cable([(96,94),(96,120),(112,120),(112,136)])
cable([(372,112),(372,150),(388,150)])
cable([(144,232),(168,232)])
P(s,emblem(),192,218)
for y in range(216,284,16):
    for x in(178,252):DF.rectangle((x,y,x+1,y+3),fill=CY);DF.point((x,y+4),fill=CD);DF.point((x+1,y+4),fill=CD)
s.top=True
# ---- wall: conduit under the ceiling, displays, star map, hanging cables
W0=Image.new('RGBA',(W_*16,8),(0,0,0,0));d=ImageDraw.Draw(W0);d.rectangle((0,0,W_*16-1,6),fill=K);d.rectangle((0,1,W_*16-1,5),fill=S1);d.line((0,2,W_*16-1,2),fill=S3);d.line((0,5,W_*16-1,5),fill=S0)
for x in range(6,W_*16,32):d.rectangle((x,0,x+5,6),fill=S2,outline=K);d.point((x+2,3),fill=CY);d.point((x+3,3),fill=CY)
B0=s.b                                                 # conduit sits behind window, tubes and ring
s.top=False;P(s,W0,0,18);P(s,chart(),386,2) if 0 else None;s.top=True
