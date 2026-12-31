import os,sys # MATCH: a state only fits the ROM it was made with
os.environ.setdefault('ROMX','/home/claude/emu/keep.gba');os.environ.setdefault('SYMX','/home/claude/emu/keep.sym')
import sys
IN,OUT=sys.argv[1:3];TODO=sys.argv[3:]
exec(open('ch1.py').read().replace("'n0.st'","'"+IN+"'").split("ships()\ndo(")[0])
ships();CV=lambda:(b.var(V['VAR_CROWN_STATE']),b.var(V['VAR_LEAGUE_STATE']))
P(b.map,b.pos,CV())
for t in TODO:
    k,m,*r=t.split(':')
    if k=='go':w=walk(lambda q,x,y:q==m)
    elif k=='at':w=walk(lambda q,x,y:(q,x,y)==(m,int(r[0]),int(r[1])))
    elif k=='do':
        j=world.load(m)['j'];o=[(kk,o) for kk in('object_events','bg_events','coord_events') for o in j[kk] if o.get('script')==r[0]][0]
        w=do(m,dict(object_events='obj',bg_events='bg',coord_events='step')[o[0]],o[1]['x'],o[1]['y'],r[0])
    elif k=='warp':b.warp(m,int(r[0]),int(r[1]),120);b.step(60);w=1
    elif k=='cw':
        t_=(m,int(r[0]),int(r[1]));used=[]
        for n in range(8):
            w=walk(lambda q,x,y:(q,x,y)==t_)
            if w:break
            for c in((11,11),(11,42),(69,55)):
                if used and used[-1]==c:continue
                if walk(lambda q,x,y:(q,x,y)==('CorruptedWorld',c[0],c[1]+1)):b.tap('UP',3,12);b.tap('A',4,60);scene();b.step(40);used.append(c);P('console',c);break
            else:
                if used:used=[];continue
                break
    elif k=='mv':w=[b.move(q) for q in r]
    elif k=='flags':P([(f,b.flag(FL[f])) for f in FL if f.startswith(m)]);w=1
    elif k=='tap':
        for q in r:b.tap(q,4,20)
        w=1
    b.step(60);scene();P(t[:60],'->',w,b.map,b.pos,CV());b.img().save('/tmp/fr/d.png');save(OUT)
