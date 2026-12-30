# save/reload under the storm, seam walk with wild grass, mission page
src=open('lake4.py').read();exec(src[:src.index("b.warp('LittlerootTown',29,50)")])
b.warp('EvermereLakeside',22,2);b.settle()
for i in range(5):b.move('UP');b.step(6);cap()
for i in range(5):b.move('DOWN');b.step(6);cap()
b.warp('EvermereLakeside',29,33);b.settle()
for i in range(60):
    b.move('LEFT' if i%2 else 'RIGHT')
    if not b.ow:break
b.step(520);cap();print('wild',b.u32(SYM['gBattleEnvironment'])&255,i)
c=6;W=Image.new('RGB',(c*320,((len(o)+c-1)//c)*214))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((320,214),0),(i%c*320,i//c*214))
W.save('/tmp/fr/lk6.png')
