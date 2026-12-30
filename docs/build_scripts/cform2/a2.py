from draw import *
STAR=('..1..','.171.','17771','.171.','..1..')
def star(c,x,y,q=STAR):
    for j,r in enumerate(q):
        for i,v in enumerate(r):
            if v!='.':c.z[y+j,x+i]=int(v,16)
# ---------- LOOMI: night-coloured, the third eye open, its ribbons are coming apart into crystal
c=C('loomi',{1:6,2:1,3:4,4:3,5:8,6:10,7:2,14:1})
c.z[(c.src==5)&(yy>33)]=9;c.z[(c.src==6)&(yy>33)&(yy<41)]=7
for y,r in enumerate(('.8888.','899998','89aa98','897798','8a77a8','.8888.')):          # the eye
    for x,v in enumerate(r):
        if v!='.':c.z[28+y,29+x]=int(v,16)
for lo,hi,v in((44,48,3),(49,52,12),(53,64,12)):
    m=((xx<27)|(xx>38))&(yy>=lo)&(yy<=hi)|(yy>=57)&(yy>=lo)&(yy<=hi);c.z[m&(c.z==4)]=13 if v==12 else 4;c.z[m&(c.z==3)]=v;c.z[m&(c.z==2)]=11 if v==12 else 2;c.z[m&(c.z==10)]=9
for a,b in(((14,52),(22,49)),((40,51),(49,54)),((25,55),(26,64)),((36,56),(39,64))):           # gaps
    i=Image.new('L',(64,64));ImageDraw.Draw(i).line([a,b],fill=1,width=2);c.z[np.array(i)>0]=0
c.z[((xx<26)&(yy>=44))|((xx>39)&(yy>=44))|((yy>=56))]=0;reline(c,(26,44,40,57));c.z[45:49,26]=[1,1,1,1]
cres(c,17,53,165,9,4,62);cres(c,48,53,15,9,4,62);cres(c,33,62,90,7,3.4,58)
round_(c,32,34,12,9,(yy>=26)&(yy<43));eyes(c,((25,35),(35,35)));c.px(7,(27,30),(38,30),(35,50),(30,48))
c.crack([(33,46),(32,49),(33,51),(32,54)],9,[(32,49)])
# broken crown over the head
c.z[21:26][c.z[21:26]>0]=0
c.shard((33,24),(33,13),6);c.shard((25,24),(22,17),4);c.shard((41,24),(44,17),4)
c.z[45:52,38:42]=0;reline(c,(26,44,40,57))
save('loomi',c,['140c28','281c54','4c4090','8878d0','c8c0f8','0c0818','f8f8f8','900c80','f048b8','f8b0e8','107080','30c0c0','b0f8e8','000000','000000'])
# ---------- SYNAREL: the ear-wings opened into two galaxies
c=C('synarel',{1:6,2:1,3:4,4:3,5:8,6:10,7:2,8:10,9:9,12:10,13:3,14:1})
c.z[(c.src==5)&(yy>30)]=9
for y,r in enumerate(('.8888.','899998','89aa98','897798','8a77a8','.8888.')):
    for x,v in enumerate(r):
        if v!='.':c.z[23+y,29+x]=int(v,16)
inner=lambda m:nd.binary_erosion(m,nd.generate_binary_structure(2,1))
wing=(yy>=28)&(yy<=39)&((xx<24)|(xx>39))&(c.src>0)
for sgn in(-1,1):
    X=32+sgn
    B=lambda a,b,c_,d:[tuple(a[k]*(1-t)**3+3*b[k]*t*(1-t)**2+3*c_[k]*t*t*(1-t)+d[k]*t**3 for k in(0,1)) for t in np.linspace(0,1,24)];S=lambda *p:[(32+sgn*x,y) for x,y in p]
    P=B(*S((8,39),(8,27),(18,22),(29,13)))+B(*S((29,13),(34,29),(27,42),(8,39)));m=c.mask(P);o=np.zeros((64,64),int);cx,cy=32+sgn*20,30
    dx,dy=(xx-cx)*sgn,yy-cy;u=dx*.72-dy*.69;v=dx*.69+dy*.72;r=np.hypot(u/1.5,v);th=np.arctan2(v,u/1.5);sp=np.cos(2*th-r*1.15)
    o[m]=6;o[m&(sp>.1)&(r<8.5)]=8;o[m&(sp>.6)&(r<8)]=9;o[m&(r<2.7)]=10;o[m&(r<1.4)]=7;e=m&~inner(m);o[e]=12;o[e&(yy<27)]=13;o[e&(yy>34)]=11
    if sgn<0:c.z[wing&(xx<32)]=0;c.lay(o,1,True)
    else:c.z[wing&(xx>32)]=0;c.lay(o,1,True)
for x,y in((6,21),(9,24),(19,29),(15,38),(58,21),(55,24),(45,29),(49,38)):c.z[y,x]=7
c.z[(yy>=42)&(yy<=54)&((xx<24)|(xx>38))&(c.z==4)]=13;m=(yy>=42)&(yy<=55)&((xx<24)|(xx>38));c.z[m&(c.z==3)]=12;c.z[m&(c.z==2)]=11
m=(yy>=57);c.z[m&(c.z==4)]=13;c.z[m&(c.z==3)]=12;c.z[m&(c.z==2)]=11
c.z[(yy>=53)&(xx>25)&(xx<41)|(yy>=57)]=0;reline(c,(28,46,40,54));cres(c,33,62,75,11,4.4,62)
c.z[17:22][:,28:38]=0;round_(c,32,31,10,8,(yy>=22)&(yy<39)&(xx>21)&(xx<43));eyes(c,((25,30),(35,30)));c.z[33:35,31:34]=[[4,4,4],[4,3,3]];c.shard((32,20),(32,6),7);c.shard((26,20),(23,12),4);c.shard((38,20),(41,12),4)
c.crack([(33,41),(32,44),(33,47),(32,51)],9,[(32,44),(33,48)]);c.px(7,(29,43),(36,42),(26,27),(38,26))
c.z[50:54,35:40]=0;reline(c,(28,48,40,54))
save('synarel',c,['140c28','281c54','4c4090','8878d0','c8c0f8','0c0818','f8f8f8','900c80','f048b8','f8b0e8','107080','30c0c0','b0f8e8','000000','000000'])
if __name__=='__main__':
    import a1;show([a1.R['kindrake'],a1.R['murklume'],R['loomi'],R['synarel']],'/tmp/fr/a1.png',13,2)
