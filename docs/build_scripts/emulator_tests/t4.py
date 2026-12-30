import sys;sys.argv=['x','NONE0'];exec(open('warps.py').read().split("sel=sys")[0])
def tryk(m,x,y,keys):
    for k in keys:
        b.warp(m,x,y);b.settle();a=b.pos;b.step(30,(k,));b.step(180);print(m,(x,y),'on',a,k,'->',b.map,b.pos,'lock',b.lock);S.append(b.img())
tryk('DrescoCity_RedDoor_1F',1,1,('RIGHT','UP'));tryk('DrescoCity_RedDoor_1F',2,1,('LEFT',))
tryk('DrescoCity_RedDoor_2F',2,2,('LEFT','DOWN'));tryk('DrescoCity_RedDoor_2F',3,2,('LEFT',));tryk('DrescoCity_RedDoor_2F',2,3,('UP',))
tryk('DrescoCity_RedDoor_Lab',7,11,('DOWN',));tryk('DrescoCity_RedDoor_Lab',7,10,('DOWN',))
b.warp('DrescoCity_RedDoor_Lab',7,9);b.settle();
for i in range(4):b.move('DOWN');print(b.map,b.pos)
W=Image.new('RGB',(8*240,2*160))
for i,q in enumerate(S):W.paste(q,(i%8*240,i//8*160))
W.save('w.png')
