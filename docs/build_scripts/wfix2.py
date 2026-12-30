import sys;ARGS=sys.argv[1:];sys.argv=['x']
exec(open('/home/claude/w/rails.py').read().split("if __name__=='__main__'")[0])
def rd(l,root=R):return np.fromfile(root+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])
import subprocess
def old(l):return np.frombuffer(subprocess.run(['git','-C',R,'show','HEAD:'+l['blockdata_filepath']],capture_output=True).stdout,'<u2').reshape(l['height'],l['width'])
# put back cliff edges on Nebulane and the strip behind Bellin's hill house
for n,f in(('NebulaneBase',lambda x,y,i:i==52),('OldaleTown',lambda x,y,i:y<=1 and x<=19)):
    l=LAY[J[n]['layout']];d=rd(l);o=old(l);k=0
    for y in range(d.shape[0]):
        for x in range(d.shape[1]):
            if f(x,y,int(d[y,x])&1023) and d[y,x]!=o[y,x]:d[y,x]=o[y,x];k+=1
    d.astype('<u2').tofile(R+l['blockdata_filepath']);print(n,'put back',k)
# Route 101: the whole width of the road's ends works
l=LAY[J['Route101']['layout']];d=rd(l)
for x,y in[(q,0) for q in(17,18,19,20,24,25)]+[(q,48) for q in(15,16,17,21,22)]:
    d[y,x]=(int(d[y,x])&0x3ff)|0x3000
d.astype('<u2').tofile(R+l['blockdata_filepath'])
def trig(n,xs,y,script):
    p=R+f'data/maps/{n}/map.json';s=open(p,newline='').read();j=json.loads(s);have={(c['x'],c['y']) for c in j['coord_events']}
    t=next(c for c in j['coord_events'] if c['script']==script);k=0
    for x in xs:
        if (x,y) not in have:j['coord_events'].append(dict(t,x=x,y=y));k+=1
    open(p,'w',newline='').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n');print(n,'triggers',k)
trig('Route101',range(17,26),0,'MultiverseRoute101_ToOldale');trig('OldaleTown',range(20,29),1,'MultiverseOldale_NorthClosed')
# Dresco: road barriers
n='DrescoCity';m=Map(J[n]['layout']);ms={int(v)&1023 for v in m.d.ravel()};bd=np.fromfile(R+m.l['border_filepath'],'<u2');ms|={int(v)&1023 for v in bd}
P,S=m.P.meta.reshape(-1,12),m.S.meta.reshape(-1,12)
sc=open(R+'data/maps/DrescoCity/scripts.inc').read()
us=set()
for i in ms:us|={int(v)&1023 for v in (P[i] if i<512 else S[i-512])}
ft=[i for i in range(1,1000) if i not in us];fm=[i for i in range(1,1024) if i not in ms]
print('free tiles',len(ft),'free metatiles',len(fm),'other maps on this tileset',[k for k,v in LAY.items() if v['primary_tileset']==m.l['primary_tileset']],'setmetatile' in sc)
print('high tiles in use',sorted(q for q in us if q>=990))
F=[1013,1014]
if not (us&set(F)) or '--again' in ARGS:
    im=np.zeros((16,8),np.uint8)
    for y in range(16):
        for x in range(8):
            c=0
            if 1<=y<=6 or 9<=y<=13:
                c=2 if y in(1,6,9,13) or x==0 else (8 if ((x+y)//3)%2 else 13)
                if c==8 and y in(5,12):c=4
            elif x in(2,3):c=2 if x==2 else 7
            if y==0 and x in(2,3):c=2
            if y==15 and 1<=x<=4:c=2
            im[y,x]=c
    fn=R+m.S.dir+'tiles.png';I=Image.open(fn);a=np.array(I)
    for k,f in enumerate(F):q=f-512;a[q//16*8:q//16*8+8,q%16*8:q%16*8+8]=im[k*8:k*8+8]
    n_=Image.fromarray(a);n_.putpalette(I.getpalette());n_.save(fn,bits=4)
    b=[1013|5<<12,1013|5<<12|1024,1014|5<<12,1014|5<<12|1024]
    ends=json.load(open('/tmp/dresco_ends.json'));d=m.d.copy();var={};fm=[i for i in fm if i>=512]
    for x,y in ends:
        i=int(d[y,x])&1023
        if i not in var:
            e=(P[i] if i<512 else S[i-512]).copy();L=1 if not e[4:8].any() else 2;assert not e[L*4:L*4+4].any(),i
            e[L*4:L*4+4]=b;v=fm.pop();S[v-512]=e;m.S.attr[v-512]=0;var[i]=v
        d[y,x]=var[i]|0x400|0x3000
    m.S.meta[:]=S.ravel();save_=lambda t:(t.meta.astype('<u2').tofile(R+t.paths[0]),t.attr.astype('<u2').tofile(R+t.paths[1]));save_(m.S)
    d.astype('<u2').tofile(R+m.l['blockdata_filepath']);print('barriers',len(ends),'variants',var)
