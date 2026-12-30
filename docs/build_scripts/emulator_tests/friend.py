exec(open('tide2.py').read().split("b.warp('Tidehaven_Gym',8,20,240)")[0])
g=int(sys.argv[1]);x=int(sys.argv[2]);sb=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='gSaveBlock2Ptr'][0];b.wr(b.u32(sb)+8,bytes([g]))
b.var(0x4021,0);b.warp('LittlerootTown_MaysHouse_2F' if g==0 else 'LittlerootTown_BrendansHouse_2F',5,5 if 0 else 7,240);snap('bedroom')
b.warp('Route103Coast',x,19,240);b.step(60);snap('r103');go('DOWN',2);b.step(70);cap()
for k in range(60):
    if not b.ow:break
    b.tap('A',4,50)
    if k%3==1 and b.ow:cap()
b.step(420);cap()
for k in range(250):
    if b.ow and not b.lock:break
    b.tap('A',4,24)
    if b.ow and k%5==0:cap()
snap('end');print('friend',b.var(0x40A1));b.warp('Tidehaven',45,18,200);snap('town')
sheet('/tmp/fr/f%d.png'%g)
