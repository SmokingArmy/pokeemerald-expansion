from lib import *
def strip(x,y,w,ang,L=200):return AF.rotate(Polygon([(x-L,y-w/2),(x+L,y-w/2),(x+L,y+w/2),(x-L,y+w/2)]),ang,origin=(x,y))
def bandcut(x,y,rx,w,ang,bend=.35):  # curved band around a limb
    o=ell(x,y,rx,rx*bend);u=AF.translate(o,0,-w/2);d=AF.translate(o,0,w/2);low=Polygon([(x-rx*2,y),(x+rx*2,y),(x+rx*2,y+400),(x-rx*2,y+400)])
    g=unary_union([d.intersection(AF.translate(low,0,w/2)),Polygon([(x-rx,y-w/2),(x+rx,y-w/2),(x+rx,y+w/2),(x-rx,y+w/2)])]).difference(u.union(Polygon([(x-rx,y-w/2-200),(x+rx,y-w/2-200),(x+rx,y-w/2),(x-rx,y-w/2)])))
    return AF.rotate(g,ang,origin=(x,y))
def band(A,limbs,x,y,rx,w,ang,bend=.35):
    b=bandcut(x,y,rx*1.25,w,ang,bend);k=limbs.buffer(3);g=b.intersection(k);A.raw(bandcut(x,y,rx*1.25,w+13,ang,bend).intersection(k),1);A.raw(g,11);h=AF.translate(limbs,limbs.length*0-rx*.75,-2);A.raw(g.intersection(AF.translate(limbs,-rx*1.0,0)),12)
def galaxy(A,g,d=16,stars=()):
    A.line(g);A.raw(g,8);a=AF.translate(g,-d*.7,-d*.8).intersection(g);A.raw(a,9);b=g.buffer(-d*.75);b=b.difference(AF.translate(b,d*.9,d*1.0));A.raw(b,10)
    for x,y,r in stars:A.raw(star(x,y,r,.3),7)
def eye(A,g,px,py,r,lid):
    A.line(g,7);A.raw(g,14);A.raw(g.difference(AF.translate(g,0,-10)),13);A.raw(ell(px,py,r*.5,r).intersection(g),1);A.raw(Point(px-r*.22,py-r*.35).buffer(r*.27).intersection(g),7);A.line(lid,0);
def core(A,x,y,r):
    A.line(Point(x,y).buffer(r),7);A.raw(Point(x,y).buffer(r),8);A.raw(Point(x-2,y-2).buffer(r*.78),9);A.raw(star(x,y,r*.95,.36),12);A.raw(star(x,y,r*.72,.38),7);A.raw(Point(x,y).buffer(r*.24),15)
def tail_star(A,x,y,s=1,rot=-22):
    def ri(k):return ringp(x,y,(96+k)*s,(33+k)*s,(13+2*k)*s,rot)
    A.line(ri(0));A.raw(ri(0),13)
    A.line(Point(x,y).buffer(50*s));A.raw(Point(x,y).buffer(50*s),8);A.raw(Point(x-7*s,y-8*s).buffer(41*s),9);A.raw(Point(x-12*s,y-13*s).buffer(29*s),10)
    A.raw(star(x,y,42*s,.3),12);A.raw(star(x,y,32*s,.32),7);A.raw(Point(x,y).buffer(8*s),15)
    half=AF.rotate(Polygon([(x-300,y+3),(x+300,y+3),(x+300,y+300),(x-300,y+300)]),rot,origin=(x,y))
    fr=ri(0).intersection(half);A.raw(ri(0).buffer(A.ow*.8).intersection(half),1);A.raw(fr,14);A.raw(fr.intersection(Point(x-62*s,y+36*s).buffer(34*s)),7)
