exec(open('sig.py').read())
g=int(sys.argv[1])
sb=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='gSaveBlock2Ptr'][0];b.wr(b.u32(sb)+8,bytes([g]))
b.flag(0x25,1);b.flag(badge,1);b.var(FS,5);b.var(VS,4);[b.flag(F_(f),1) for f in('FLAG_CALL_HARBOR','FLAG_MISSION_PLATFORM_ACTIVE','FLAG_SIGNAL_BUOY_1','FLAG_SIGNAL_BUOY_2','FLAG_SIGNAL_BUOY_3')]
b.var(0x40FB,1);cmd(0xBEE3);cmd(0xBEE1,65,60)
b.warp('Tidehaven_HarborOffice',10,8,240);b.tap('UP',4,20);b.tap('A',4,40);say(every=4);st('engineer')
b.warp('NebulaneBase_HQ',8,8,240);st('hq')
P=[x for x in b.objs()][:6];print(P)
import json as J
q=J.load(open('/home/claude/repo/data/maps/NebulaneBase_HQ/map.json'))['object_events'][0];print(q['x'],q['y'],q['script'])
b.warp('NebulaneBase_HQ',q['x'],q['y']+1,240);b.tap('UP',4,20);b.tap('A',4,40);say(90,every=9);st("prof");b.step(60);cap()
b.warp('OldaleTown',24,20,300)
for i in range(330):
    b.tap('LEFT' if i%2 else 'RIGHT',16,4)
    if b.lock:break
st('steps %d'%i);say(every=3);st('friend call',);print('flag',b.flag(F_('FLAG_CALL_FRIEND')))
b.warp('SignalPlatform',14,1,300);b.step(60);cap();go('UP',1);b.step(40);cap();go('UP',2);b.step(40);cap();st('seam')
b.warp('SignalPlatform',33,2,300);go('UP',1);b.step(40);cap();st('seam right')
b.warp('SignalPlatform',28,18,300);b.step(200);cap();b.step(28);cap()
sheet('/tmp/fr/g5_%d.png'%g,c=6,z=1)
