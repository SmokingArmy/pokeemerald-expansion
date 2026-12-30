exec(open('/home/claude/w/hut.py').read().split("    big=np")[0].replace("if __name__=='__main__':","if 1:"))
L=json.load(open('data/layouts/layouts.json'))['layouts'];um=set()
for l in L:
    if l.get('secondary_tileset')=='gTileset_EvermereTown':um|=set((np.fromfile(l['blockdata_filepath'],'<u2')&1023).tolist())|set((np.fromfile(l['border_filepath'],'<u2')&1023).tolist())
import glob
for f in['LittlerootTown','EvermereStarterGrove','Route101','Route102','EvermereLakeside']:
    p=f'data/maps/{f}/scripts.inc'
    if os.path.exists(p):
        for g in re.findall(r'setmetatile\s+[^,]+,[^,]+,\s*([^,\n]+)',open(p).read()):
            g=g.strip()
            if g.startswith('METATILE'):
                mm=re.search(r'#define '+g+r'\s+(0x\w+)',open('include/constants/metatile_labels.h').read());g=mm.group(1) if mm else '0'
            um.add(int(g,0))
da=open('src/field_door.c').read()
use2=[set() for _ in range(16)];who={}
for i in um:
    ws=(m1 if i<512 else m2)[(i%512)*12:(i%512)*12+12]
    for v in ws.tolist():
        j=v&1023;t=t1[j] if j<min(512,len(t1)) else t2[j-512] if 512<=j<512+len(t2) else None
        if t is not None:
            s=set((np.unique(t)&15).tolist())-{0};use2[v>>12]|=s
            if s:who.setdefault(v>>12,set()).add(i)
print({k:(15-len(use2[k]),len(who.get(k,()))) for k in range(13)})
for k in range(6,13):
    if len(who.get(k,()))<14:print(k,sorted(who.get(k,())))
for i in(291,319):
    for v in m1[i*12:i*12+12].tolist():
        if v>>12==12:
            j=v&1023;t=(t1[j] if j<512 else t2[j-512])&15;c=sorted(set(np.unique(t).tolist())-{0});e=[(int(np.abs(pal[12][c][:,None].astype(int)-pal[k][None,1:].astype(int)).sum(2).min(1).max()) if c else 0,k) for k in range(12)];print(i,j,c,sorted(e)[:3])
print(pal[12][sorted(use[12]-{0})].tolist())
print('other maps using 319/291',[l['id'] for l in L if l.get('primary_tileset')=='gTileset_EvermereOutdoors' and l.get('secondary_tileset')!='gTileset_EvermereTown'])
w_=json.load(open('data/layouts/layouts.json'))
for k in who[11]:pass
print('pal11',sorted(who[11]))
