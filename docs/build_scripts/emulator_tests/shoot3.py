exec(open('shoot2.py').read().split("cut('DrescoCity_RedDoor_Lab'")[0])
cut('GalaxyRoute',56,15,'gate')
for _ in range(7):
    if not b.move('UP') or b.map!='GalaxyRoute':break
b.step(150);b.settle();print(b.map,b.pos);b.mark('nebulane');b.step(40);to(D['PC'],70)
b.on=False;p=P['a'];b.warp('NebulaneBase',p[0],p[1]+4,200);b.settle();b.on=True;b.mark('pad');to(p);b.step(200);b.settle();print(b.pos);b.goto(D['HQ'],avoid=PS);b.tap('UP',4,30);b.tap('A',4,170);b.step(60);b.on=False
b.close();json.dump(dict(sr=b.sr,fps=b.fps,marks=b.marks),open('p3.json','w'));os.rename('f.mkv','p3.mkv');os.rename('f.pcm','p3.pcm')
