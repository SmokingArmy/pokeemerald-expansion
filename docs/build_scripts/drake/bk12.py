from bk import *
def comp(S,x0,y0,x1,y1,seed):
    a=np.array(S);ink=(np.abs(a.astype(int)-np.array(INK)).sum(2)<150)|(np.abs(a.astype(int)-np.array(BC)).sum(2)<70)
    l,n=label((a!=np.array(OUTSIDE)).any(2)&~ink);a[l!=l[seed[1],seed[0]]]=OUTSIDE;return Image.fromarray(a).crop((x0,y0,x1,y1))
def erase(im,x0,y0,x1,y1):a=np.array(im);a[y0:y1,x0:x1]=OUTSIDE;return Image.fromarray(a)
def b2():
    S=base();f=comp(S,720,385,862,556,(745,500));O=erase(S,668,520,862,720);O=erase(O,712,385,862,560);O=erase(O,390,700,860,887);d=ImageDraw.Draw(O)
    d.polygon([(545,500),(655,490),(640,560),(634,620),(690,720),(480,720),(530,610),(540,540)],fill=BC);d.line([(540,530),(546,575),(520,615)],fill=INK,width=6);d.line([(648,520),(634,570),(638,625)],fill=INK,width=6)
    d.polygon([(545,540),(562,560),(566,640),(540,690),(520,640),(546,590)],fill=BD)
    d.line([(588,560),(588,640)],fill=BD,width=7)
    O.paste(f,(716,400),Image.fromarray(((np.array(f)!=np.array(OUTSIDE)).any(2)*255).astype(np.uint8)))
    tail(O,[(590,655),(660,668),(730,648),(775,600),(784,540)],38,6);d=ImageDraw.Draw(O);d.polygon([(545,590),(632,590),(640,632),(600,680),(560,700),(530,680)],fill=BC)
    poly(d,[(618,618),(640,585),(700,592),(752,612),(672,628)],RC,6)
    d.polygon([(548,430),(604,430),(610,490),(548,490)],fill=BC);d.line([(548,452),(546,486)],fill=INK,width=5);d.line([(608,440),(612,486)],fill=INK,width=5)
    poly(d,[(498,476),(530,480),(560,486),(612,484),(704,446),(678,490),(588,572),(524,528)],RC,6)
    d.polygon([(588,566),(674,488),(650,490),(588,535)],fill=RD);O.save('/tmp/fr/bk2.png')
    return O,(404,200,404+464,200+472),58,59
def b1():
    S=base();f=comp(S,250,538,356,672,(270,630));O=erase(S,240,535,362,720);O=erase(O,40,800,362,887);d=ImageDraw.Draw(O)
    # head from behind
    a=np.array(O);O=Image.fromarray(a);d=ImageDraw.Draw(O)
    d.ellipse((130,498,196,574),fill=BC);d.polygon([(82,564),(146,560),(150,612),(112,612),(88,590)],fill=BC);d.line([(76,585),(98,604),(140,612)],fill=INK,width=5);d.rectangle((88,540,104,556),fill=BC)
    d.polygon([(110,625),(180,622),(200,660),(206,760),(110,790),(100,700),(104,650)],fill=BC);d.line([(196,650),(190,690),(200,722)],fill=INK,width=5);d.line([(104,640),(108,700)],fill=INK,width=5)
    d.polygon([(108,650),(120,660),(122,740),(108,740)],fill=BD);d.line([(152,650),(152,730)],fill=BD,width=7)
    O.paste(f,(252,540),Image.fromarray(((np.array(f)!=np.array(OUTSIDE)).any(2)*255).astype(np.uint8)))
    tail(O,[(150,748),(200,756),(252,738),(288,700),(301,648)],30,5);d=ImageDraw.Draw(O);d.polygon([(118,690),(186,690),(190,735),(170,770),(130,776),(112,750)],fill=BC)
    poly(d,[(150,618),(196,616),(238,652),(180,656)],RC,5);poly(d,[(148,618),(112,620),(92,654),(130,654)],RC,5);O.save('/tmp/fr/bk1.png')
    return O,(45,408,45+318,408+372),47,55
def mk(fn,fx,fy):
    O,bx,w,h=fn();o=torast(O,bx,w,h);yy,xx=np.indices(o.shape);fl=(xx<fx)&(yy>fy)&(yy<fy+26)&np.isin(o,[I('r'),I('o'),I('rl')]);return lineb(o,fl)
if __name__=='__main__':
    a=mk(b1,16,18);b=mk(b2,19,22);np.save('zb1.npy',a);np.save('zb2.npy',b);dump(a);dump(b);show([a,b],'/tmp/fr/t8.png',11)
