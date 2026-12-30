exec(open('sig.py').read())
b.var(0x40FB,1);b.wr(b.sb+0x490,struct.pack('<I',99999^0))
for m in('Tidehaven_Mart','DrescoCity_Mart','OldaleTown_Mart'):
    b.warp(m,2,3,240);b.tap('LEFT',6,20);b.tap('A',6,30)
    for k in range(5):b.step(50);cap();b.tap('A',6,20)
    for _ in range(6):b.tap('B',6,60)
    b.settle()
sheet('/tmp/fr/mart.png',c=5,z=1)
