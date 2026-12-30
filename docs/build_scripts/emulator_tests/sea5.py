exec(open('story1.py').read().split("for g in(0,1):")[0])
exec(open('sea1.py').read().split("def snap")[0].split("b.flag(0x860,1)")[1])
def snap(t):b.step(20);cap();print(t,b.map,b.pos)
def fight(who):
    for n in range(500):
        if not b.ow and F(0) in ACT:cap();break
        b.tap('A',4,16) if b.ow else b.step(10)
    mash(200);print(who,b.map,b.pos,n,'lock',b.lock)
b.flag(0x860,1);b.flag(F_('FLAG_CHAPTER1_COMPLETE'),1);cmd(0xBEE3);cmd(0xBEE1,1590,60);[b.flag(0x867+q,1) for q in range(8)];b.step(20)
b.warp('Route103Coast',20,13,200);go('UP',2);fight('dale')
b.warp('Route103Coast',27,16,200);go('DOWN',3);b.step(60);fight('wren')
b.warp('Route103Coast',23,38,200);go('DOWN',4);fight('bram')
b.warp('Route103Coast',21,45,200);go('DOWN',1);fight('ollie')
b.warp('Route103Coast',40,12,200);go('UP',2);fight('finn')
# grass
b.warp('Route103Coast',15,31,200)
for i in range(60):
    b.tap('LEFT' if i%8<4 else 'RIGHT',16,2)
    if not b.ow:break
for _ in range(60):
    b.step(10)
    if F(0) in ACT:break
cap();print('wild',i);mash(120)
# board on the water
b.flag(F_('FLAG_HOVERBOARD'),1);b.warp('Route103Coast',40,29,200);snap('shore');go('RIGHT',1);snap('?')
for _ in range(4):go('RIGHT',1);print(b.pos,b.lock,end=' ')
b.tap('A',4,60);snap('a');
for _ in range(3):b.tap('A',4,40)
b.step(120);go('RIGHT',5);snap('water');go('DOWN',5);snap('water2')
sheet('/tmp/fr/s5.png')
