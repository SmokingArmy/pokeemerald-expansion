from audit import *
import re
from PIL import Image
hd=open(R+'src/data/tilesets/metatiles.h').read();hh=open(R+'src/data/tilesets/headers.h').read()
def mp(ts):return R+re.search(r'gMetatiles_'+ts.replace('gTileset_','')+r'\[\][^"]*"([^"]+)"',hd).group(1)
ALL={}
def TS(ts):
    if ts not in ALL:
        p=mp(ts);dr=p.rsplit('/',1)[0];a=np.array(Image.open(dr+'/tiles.png'));a=a%16
        pal=[np.array([list(map(int,q.split())) for q in open(f'{dr}/palettes/{i:02d}.pal').read().split('\n')[3:19]]) for i in range(16)]
        ALL[ts]=dict(p=p,m=np.fromfile(p,'<u2').reshape(-1,12),at=np.fromfile(p.replace('metatiles.bin','metatile_attributes.bin'),'<u2'),t=a.reshape(a.shape[0]//8,8,16,8).swapaxes(1,2).reshape(-1,8,8),pal=pal)
    return ALL[ts]
AN=en.index('MB_ANIMATED_DOOR')
# map, x, y, rect(x0,y0,x1,y1 inside the 16x32 door area, y counted from the upper cell), kind, two cells tall?
D=[('LittlerootTown',19,31,(0,19,15,27),'swing',0,'evermere_home'),('LittlerootTown',39,26,(0,9,13,21),'swing',1,'evermere_friend'),('LittlerootTown',24,23,(0,9,13,21),'swing',1,'evermere_lab'),
('OldaleTown',11,8,(0,17,14,30),'swing',0,'bellin_house1'),('OldaleTown',11,28,(0,17,15,30),'swing',0,'bellin_house2'),('OldaleTown',31,21,(1,17,14,30),'slide',0,'bellin_glass'),('Route102',57,6,(1,17,14,30),'swing',0,'old_man_house')]
inc=[];pl=[];tb=[];SH=[];dbg=Image.new('RGB',(len(D)*200,3*330))
rx=52;ry=38;dd,_=load('DrescoCity');RED=int(dd[ry,rx])&0xFC00;print('red door flags',hex(RED))
orig={}
for n,x,y,rc,kind,tall,name in D:
    l=LAY[J[n]['layout']];pt,st=l['primary_tileset'],l['secondary_tileset'];A,B=TS(pt),TS(st);d=orig.setdefault(n,load(n)[0].copy());pals=A['pal'][:6]+B['pal'][6:13]
    mt=lambda i:(A if i<512 else B)['m'][i&511]
    def til(v):
        i=v&1023;t=(A if i<512 else B)['t'][i&511]
        if v>>10&1:t=t[:,::-1]
        if v>>11&1:t=t[::-1]
        return t
    def ren(i):
        o=np.zeros((16,16,3),int);r=mt(i)
        for k in range(12):
            v=int(r[k]);t=til(v);q=k%4;s=(slice(q//2*8,q//2*8+8),slice(q%2*8,q%2*8+8));o[s]=np.where(t[...,None]>0,pals[v>>12][t],o[s])
        return o
    lo,up=int(d[y,x]&1023),int(d[y-1,x]&1023);im=np.vstack([ren(up),ren(lo)]);x0,y0,x1,y1=rc;door=im[y0:y1+1,x0:x1+1].copy();w=x1-x0+1
    F=[];area=np.zeros((32,16),bool);area[y0:y1+1,x0:x1+1]=1
    ts=[(slice(t//2*8,t//2*8+8),slice(t%2*8,t%2*8+8)) for t in range(0 if tall else 4,8)]
    cand=np.unique(np.concatenate(pals)[np.concatenate(pals).sum(1)<170],axis=0);bc=None
    for T_ in cand:
        c=0
        for s in ts:
            V=im[s].reshape(-1,3).astype(float);c+=min(((V[:,None]-P[None,1:])**2).sum(2).min(1).sum()+(400*((P[1:]-T_)**2).sum(1).min() if area[s].any() else 0) for P in pals)
        if bc is None or c<bc[0]:bc=(c,T_)
    dark=bc[1];print(name,'dark',dark)
    for f in range(3):
        o=im.copy();r=o[y0:y1+1,x0:x1+1]
        k=(.62,.3,.12)[f] if kind=='swing' else (.6,.25,0)[f]
        r[:]=dark
        if kind=='swing':
            m=max(2,round(w*k));ix=(np.arange(m)*w/m).astype(int);r[:,:m]=door[:,ix];r[:,m-1]=r[:,m-1]*.55
        else:
            h=round(w/2*k)
            if h:r[:,:h]=door[:,w//2-h:w//2];r[:,w-h:]=door[:,w//2:w//2+h]
        F.append(o)
    hs=slice(0,32) if tall else slice(16,32);F=[f[hs] for f in F];pn=[];q_=[np.zeros(f.shape[:2],np.uint8) for f in F];worst=0
    for t in range(F[0].shape[0]//8*2):
        s=(slice(t//2*8,t//2*8+8),slice(t%2*8,t%2*8+8));V=np.concatenate([f[s].reshape(-1,3) for f in F]).astype(float);bst=None
        for pi,P in enumerate(pals):
            e=((V[:,None]-P[None,1:])**2).sum(2);c=e.min(1).sum()+(1500*((P[1:]-dark)**2).sum(1).min() if area[(slice(s[0].start+(0 if tall else 16),s[0].stop+(0 if tall else 16)),s[1])].any() else 0)
            if bst is None or c<bst[0]:bst=(c,pi,e.argmin(1)+1)
        pn.append(bst[1]);worst=max(worst,bst[0]/len(V))
        for j in range(3):q_[j][s]=bst[2][j*64:j*64+64].reshape(8,8)
    allq=np.vstack(q_);png=Image.fromarray(allq,'P');png.putpalette([v*17 for v in range(16) for _ in(0,1,2)]);png.save(R+f'graphics/door_anims/{name}.png',bits=4)
    show=[]
    for j in range(3):
        o=im.copy();oo=o[hs]
        for t in range(oo.shape[0]//8*2):s=(slice(t//2*8,t//2*8+8),slice(t%2*8,t%2*8+8));oo[s]=pals[pn[t]][q_[j][s]]
        dbg.paste(Image.fromarray(o.astype(np.uint8)).resize((160,320),0),(len(SH)*200,j*330))
    SH.append(name);print(name,lo,up,'pals',pn,'err',round(worst))
    T='Evermere' if 'evermere' in name else name
    own=pt if lo<512 else st;C=''.join(q.capitalize() for q in name.split('_'))
    inc.append(f'static const u8 sDoorAnimTiles_{C}[] = INCGFX_U8("graphics/door_anims/{name}.png", ".4bpp");');pl.append(f'static const u8 sDoorAnimPalettes_{C}[] = {{'+', '.join(map(str,(pn+pn)[:8]))+'};')
    tb.append(f'    {{ .metatileNum = {lo}, .tileset = &{own}, .sound = DOOR_SOUND_{"SLIDING" if kind=="slide" else "NORMAL"}, .size = DOOR_SIZE_1x{2 if tall else 1}, .tiles = sDoorAnimTiles_{C}, .palettes = sDoorAnimPalettes_{C} }},')
    # the shut door sits behind the player, the wall above it in front
    r=mt(lo)
    for q in range(4):
        v=[int(r[k+q]) for k in(0,4,8)];nz=[z for z in v if z]
        if len(nz)==3:
            op=((til(nz[1])>0)|(til(nz[2])>0)).all();print('  3 layers',q,'covered' if op else 'NOT covered')
            if op:nz=nz[1:]
            else:       # merge the two upper pieces into one tile
                rr=np.zeros((8,8,3),float);o_=np.zeros((8,8),bool)
                for z in nz[1:]:t=til(z);rr=np.where(t[...,None]>0,pals[z>>12][t],rr);o_|=t>0
                b_=min(((((rr[:,:,None]-P[None,None,1:])**2).sum(3).min(2)*o_).sum(),pi) for pi,P in enumerate(pals));ti=np.where(o_,((rr[:,:,None]-pals[b_[1]][None,None,1:])**2).sum(3).argmin(2)+1,0);print('  merged, error',round(b_[0]/64))
                used={int(v)&1023 for z in(A['m'],B['m']) for v in z.ravel()};f_=next(i for i in range(511,0,-1) if i<len(B['t']) and not B['t'][i].any() and 512+i not in used and (n!='LittlerootTown' or not 745<=i+512<=760));B['t'][f_]=ti;B['dirty']=1;nz=[nz[0],(512+f_)|b_[1]<<12]
        nz+=[0]*(3-len(nz));r[q],r[4+q],r[8+q]=nz
    (A if lo<512 else B)['at'][lo&511]=((A if lo<512 else B)['at'][lo&511]&0xFF00)|AN
    if not tall:
        r=mt(up)
        for q in range(4):
            if not r[8+q]:r[8+q]=r[4+q] if r[4+q] else r[q];r[4+q]=0
dbg.save('c.png')
for t in ALL.values():
    if t.get('dirty'):
        q=t['p'].replace('metatiles.bin','tiles.png');g_=Image.open(q);o=Image.fromarray(t['t'].reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128).astype(np.uint8),'P');o.putpalette(g_.getpalette());o.save(q,bits=4)
for t in ALL.values():t['m'].tofile(t['p']);t['at'].tofile(t['p'].replace('metatiles.bin','metatile_attributes.bin'))
for n,d in orig.items():
    for w in J[n]['warp_events']:
        x,y=w['x'],w['y']
        if any(q[0]==n and (int(orig[n][q[2],q[1]])&1023)==(int(d[y,x])&1023) for q in D):d[y,x]=(d[y,x]&1023)|RED
    l=LAY[J[n]['layout']];d.astype('<u2').tofile(R+l['blockdata_filepath'])
p=R+'src/field_door.c';s=open(p).read()
a='static const u8 sDoorAnimTiles_DrescoRed[]';i=s.index('\n',s.index(a))+1;s=s[:i]+'\n'.join(inc)+'\n'+s[i:]
i=s.index('\n',s.index('static const u8 sDoorAnimPalettes_DrescoRed[]'))+1;s=s[:i]+'\n'.join(pl)+'\n'+s[i:]
i=s.index('\n',s.index('{ .metatileNum = 597, .tileset = &gTileset_DrescoCity'))+1;s=s[:i]+'\n'.join(tb)+'\n'+s[i:];open(p,'w').write(s)
