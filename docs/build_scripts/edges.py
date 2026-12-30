import sys;sys.argv=['x']
exec(open('/home/claude/w/walk.py').read().split("if __name__=='__main__'")[0])
LP=R+'data/layouts/layouts.json';raw=open(LP,newline='').read();l=LAY[J['OldaleTown']['layout']]
d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(-1,50);l['height']=42
d=d if d.shape[0]==42 else np.concatenate([d,d[34:37],d[34:36]]);ex=d[37:].copy();ex=((ex&0x3ff)|0x3400).astype(np.uint16);ex[:,22:25]=(ex[:,22:25]&0x3ff)|0x3000;d[37:]=ex
d.astype('<u2').tofile(R+l['blockdata_filepath'])
i=raw.index('"id": "'+l['id']+'"');k=raw.index('"height": ',i);assert k-i<300;raw=raw[:k]+'"height": 42'+raw[k+12:];open(LP,'w',newline='').write(raw)
m=Map(J['OldaleTown']['layout']);used={int(v)&1023 for v in d.ravel()};fr=[q for q in range(1016,512,-1) if q not in used and not m.S.meta[(q-512)*12:(q-512)*12+12].any()][:2] or [q for q in range(1016,512,-1) if q not in used][:2]
P=lambda q:m.P.meta[q*12:q*12+12]
for q,(ba,cr) in zip(fr,((145,129),(146,130))):
    e=np.zeros(12,'<u2');e[0:4]=[0x9001,0x9002,0x9003,0x9004];e[4:8]=P(ba)[4:8];e[8:12]=P(cr)[8:12];m.S.meta[(q-512)*12:(q-512)*12+12]=e;m.S.attr[q-512]=0
m.S.meta.astype('<u2').tofile(R+m.S.paths[0]);m.S.attr.astype('<u2').tofile(R+m.S.paths[1])
np.array([137|0x3400,138|0x3400,fr[0]|0x3400,fr[1]|0x3400],'<u2').tofile(R+l['border_filepath']);print('border tiles',fr)
def edit(n,f):
    p=R+f'data/maps/{n}/map.json';j=json.loads(open(p).read());f(j);open(p,'w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
def o(j):
    t=next(c for c in j['coord_events'] if c['script']=='MultiverseOldale_NorthClosed');j['coord_events']=[c for c in j['coord_events'] if c['script']!='MultiverseOldale_NorthClosed']+[dict(t,x=x,y=5) for x in(19,22,23,24,25,27,28,29,30)]
edit('OldaleTown',o)
def r(j):
    t=next(c for c in j['coord_events'] if c['script']=='MultiverseRoute101_ToOldale');j['coord_events']=[c for c in j['coord_events'] if c['script']!='MultiverseRoute101_ToOldale']+[dict(t,x=x,y=5) for x in(19,20,21,22,23,24,27)]
    b=next(c for c in j['object_events'] if 'BOY_2' in c['graphics_id'] and c['y']==4);b['x'],b['y']=28,9
    s=next(c for c in j['bg_events'] if c['y']==1);s['x'],s['y']=22,7
edit('Route101',r)
l=LAY[J['Route101']['layout']];d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(-1,43);print('spot',d[6:9,20:30]&1023,[hex(v) for v in d[1,19:21]])
