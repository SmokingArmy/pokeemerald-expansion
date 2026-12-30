exec(open('sea1.py').read().split("if __name__")[0])
for n,x,y in(('PokemonCenter',7,6),('Mart',4,6),('House1',4,6),('House2',4,6),('House3',4,6),('House4',4,7),('HarborOffice',5,8),('HarborOffice',12,9),('Lighthouse',5,6)):b.warp('Tidehaven_'+n,x,y,260);snap(n)
sheet('/tmp/fr/s3.png',3)
# doors both ways
for k,(x,y) in dict(pc=(27,16),mart=(33,16),A=(14,17),B=(55,17),C=(15,30),D=(56,29),harbor=(44,31),light=(59,42)).items():
    b.warp('Tidehaven',x,y+1,260);b.tap('UP',16,8);b.step(200);m=b.map,b.pos;b.tap('DOWN',16,8);b.tap('DOWN',16,8);b.step(220);print(k,m,'->',b.map,b.pos,(x,y+1))
