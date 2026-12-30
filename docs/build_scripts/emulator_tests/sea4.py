exec(open('story1.py').read().split("for g in(0,1):")[0])
exec(open('sea1.py').read().split("def snap")[0].split("b.flag(0x860,1)")[1])
def snap(t):b.step(20);cap();print(t,b.map,b.pos,'beacon',b.var(0x4091))
def talk(n=14,yes=True):
    for i in range(n):
        b.tap('A',4,26)
        if i in(3,6):cap()
def adv(n=30):
    for i in range(n):
        b.step(20)
        if not b.lock:break
        b.tap('A',4,20)
b.flag(0x860,1);b.flag(F_('FLAG_CHAPTER1_COMPLETE'),1)
b.warp('Tidehaven_HarborOffice',5,6,260);b.tap('UP',4,20);b.tap('A',4,60);snap('ask');adv(40);snap('asked')
b.warp('Route103Coast',44,24,260);snap('crate');b.tap('RIGHT',4,20);b.tap('A',4,60);snap('c1');adv(40);snap('got')
b.warp('Tidehaven_Lighthouse',5,4,260);b.tap('UP',4,20);b.tap('A',4,60);snap('keeper');adv(60);snap('lit')
b.warp('Tidehaven_HarborOffice',5,6,260);b.tap('UP',4,20);b.tap('A',4,60);snap('thanks');adv(60);snap('paid')
b.warp('Tidehaven',25,44,260);b.tap('DOWN',4,20);b.tap('A',4,60);snap('fisher');adv(60);snap('rod')
b.warp('Tidehaven_House2',7,5,260);b.tap('UP',4,20);b.tap('A',4,60);snap('kid');adv(40)
b.warp('Tidehaven',26,25,260);b.tap('UP',4,20);b.tap('A',4,80);snap('stall');b.tap('A',4,120);snap('shop')
sheet('/tmp/fr/s4.png')
