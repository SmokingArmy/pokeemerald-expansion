from draw import *
# ---------- KINDRAKE: its fire went out and came back as a small star; wings of broken sky
c=C('kindrake',{1:1,2:3,3:12,4:0,5:9,6:7,7:4,8:2,9:13,10:11,11:0,13:1,14:5})
c.z[c.src==4]=0
c.z[34:49,38:49][np.isin(c.src[34:49,38:49],(3,4,9,10,11,13))]=0
c.z[22:36,20:32][np.isin(c.src[22:36,20:32],(3,9,10,13))&(np.mgrid[22:36,20:32][0]<35)]=0
for y in range(31,38):
    for x in range(26,32):
        if c.src[y,x] in(3,13):c.z[y,x]=9 if c.src[y,x]==3 else 8
# wings: three floating panes of night, lit along one edge
for a,b,w in(((40,41),(44,13),8),((44,42),(56,19),7),((47,44),(61,30),6)):c.shard(a,b,w,(6,2,3),1,True,.36,9)
c.px(7,(43,24),(51,29),(56,34),(41,33));c.px(10,(44,18),(54,24))
# horns
c.shard((27,32),(21,16),6,at=.4);c.shard((32,31),(31,19),5,at=.4)
# chest opened up
for y,x in zip(*np.nonzero(np.isin(c.src,(3,9,10,13))&(np.mgrid[:64,:64][0]>=43)&(np.mgrid[:64,:64][1]<37))):c.z[y,x]={3:9,9:10,10:8,13:1}[c.src[y,x]]
c.crack([(26,49),(27,51),(26,53),(29,55),(28,58)],9,[(27,51),(28,56)]);c.crack([(30,54),(33,53),(35,55)],9)
# tail star
o=np.zeros((64,64),int)
for x,y,k in((50,42,3),(57,50,3),(50,57,3),(44,44,2),(56,45,2),(55,56,2),(45,55,2)):
    for t in range(6):
        X,Y=round(50+(x-50)*(1+.0*t)*(t+3)/8),round(50+(y-50)*(t+3)/8);o[Y,X]=9
        if t<3 and k==3:o[Y,X+(y!=50)]=9;o[Y+(y==50),X]=9
c.lay(o,1);c.orb(50,50,4.3,(9,10,7),0)
c.px(1,(44,47),(43,46))
c.px(1,(37,34));c.px(8,(47,52),(47,51),(48,53),(52,53),(53,52),(53,51),(51,53),(49,53),(50,54))
save('kindrake',c,['100c20','201c40','383468','6468a8','c0c8f0','14102c','f8f8f8','8018a0','e040d8','f8a8f0','205890','40a8d8','b0f0f8','000000','000000'])
# ---------- MURKLUME: an eclipse behind the hood, sleeves empty, hands on their own
c=C('murklume',{1:6,2:1,3:3,4:12,5:11,6:10,7:9,8:8,9:4,10:2,13:11})
yy,xx=np.mgrid[:64,:64]
c.z[(c.src==6)&(yy>=48)&(yy<54)]=3;c.z[52:54,20:39][c.src[52:54,20:39]==6]=2
FL=('...1...','..171..','..17a1.','.17aa1.','17aaa91','1aaa991','.19981.','..111..')
def flame(X,Y,f=1):
    for j,r in enumerate(FL):
        for i,v in enumerate(r[::f]):
            if v!='.':c.z[Y+j,X+i]=int(v,16)
flame(13,46);flame(40,46,-1)
for x,y,q in((45,45,('.11.','1431','1321','.11.')),(48,50,('.1.','141','131','.1.')),(50,55,('.1.','131','.1.'))):
    for j,r in enumerate(q):
        for i,v in enumerate(r):
            if v!='.':c.z[y+j,x+i]=int(v)
d1=np.hypot(xx-28.5,yy-36.5);d2=np.hypot(xx-32.5,yy-40);o=np.zeros((64,64),int);k=(d1<18.3)&(d2>17.6);o[k]=9;o[k&(d1>16.2)]=10;o[k&(d1>17.3)&(xx+yy<52)]=7;o[k&(d2<18.8)]=8;c.lay(o,1,True)
c.px(7,(24,38),(33,46));c.px(10,(30,46))
c.px(7,(31,37))
save('murklume',c,['0c0818','241848','44307c','7058b0','c8b8f0','080410','f8f8f0','a84810','f09020','f8dc80','381438','702c5c','000000','000000','000000'])
if __name__=='__main__':show([R[k] for k in R],'/tmp/fr/a1.png',14,2)
