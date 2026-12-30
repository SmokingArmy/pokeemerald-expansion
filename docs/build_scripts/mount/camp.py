P_CAMP=12
def tent():
    i=Image.new('RGBA',(64,56),(0,0,0,0));d=ImageDraw.Draw(i);K=C('302018');c=[C('f0e0b8'),C('d8c090'),C('b09868'),C('806840')];r=[C('d05838'),C('983828')]
    d.polygon([(31,2),(32,2),(62,48),(56,54),(7,54),(1,48)],fill=K);d.polygon([(31,4),(32,4),(60,48),(55,52),(8,52),(3,48)],fill=c[1])
    d.polygon([(31,4),(3,48),(8,52),(20,52)],fill=c[0]);d.polygon([(32,4),(60,48),(55,52),(43,52)],fill=c[2])
    for q in((31,5,10,51),(31,5,15,52)):d.line(q,fill=c[1])
    for q in((32,5,53,51),(32,5,48,52)):d.line(q,fill=c[3])
    d.polygon([(31,16),(32,16),(43,52),(20,52)],fill=K);d.polygon([(31,20),(32,20),(40,52),(23,52)],fill=C('181010'));d.polygon([(31,16),(20,52),(25,52),(30,26)],fill=c[2]);d.polygon([(32,16),(43,52),(38,52),(33,26)],fill=c[3])
    for x in range(4,60,8):
        y=48-abs(31.5-x)*.0;
    d.line((3,46,17,46),fill=r[0]);d.line((46,46,60,46),fill=r[1]);d.line((4,44,17,44),fill=r[0]);d.line((46,44,59,44),fill=r[1]);d.line((31,0,31,6),fill=K);d.line((32,0,32,6),fill=c[3]);return rgba(i)
def bench():                                            # a work table with opened stones, 48 x 28
    i=Image.new('RGBA',(48,28),(0,0,0,0));d=ImageDraw.Draw(i);K=C('302018');w=[C('d8a868'),C('b07840'),C('805030')]
    for x in(3,40):d.rectangle((x,14,x+4,27),fill=K);d.rectangle((x+1,14,x+3,26),fill=w[2])
    d.rectangle((0,5,47,17),fill=K);d.rectangle((1,6,46,12),fill=w[0]);d.rectangle((1,13,46,16),fill=w[1]);d.line((1,9,46,9),fill=w[1])
    for x,v in((5,('f0d8f8','9860c8')),(16,('f8c8e0','d05090')),(35,('f8e8a0','e09030'))):d.ellipse((x,2,x+9,10),fill=K);d.ellipse((x+1,3,x+8,9),fill=C('908888'));d.ellipse((x+2,4,x+7,8),fill=C(v[1]));d.point((x+4,5),fill=C(v[0]));d.point((x+5,6),fill=C(v[0]))
    d.line((27,10,32,5),fill=w[2],width=2);d.rectangle((29,2,33,5),fill=K);d.rectangle((30,3,32,4),fill=C('c0c8d0'));return rgba(i)
def pit():                                              # a dig, 48 x 32
    i=Image.new('RGBA',(48,32),(0,0,0,0));d=ImageDraw.Draw(i);K=C('302018')
    d.ellipse((0,4,47,31),fill=C('806840'));d.ellipse((2,5,45,28),fill=K);d.ellipse((4,9,43,28),fill=C('583820'));d.ellipse((8,15,39,28),fill=C('805030'))
    d.line((30,0,30,20),fill=K,width=3);d.line((36,0,36,20),fill=K,width=3);d.line((30,1,30,19),fill=C('d8a868'));d.line((36,1,36,19),fill=C('d8a868'))
    for y in(3,8,13,18):d.line((31,y,35,y),fill=C('b07840'));d.line((31,y+1,35,y+1),fill=K)
    for x,y in((12,20),(18,24),(24,18)):d.rectangle((x,y,x+2,y+1),fill=C('908888'))
    return rgba(i)
def fire():
    i=Image.new('RGBA',(16,20),(0,0,0,0));d=ImageDraw.Draw(i);K=C('302018');d.ellipse((0,10,15,19),fill=K);d.ellipse((2,11,13,17),fill=C('583820'));d.polygon([(3,15),(6,6),(7,9),(9,1),(11,7),(13,14),(8,17)],fill=C('d05838'));d.polygon([(5,15),(7,9),(9,6),(11,13),(8,16)],fill=C('e09030'));d.polygon([(7,15),(8,10),(10,14)],fill=C('f8e8a0'))
    for x,y in((0,13),(3,16),(8,17),(12,14)):d.rectangle((x,y,x+3,y+2),fill=C('908888'));d.line((x,y,x+3,y),fill=C('c0c8d0'))
    return rgba(i)
ART['ctent']=tent();ART['bench']=bench();ART['pit']=pit();ART['cfire']=fire();ART['cwood']=A(1420,248,1448,276);ART['chop']=A(1384,300,1408,324) if 0 else A(1374,280,1396,305)
k.colors(P_CAMP,[ART[a] for a in('ctent','bench','pit','cfire','cwood','chop')])
