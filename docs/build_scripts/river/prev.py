from town import *
palette(9,['bridge']);palette(10,['willow']);palette(12,['tent','sun3','logs','stump','soilA','wheat','fence','fl4','fl5','fl6','fire'])
for k,g in(('wheatS',12),('sunS',12),('fh3',12)):POOL.lock[k]=[g]
r,_,_=route();r.finish();POOL.pals[11]=GOLD.copy();valley(r);show(r,'/tmp/fr/r4.png');print('tiles left',len(POOL.free),'blocks',len(pt.FS))
print('seam',[(x,y,int(r.d[y,x])&1023) for y in range(HH) for x in range(9) if (int(r.d[y,x])&1023)>=512 and (int(r.d[y,x])&1023) not in pt.KS])
