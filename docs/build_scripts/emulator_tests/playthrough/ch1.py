import sys;sys.argv=['x','n0.st','pbx','110']
exec(open('play.py').read().split("if __name__=='__main__'")[0])
world.SWA[('DrescoCity_RedDoor_2F',5,1)]=[('DrescoCity_RedDoor_Lab',7,11)]
def do(m,t,x,y,s=''):
    if not s:
        j=world.load(m)['j'];s=[o['script'] for k in('object_events','bg_events','coord_events') for o in j[k] if (o['x'],o['y'])==(x,y)][0]
    bad.clear();CNT.clear();r=use(m,t,x,y,s);P(s,r,b.map,b.pos);SHOTS.append(b.img());return r
ships()
do('EvermereLakeside','step',28,11)
P('south closed?',walk(lambda m,x,y:m=='Route103Coast'),b.map,b.pos)
for q in[o for o in world.load('DrescoCity_Gym')['j']['object_events'] if 'Trainee' in o['script']]+[o for o in world.load('DrescoCity_Gym')['j']['object_events'] if 'Leader' in o['script']]:do('DrescoCity_Gym','obj',q['x'],q['y'],q['script'])
j=world.load('DrescoCity_Gym')['j']
for k,t in(('object_events','obj'),('bg_events','bg')):
    for o in j[k]:
        if 'Anchor' in o['script']:do('DrescoCity_Gym',t,o['x'],o['y'],o['script']);break
P('badge',b.flag(FL['FLAG_BADGE01_GET']),'anchor',b.flag(FL['FLAG_MISSION_ANCHOR_DONE']))
do('NebulaneBase_HQ','obj',13,6)
j=world.load('EvermereLakeside')['j']
for o in j['bg_events']:
    if 'RiftSign' in o['script']:
        do('EvermereLakeside','bg',o['x'],o['y'],o['script'])
        if 'Pocket' in b.map:break
save('c1a.st')
j=world.load('EvermereRiftPocket')['j']
for k,t in(('object_events','obj'),('bg_events','bg')):
    for o in j[k]:
        if b.map=='EvermereRiftPocket':do('EvermereRiftPocket',t,o['x'],o['y'],o['script'])
b.step(100);scene();P(b.map,b.pos,dict(zip(order[:4],key())),'ch1',b.flag(FL['FLAG_CHAPTER1_COMPLETE']))
P('south',walk(lambda m,x,y:m=='Route103Coast'),b.map,b.pos);save('c1.st');sheet('/tmp/fr/c1.png')
