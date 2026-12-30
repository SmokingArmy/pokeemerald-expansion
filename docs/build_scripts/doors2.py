exec(open('/home/claude/w/doors.py').read().split("AN=en.index")[0])
from PIL import Image
E=TS('gTileset_EvermereTown');A=TS('gTileset_EvermereOutdoors');M=TS('gTileset_BellinTown');L=TS('gTileset_BellinOutdoors')
def til(P,S,v):
    i=v&1023;t=(P if i<512 else S)['t'][i&511]
    if v>>10&1:t=t[:,::-1]
    if v>>11&1:t=t[::-1]
    return t
used={k:{int(v)&1023 for z in(p['m'],s['m']) for v in z.ravel()} for k,(p,s) in dict(E=(A,E),M=(L,M)).items()}
def new(k,S,t):
    for i in range(min(len(S['t']),488)-1,0,-1):   # 1000+ is door animation memory
        if not S['t'][i].any() and 512+i not in used[k] and not(k=='E' and 745<=512+i<=760):S['t'][i]=t;used[k].add(512+i);S['dirty']=1;return 512+i
def art(P,S,pals,words):          # RGB + mask of a metatile's art layer
    o=np.zeros((16,16,3),int);m=np.zeros((16,16),bool)
    for q,v in enumerate(words):
        t=til(P,S,int(v));s=(slice(q//2*8,q//2*8+8),slice(q%2*8,q%2*8+8));o[s]=np.where(t[...,None]>0,pals[int(v)>>12][t],0);m[s]=(t>0)&(int(v)>0)
    return o,m
TEAL,TD,GO,GL,BR,BK,WH,B1,B2,GR=(66,115,107),(66,115,107),(156,132,74),(230,206,140),(82,66,41),(0,0,0),(239,239,247),(74,140,197),(140,181,222),(148,148,148)
def paint(o,m,x0,y0,x1,y1,step):  # the front-home door, full height
    o[y0:y1+1,x0:x1+1]=TEAL;o[y0,x0:x1+1]=BR;o[y0:y1+1,x0]=BR;o[y0:y1+1,x1]=BR;o[y1,x0:x1+1]=BR
    py=y0+5;o[py:py+3,x0+2:x0+7]=BR;o[py+1,x0+2:x0+7]=GO;o[py,x0+3:x0+6]=GO;o[py+1,x0+3]=WH;o[py+2,x0+3:x0+6]=BR
    o[y0+2:y1-1,x0+8:x1-1]=WH;o[y0+3:y1-2,x0+9:x1-2]=B2;o[y0+3:y0+5,x0+9:x1-2]=B1;o[y1-3,x0+9:x1-2]=(181,181,181)
    o[step,x0:x1+1]=GR;m[y0:step+1,x0:x1+1]=1
# --- path lined up with the front door ---
for i,w,c in((716,(0x82c0,0x82c3,0x82c1,0x82c5),16),(717,(0x82c8,0x82ca,0,0),24)):
    r=E['m'][i-512];r[:]=0;r[:4]=A['m'][16][:4];r[4:8]=w;E['at'][i-512]=A['at'][c]
D=[('LittlerootTown',19,31,(0,19,15,27),'swing',0,'evermere_home'),('LittlerootTown',39,26,(0,9,13,20),'swing',1,'evermere_friend'),('LittlerootTown',24,23,(0,9,13,20),'swing',1,'evermere_lab'),
('OldaleTown',11,8,(0,17,14,30),'swing',0,'bellin_house1'),('OldaleTown',11,28,(0,17,15,30),'swing',0,'bellin_house2'),('OldaleTown',31,21,(1,17,14,30),'slide',0,'bellin_glass'),('Route102',57,6,(1,17,14,30),'swing',0,'old_man_house')]
dbg=Image.new('RGB',(len(D)*170,4*330),(90,90,90));palsrc={}
for n_,(n,x,y,rc,kind,tall,name) in enumerate(D):
    l=LAY[J[n]['layout']];P,S=TS(l['primary_tileset']),TS(l['secondary_tileset']);k='E' if S is E else 'M';pals=P['pal'][:6]+S['pal'][6:13];d=load(n)[0]
    lo,up=int(d[y,x]&1023),int(d[y-1,x]&1023);mt=lambda i:(P if i<512 else S)['m'][i&511];rl,ru=mt(lo),mt(up)
    if name=='evermere_home':rl[:4]=[0x7001,0x7002,0x82c4,0x82c5];rl[4:8]=[0xa231,0xa232,0xa233,0xa234]
    if name in('evermere_friend','evermere_lab'):rl[:4]=[0x82c2,0x82c3,0x82c4,0x82c5];rl[6:8]=0
    bot_only=not rl[4:8].any()
    ol,ml=art(P,S,pals,rl[:4] if bot_only else rl[4:8])
    if name=='evermere_home':ml[13:]=0
    ou,mu=art(P,S,pals,ru[4:8] if ru[4:8].any() else ru[8:12]);o=np.vstack([ou,ol]);m=np.vstack([mu,ml]);clean=o.copy();cm=m.copy()
    if 'friend' in name or 'lab' in name:paint(clean,cm,0,9,13,20,21)
    if 'friend' in name:FR=(clean[9:23,14:16].copy(),cm[9:23,14:16].copy())
    if 'lab' in name:clean[9:23,14:16],cm[9:23,14:16]=FR
    if name=='bellin_house1':
        W0,W1,W2,W3=(74,49,33),(115,82,49),(148,107,66),(181,140,90)
        clean[17:31,0:15]=W0;clean[18:30,1:14]=W1
        for a in(2,8):
            for b,h in((19,4),(25,4)):clean[b:b+h,a:a+5]=W2;clean[b,a:a+5]=W3;clean[b:b+h,a]=W3
        clean[23:25,11:13]=(230,206,140);clean[24,12]=(181,140,49)
    if name=='bellin_house2':
        clean[23:25,3:7]=(197,213,205);clean[23,4]=(239,239,247);clean[25,3:7]=(57,65,65)
    x0,y0,x1,y1=rc;w=x1-x0+1;door=clean[y0:y1+1,x0:x1+1].copy();area=np.zeros((32,16),bool);area[y0:y1+1,x0:x1+1]=1
    qs=range(0 if tall else 4,8);sl=lambda t:(slice(t//2*8,t//2*8+8),slice(t%2*8,t%2*8+8))
    allc=np.unique(np.concatenate(pals),axis=0);cand=allc[allc.sum(1)<170];best=None
    orig={t:int((rl[:4] if bot_only else rl[4:8])[t-4])>>12 for t in range(4,8)}
    def cost(t,pi,T_):
        Q=pals[pi][1:].astype(float);s=sl(t);V=clean[s][cm[s]].astype(float);c=(((V[:,None]-Q[None])**2).sum(2).min(1)).sum()*4 if len(V) else 0
        if area[s].any():c+=((door.reshape(-1,1,3)-Q[None])**2).sum(2).min(1).mean()*20+400*((Q-T_)**2).sum(1).min()
        return c
    for T_ in cand:
        c=sum(min(cost(t,pi,T_) for pi in range(13)) for t in qs)
        if best is None or c<best[0]:best=(c,T_)
    dark=best[1];pn={t:min(range(13),key=lambda pi:cost(t,pi,dark)) for t in qs}
    fr=[]
    for f in range(4):
        z=clean.copy();r=z[y0:y1+1,x0:x1+1]
        if f<3:
            r[:]=dark
            if kind=='swing':
                a=max(2,round(w*(.62,.3,.12)[f]));ix=(np.arange(a)*w/a).astype(int);r[:,:a]=door[:,ix]
            else:
                h=round(w/2*(.6,.25,0)[f])
                if h:r[:,:h]=door[:,w//2-h:w//2];r[:,w-h:]=door[:,w//2:w//2+h]
        fr.append(z)
    idx=[]
    for z in fr:
        q=np.zeros((32,16),np.uint8)
        for t in qs:
            Q=pals[pn[t]];s=sl(t);e=((z[s][:,:,None].astype(float)-Q[None,None,1:])**2).sum(3).argmin(2)+1;q[s]=np.where(cm[s],e,0)
        idx.append(q)
    bad=max(np.abs(pals[pn[t]][idx[3][sl(t)]]-clean[sl(t)])[cm[sl(t)]].max() if cm[sl(t)].any() else 0 for t in qs)
    print(name,'dark',dark,'pals',list(pn.values()),'closed door colour error',bad)
    hs=slice(0,32) if tall else slice(16,32);g=Image.fromarray(np.vstack([q[hs] for q in idx[:3]]),'P');g.putpalette([v*17 for v in range(16) for _ in(0,1,2)]);g.save(R+f'graphics/door_anims/{name}.png',bits=4)
    palsrc[name]=(list(pn.values())*2)[:8]
    # closed door = the same art, so nothing shifts when it opens or shuts
    if not(bad<=0 and not('friend' in name or 'lab' in name)) or name=='evermere_home':
        for t in qs:
            r,j=(ru,t) if t<4 else (rl,t-4);tt=idx[3][sl(t)]
            r[4+j]=(new(k,S,tt.copy())|pn[t]<<12) if tt.any() else 0
        if bot_only:pass
    gr=np.array(full_:=np.zeros((32,16,3),int))
    for j,(z) in enumerate([idx[3]]+idx[:3]):
        o2,_=art(P,S,pals,rl[:4]);o1,_=art(P,S,pals,ru[:4]);bg=np.vstack([o1 if tall else ou,o2]);
        for t in qs:s=sl(t);bg[s]=np.where(z[s][...,None]>0,pals[pn[t]][z[s]],bg[s])
        dbg.paste(Image.fromarray(bg.astype(np.uint8)).resize((160,320),0),(n_*170,j*330))
# roof and wall beside and above a door cover the player's hair while he is in the doorway
for n,x,y,rc,kind,tall,name in D+[('DrescoCity',52,38,0,0,0,'red')]:
    l=LAY[J[n]['layout']];P,S=TS(l['primary_tileset']),TS(l['secondary_tileset']);d=load(n)[0]
    maps=[(q,load(q)[0]) for q in NAMES if LAY[J[q]['layout']]['secondary_tileset']==l['secondary_tileset'] and LAY[J[q]['layout']]['primary_tileset']==l['primary_tileset']]
    for dx in(-1,0,1):
        i=int(d[y-1,x+dx]&1023);safe=True
        for q,e in maps:
            c=e>>10&3
            for yy,xx in zip(*np.where((e&1023)==i)):
                if not c[yy,xx] or(yy+1<e.shape[0] and not c[yy+1,xx]):safe=False
        r=(P if i<512 else S)['m'][i&511]
        if not safe:print('  shared, left alone',name,dx,i);continue
        for q in range(4):
            if dx==0 and tall and q>1:continue
            if r[8+q]:continue
            if r[4+q]:r[8+q]=r[4+q];r[4+q]=0
            elif r[q]:r[8+q]=r[q]
dbg.save('c.png')
for t in ALL.values():
    if t.get('dirty'):
        q=t['p'].replace('metatiles.bin','tiles.png');g_=Image.open(q);o=Image.fromarray(t['t'].reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128).astype(np.uint8),'P');o.putpalette(g_.getpalette());o.save(q,bits=4)
    t['m'].tofile(t['p']);t['at'].tofile(t['p'].replace('metatiles.bin','metatile_attributes.bin'))
l=LAY[J['LittlerootTown']['layout']];d=load('LittlerootTown')[0]
for y,i in((32,716),(33,716),(34,717)):d[y,19]=(d[y,19]&0xFC00)|i
d.astype('<u2').tofile(R+l['blockdata_filepath'])
p=R+'src/field_door.c';s=open(p).read()
for n,q in palsrc.items():
    C=''.join(a.capitalize() for a in n.split('_'));s=re.sub(r'(sDoorAnimPalettes_'+C+r'\[\] = \{)[^}]*\}',lambda m_:m_.group(1)+', '.join(map(str,q))+'}',s)
    s=s.replace(f'.palettes = sDoorAnimPalettes_{C} }}',f'.palettes = sDoorAnimPalettes_{C}, .layered = TRUE }}')
if 'DrawLayeredDoorMetatile' not in s:
    s=s.replace("    const void *palettes;\n};","    const void *palettes;\n    bool8 layered; // door art sits over the map's own ground instead of repainting it\n};",1)
    i=s.index("static void DrawCurrentDoorAnimFrame(const struct DoorGraphics *gfx, u32 x, u32 y, const u8 *paletteNums)\n{")
    s=s[:i]+"""static void DrawLayeredDoorMetatile(u32 x, u32 y, u16 tileNum, const u8 *paletteNums)
{
    u16 tiles[NUM_TILES_PER_METATILE];
    u32 metatileId = MapGridGetMetatileIdAt(x, y);
    const u16 *ground;

    if (metatileId < NUM_METATILES_IN_PRIMARY)
        ground = gMapHeader.mapLayout->primaryTileset->metatiles + metatileId * NUM_TILES_PER_METATILE;
    else
        ground = gMapHeader.mapLayout->secondaryTileset->metatiles + (metatileId - NUM_METATILES_IN_PRIMARY) * NUM_TILES_PER_METATILE;

    for (u32 i = 0; i < 4; i++)
    {
        tiles[i] = ground[i];
        tiles[8 + i] = ground[8 + i]; // the beam over the door stays in front of the player
        tiles[4 + i] = tiles[8 + i] ? 0 : (paletteNums[i] << 12) | (tileNum + i);
    }
    DrawLayeredDoorMetatileAt(x, y, tiles);
}

"""+s[i:].replace("    u16 tiles[24];\n","""    u16 tiles[24];

    if (gfx->layered)
    {
        if (gfx->size == DOOR_SIZE_1x2)
        {
            DrawLayeredDoorMetatile(x, y - 1, DOOR_TILE_START_SIZE1 + 0, &paletteNums[0]);
            DrawLayeredDoorMetatile(x, y, DOOR_TILE_START_SIZE1 + 4, &paletteNums[4]);
        }
        else
        {
            DrawLayeredDoorMetatile(x, y, DOOR_TILE_START_SIZE1, paletteNums);
        }
        return;
    }
""",1)
open(p,'w').write(s)
p=R+'src/field_camera.c';s=open(p).read()
if 'DrawLayeredDoorMetatileAt' not in s:
    i=s.index("static void DrawMetatileAt(const struct MapLayout");s=s[:i]+'''// Door frame with all three layers given by the caller.
void DrawLayeredDoorMetatileAt(int x, int y, const u16 *tiles)
{
    int offset = MapPosToBgTilemapOffset(&sFieldCameraOffset, x, y);

    if (offset >= 0)
    {
        DrawMetatile(METATILE_LAYER_TYPE_COVERED, tiles, offset);
        sFieldCameraOffset.copyBGToVRAM = TRUE;
    }
}

'''+s[i:];open(p,'w').write(s)
    p=R+'include/field_camera.h';s=open(p).read();s=s.replace("void DrawDoorMetatileAt(","void DrawLayeredDoorMetatileAt(int x, int y, const u16 *tiles);\nvoid DrawDoorMetatileAt(",1);open(p,'w').write(s)
# floor pads: no line behind them
f=R+'data/tilesets/secondary/nebulane_base_town/tiles.png';g_=Image.open(f);a=np.array(g_);T=a.reshape(a.shape[0]//8,8,16,8).swapaxes(1,2).reshape(-1,8,8)
from nbfix import MT,load as _l
q=[int(v)&511 for v in MT[(int(load('NebulaneBase')[0][15,65])&1023)>>9][int(load('NebulaneBase')[0][15,65])&511][4:8]]
T=T.copy();T[q[0]][1,:4]=0;T[q[1]][1,4:]=0;T[q[0]][1,:3]=0
o=Image.fromarray(T.reshape(-1,16,8,8).swapaxes(1,2).reshape(-1,128),'P');o.putpalette(g_.getpalette());o.save(f,bits=4)