def front(ow=9,stars=True,back=False,sp=False):
    A=Art(ow);T=lambda i:A.L.__setitem__(slice(i,None),[(AF.scale(g,1.0 if sp else .88,1.0 if sp else .88,origin=(440,420)),c) for g,c in A.L[i:]])
    def tail():
        P=[(530,660,32),(630,745,30),(750,745,25),(826,665,20),(836,565,16),(874,440,9)]
        if back:P[0]=(494,668,34)
        k0=len(A.L);tl=limb(P);A.part(tl,BODY,16)
        if back:A.raw(Point(486,655).buffer(33),3)
        g=tl.intersection(Polygon([(700,0),(1100,0),(1100,672),(700,672)]));A.raw(tl.intersection(Polygon([(700,660),(1100,660),(1100,686),(700,686)])),1);galaxy(A,g,13);band(A,tl,822,674,23,20,-28)
        tail_star(A,884,372,1.12 if sp else .98)
        if sp:A.L[k0:]=[(AF.translate(g,-34,-14),c) for g,c in A.L[k0:]]
    if not back:tail()
    i0=len(A.L)
    # far ear
    A.part(bez('M 388 214 C 372 150 318 78 226 34 C 222 118 262 206 344 268 Z'),BODY,16)
    A.raw(bez('M 366 214 C 346 158 304 108 250 72 C 254 134 286 194 342 236 Z'),8);A.raw(bez('M 350 200 C 332 156 300 120 266 98 C 272 142 298 182 338 214 Z'),9)
    T(i0)
    # far arm and star
    a=limb([(385,488,27),(312,528,23),(246,500,18),(208,446,16)]);A.part(a,BODY,14)
    for q in ([(204,440,14),(168,420,10),(146,388,4)],[(206,436,14),(196,392,10),(180,356,4)],[(216,440,13),(240,408,9),(240,372,4)]) if not sp else ([(204,446,17),(172,416,14),(152,376,7)],[(212,446,17),(226,408,14),(226,364,7)]):galaxy(A,limb(q),9)
    galaxy(A,limb([(222,470,18),(206,440,18)]),10);band(A,a,228,482,19,17,140)
    # far leg folded up
    f=limb([(462,650,50),(376,672,44),(352,728,29),(398,786,18)]);A.part(f,BODY,18)
    k=limb([(394,776,18),(376,820,20),(322,846,17),(276,842,7)]);galaxy(A,k,14);f2=limb([(368,760,22),(398,786,19)]);band(A,f.union(k),386,772,20,17,-38)
    # torso
    b=blob([(385,455),(450,430),(520,455),(540,520),(520,580),(556,640),(536,700),(478,712),(432,680),(418,600),(388,530)]);A.part(b,BODY,24)
    if not back:A.raw(blob([(402,500),(440,480),(470,520),(470,600),(484,660),(470,690),(444,668),(432,600),(406,545)]),4);A.raw(blob([(410,510),(430,500),(440,545),(446,610),(456,655),(442,640),(436,598),(414,548)]),5)
    # near leg: big thigh, cat hock, long foot
    n=limb([(528,642,58),(484,740,45),(512,806,27),(560,852,18)]);A.part(n,BODY,22);A.raw(ell(536,618,40,30),3)
    k=limb([(554,840,18),(552,892,21),(500,934,18),(440,944,7)]);galaxy(A,k,15);band(A,n.union(k),547,840,22,18,-40)
    t=ringp(526,690,27,34,12,18);A.line(t,5);A.raw(t,11);A.raw(t.intersection(Polygon([(480,640),(522,640),(505,740),(480,740)])),12)
    # near arm swept back
    a=limb([(515,492,32),(598,548,27),(660,560,20),(702,520,16)]);A.part(a,BODY,15)
    for q in ([(706,516,14),(752,512,10),(784,532,4)],[(704,508,14),(746,482,9),(782,480,4)],[(694,506,13),(706,466,9),(732,440,4)]):pass
    # core and mane
    if not back:core(A,420,566,32)
    m=bez('M 300 470 C 322 440 352 424 400 420 C 450 414 520 404 560 380 C 604 366 652 330 672 282 C 690 330 680 372 650 402 C 690 392 730 398 768 366 C 764 424 726 462 676 466 C 700 478 716 498 748 500 C 700 532 640 524 590 500 C 560 520 520 532 486 520 C 470 536 440 540 410 522 C 380 530 340 520 322 500 C 300 506 278 498 262 476 C 276 480 290 478 300 470 Z')
    galaxy(A,m,24,((360,474,13),(470,478,10),(560,456,15),(640,440,9),(596,418,7)));A.raw(limb([(330,484,2),(400,496,5),(470,492,6),(560,470,5),(650,420,2)]),14)
    # hand over the mane
    galaxy(A,limb([(676,552,19),(702,522,19)]),11);band(A,a,672,554,21,18,58)
    for q in ([(704,524,15),(750,528,11),(784,552,4)],[(706,514,15),(752,496,10),(790,506,4)],[(698,508,14),(716,470,10),(744,452,4)]) if not sp else ([(684,540,18),(716,560,15),(736,596,7)],):galaxy(A,limb(q),9)
    if back:
        A.raw(limb([(478,520,3),(486,560,9),(500,610,10),(520,660,4)]),4)
        for x,y in((484,556),(497,604)):A.line(ell(x,y,9,13,-8),3);A.raw(ell(x,y,9,13,-8),11)
        A.raw(m.intersection(AF.translate(m,30,46)),8);A.raw(m.intersection(AF.translate(m,-10,-34)),9);A.raw(m.buffer(-14).intersection(AF.translate(m,-16,-64)),10)
        for x,y,r in((380,466,14),(480,456,11),(560,470,16),(640,420,11),(520,500,8)):A.raw(star(x,y,r,.3),7)
        tail()
    i1=len(A.L)
    # near ear
    A.part(bez('M 470 214 C 500 140 590 62 742 26 C 734 128 672 222 554 286 Z'),BODY,20)
    A.raw(bez('M 522 214 C 552 154 616 100 704 70 C 688 140 634 202 556 246 Z'),8);A.raw(bez('M 552 204 C 582 158 632 118 686 94 C 670 142 624 188 566 222 Z'),9);A.raw(bez('M 592 178 C 612 152 642 130 670 114 C 660 140 632 166 600 188 Z'),10)
    if back:
        for e,x,y,an in((bez('M 470 214 C 500 140 590 62 742 26 C 734 128 672 222 554 286 Z'),628,136,48),(bez('M 388 214 C 372 150 318 78 226 34 C 222 118 262 206 344 268 Z'),290,128,-38)):
            A.part(e,BODY,20);q=strip(x,y,26,an).intersection(e);A.raw(strip(x,y,44,an).intersection(e),1);A.raw(q,11);A.raw(q.intersection(AF.translate(q,-34,0)),12)
    # head
    A.part(bez('M 318 300 C 312 222 372 178 450 180 C 534 184 586 236 576 306 C 570 330 594 344 622 350 C 586 384 540 380 512 372 C 486 392 454 404 424 408 C 398 408 376 392 356 370 C 334 348 320 326 318 300 Z'),BODY,24)
    A.raw(bez('M 356 370 C 376 392 398 408 424 408 C 454 404 486 392 512 372 C 480 380 452 380 430 372 C 404 384 378 380 356 370 Z'),4)
    if not back:
        r=ringp(414,238,24,32,11,-8);A.line(r,5);A.raw(r,11);A.raw(r.intersection(Polygon([(380,190),(414,190),(408,290),(380,290)])),12);A.raw(ell(414,238,8,14,-8),14)
        eye(A,bez('M 420 344 C 440 326 492 304 544 270 C 546 318 514 356 464 360 C 444 360 428 354 420 344 Z'),474,330,28,limb([(410,342,3),(470,306,8),(552,262,5)]))
        eye(A,bez('M 390 344 C 384 326 362 306 330 284 C 332 322 352 354 374 358 C 384 358 390 352 390 344 Z'),364,332,24,limb([(398,344,3),(368,308,7),(324,274,4)]))
        A.raw(limb([(396,388,2),(410,391,3.2),(436,384,2)]),1)
    else:
        A.raw(bez('M 356 370 C 376 392 398 408 424 408 C 454 404 486 392 512 372 C 480 330 400 330 356 370 Z'),2)
        A.raw(bez('M 372 236 C 392 206 430 196 470 200 C 440 212 410 226 388 256 Z'),4)
    T(i1)
    if stars:
        for x,y,r,c in((176,304,42,14),(150,560,15,15),(690,215,16,15),(655,880,20,15),(215,690,13,14),(940,600,13,14)):A.line(star(x,y,r,.3),5);A.raw(star(x,y,r,.3),c)
        A.raw(star(176,304,27,.34),7)
    return A
def shot(A,W=1040):return smooth(A.draw(W*3,3000,3),3)
def sprite(A,W=960,k=16,n=64):
    sc=n*k/W;return pixel(A.draw(n*k,n*k,sc,-104,W-972),k,{0:.9,1:.95,11:1.5,14:1.4,7:1.5,15:1.6})
if __name__=='__main__':
    W=Image.new('RGB',(2080,1800),(255,255,255));W.paste(shot(front()),(0,0));W.paste(shot(front(back=True)).transpose(0),(1040,0))
    for i,b in enumerate((False,True)):
        p=sprite(front(12,False,b,True));p=p[:,::-1] if b else p;W.paste(Image.fromarray(np.array(PAL,np.uint8)[p]).resize((768,768),0),(100+i*1040,1010));np.save(f'b{i}.npy',p)
    W.save('/tmp/fr/nx.png')
