# ---- the last pillar: the house with the golden wings, and nothing around it but air
A=blob(18,18,14,10.6,34,.045);ground(A,fall=190)
road(way([(9,8),(9,16),(12,21.4),(18,22.4)],1.2)|way([(18,17),(18,24)],1.6)|blob(18,23,5.4,2.1,61,.04))
bridge(8,1,10,10);P.g[:16,8*16-2:10*16+2]=P.g[32:48,8*16-2:10*16+2];P.ga[:16,8*16:10*16]=1;P.ga[:32,8*16:10*16]=1;P.g[16:32,8*16-2:10*16+2]=P.g[32:48,8*16-2:10*16+2];BR[0,8:10]=1;P.ga[:32,8*16-6:8*16]=0;P.ga[:32,10*16:10*16+6]=0
GYM=even(sh(634,293,727,395,2));DOORS={}
def house(k,x,by,dx):h,w=k[1].shape;put(k,x*16,by*16,over=(h-40)//8*8,foot=w-44,sw=w-30);DOORS['GYM']=(dx,by-1);DOORS['GYM2']=(dx+1,by-1)
house(GYM,18,18,17)
for x,y in((27.6,14),(6.4,20),(29,20.5),(25,26.6) ):put(PINE,x*16,y*16,over=38,foot=14)
for i,x,y in((1,11,25.6),(1,30,17)):boulder(i,x,y)
heath(blob(25,22.6,3,1.2,43),3);heath(blob(12,13,2,1.1,45),5)
