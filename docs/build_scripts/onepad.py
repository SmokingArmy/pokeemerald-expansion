from nbfix import *
RT=[(31,41),(41,25),(55,23),(66,15)]
for x,y in RT:
    i=int(d[y,x]&1023);assert ((d&1023)==i).sum()==1;g(i)[4:8]=0;AT[i>>9][i&511]=(AT[i>>9][i&511]&0xFF00)|en.index('MB_NORMAL')
for p,m in zip(ps,MT):m.tofile(p)
for p,m in zip(AP,AT):m.tofile(p)
p=R+'data/maps/NebulaneBase/map.json';m=json.load(open(p));w=[q for q in m['warp_events'] if (q['x'],q['y']) not in RT];assert len(w)==4
for q in w:q['dest_warp_id']=str(int(q['dest_warp_id'])//2)
m['warp_events']=w;json.dump(m,open(p,'w'),indent=2);print([(q['x'],q['y'],q['dest_warp_id']) for q in w])
