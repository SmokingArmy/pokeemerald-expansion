import traceback
BODY='''TOUR=False;o.clear()
def hop(down,marks):
    def c(s):
        if (s['scene'],s['t']) in marks:cap()
        return pilot(s)
    b.step(260);cap()
    for _ in range(down):b.tap('DOWN',4,12)
    cap();b.tap('A',4,2);r=flight(None,c)[0::2];b.step(200);cap();print(r,b.map,b.pos,'loc',V(0x40FD),V(0x40FE),'lock',b.lock)
MK={(0,40),(1,60),(3,60),(5,40),(5,150),(5,215)}|{(4,60)}
b.flag(0x26,1);b.flag(0x860,1);b.var(0x40FD,0)
b.warp('NebulaneBase_LaunchPad',12,14,150);b.step(16*2+10,('UP',));hop(2,MK)          # neon city
print(b.path((9,20)) if 0 else '')
def walk(l):
    for k,n in l:b.step(16*n+2,(k,));b.step(10)
walk([('DOWN',5),('LEFT',9),('UP',13),('RIGHT',9)]);cap();print(b.map,b.pos,b.lock);b.step(16*10,('UP',));b.step(150);cap();print('city',b.map,b.pos)
b.step(16*4,('UP',));b.step(20);cap();b.step(16*8,('DOWN',));b.step(150);cap();print('port',b.map,b.pos)
print('A');b.settle();b.warp('NeonCity_Port',15,17,150);b.step(16*3+8,('UP',));hop(0,MK)            # dresco
b.step(16*7,('DOWN',));b.step(150);cap();print('lab',b.map,b.pos);b.step(16*2,('DOWN',));b.step(10);cap();b.step(16*3,('UP',));b.step(170);cap();print('hangar',b.map,b.pos)
b.step(16*9,('UP',));hop(1,MK);b.step(30)
b.warp('NebulaneBase_HQ',21,7,150);b.step(30,('UP',));b.step(100);cap();print(b.lock)
'''
exec(open('trip.py').read().split("if __name__=='__main__'")[0])
try:exec(BODY)
except Exception:traceback.print_exc()
n=len(o);print(n);W=Image.new('RGB',(7*240,-(-n//7)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%7*240,i//7*160))
W.save('/tmp/fr/hop.png')
