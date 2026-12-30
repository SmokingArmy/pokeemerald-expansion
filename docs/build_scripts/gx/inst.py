from gal import *
import sys;sys.path.insert(0,'/home/claude/w')
import totile as TT
from totile import Meta,install,addmap,EN,F
import json,re
RP='/home/claude/repo/'
OX,OY,XR,YB=6,5,6,4
def grow(im):return np.pad(im,((OY*16,YB*16),(OX*16,XR*16),(0,0)))
L1,L2=grow(L1),grow(L2);W0,H0=W,H;W+=OX+XR;H+=OY+YB;L0=grow(L0)
sh=lambda c:(c[0]+OX,c[1]+OY)
PORT={k:sh(v) for k,v in PORT.items()};walk={sh(c) for c in walk};grass={sh(c) for c in grass};pv={sh(c) for c in pv}
for y in range(H):
    for x in range(W):
        if OX<=x<OX+W0 and OY<=y<OY+H0:continue
        L0[y*16:y*16+16,x*16:x*16+16]=np.dstack([sky(x-OX,y-OY),np.full((16,16),255,np.uint8)])
        if not L1[y*16:y*16+16,x*16:x*16+16,3].any():
            t=np.zeros((H0*16,16,4),np.uint8);q=skycell(x-OX,y-OY)
            if q.min()==q.max() and q.max()<3 and hsh(x,y,8)<(.2,.34,.4)[q.max()]:r_=hsh(x,y,9);put(L1,STAR[0 if r_<.4 else 1 if r_<.52 else 2],x*16+8*int(hsh(x,y,10)*2),y*16+8*int(hsh(x,y,11)*2))
def flat():
    o=L0.copy()
    for l in(L1,L2):m=l[...,3]>0;o[m]=l[m]
    return Image.fromarray(o[...,:3])
def convertL(L,seeds=60,K=13):
    tl=[];idx={};ref={}
    for n,im in L.items():
        a=im[...,:3].astype(int)>>3;a[im[...,3]==0]=-1;h,w=a.shape[0]//8,a.shape[1]//8;r=np.zeros((h,w,2),int)
        for y in range(h):
            for x in range(w):
                t=a[y*8:y*8+8,x*8:x*8+8]
                if (t<0).all():r[y,x]=-1,0;continue
                ks=[f(t).tobytes() for f in F];k=min(ks);f=ks.index(k)
                if k not in idx:idx[k]=len(tl);tl.append(F[f](t).copy())
                r[y,x]=idx[k],f
        ref[n]=r
    tl=np.array(tl);N=len(tl);assert N<1008,N
    op=tl[...,0]>=0;allc,iv=np.unique(tl[op],axis=0,return_inverse=True);iv=iv.ravel();nc=len(allc);inv=np.full(tl.shape[:3],-1);inv[op]=iv;inv=inv.reshape(N,64)
    C=allc.astype(np.float32)*TT.W2;D2=((C[:,None]-C[None])**2).sum(2);cnt=np.zeros(N)
    for r in ref.values():m=r[...,0]>=0;np.add.at(cnt,r[...,0][m],1)
    h=np.stack([np.bincount(inv[i][inv[i]>=0],minlength=nc) for i in range(N)]).astype(np.float32);hw=h*np.sqrt(cnt)[:,None].astype(np.float32);best=None
    for s in range(seeds):
        rr=np.random.RandomState(s);P=[list(np.where(h[i]>0)[0][:15]) for i in rr.permutation(N)[:K]];last=1e18
        for it in range(40):
            E_=np.stack([D2[:,p].min(1) for p in P]);cost=hw@E_.T;asg=cost.argmin(1);tot=cost.min(1).sum()
            if it>8 and tot>last*.9995:break
            last=tot
            for k in range(K):
                m=asg==k
                if not m.any():P[k]=list(np.where(h[cost.min(1).argmax()]>0)[0][:15]);continue
                u=hw[m].sum(0);cand=np.where(u>0)[0];S_=[];cur=np.full(nc,4000.,np.float32)
                for _ in range(min(15,len(cand))):
                    b=cand[(u[cand][:,None]*np.maximum(cur[cand][:,None]-D2[np.ix_(cand,cand)],0)).sum(0).argmax()];S_.append(b);cur=np.minimum(cur,D2[:,b])
                P[k]=S_
        if best is None or last<best[0]:best=(last,P,asg)
    last,P,asg=best;pal=np.zeros((13,16,3),int)
    for k,p in enumerate(P):pal[k,1:1+len(p)]=allc[p]
    T=np.zeros((N,8,8),np.uint8);bad=0
    for i in range(N):
        d=D2[:,P[asg[i]]];q=np.where(inv[i]>=0,d[inv[i]].argmin(1)+1,0);T[i]=q.reshape(8,8);bad=max(bad,float(np.sqrt(d.min(1)[inv[i][inv[i]>=0]]).max()))
    ent={n:np.where(r[...,0]>=0,(r[...,0]+1)|(r[...,1]<<10)|(asg[r[...,0]]<<12),0) for n,r in ref.items()}
    print('tiles',N,'colours',nc,'colour cost',round(float(last)),'worst',round(bad,1));return T,pal,ent,asg,idx
for y in range(0,H*16,8):          # drop anything fully hidden by the layer above it
    for x in range(0,W*16,8):
        q=(slice(y,y+8),slice(x,x+8));a1,a2=L1[q][...,3]>0,L2[q][...,3]>0
        if a2.all():L1[q]=0;a1=a2
        if (a1|a2).all():L0[q]=0
T,pal,ent,asg,idx=convertL({'a':L0,'b':L1,'c':L2})
# render back exactly what the hardware will show
def rend():
    o=np.zeros((H*16,W*16,3),int)
    for n in 'abc':
        e=ent[n]
        for y in range(H*2):
            for x in range(W*2):
                v=int(e[y,x])
                if v:
                    t=F[(v>>10)&3](T[(v&1023)-1]);m=t>0;o[y*8:y*8+8,x*8:x*8+8][m]=pal[v>>12][t][m]
    return Image.fromarray((o*8+(o>>2)).astype(np.uint8))
hwim=rend();hwim.save('hw.png')
d=np.abs(np.array(hwim).astype(int)-np.array(flat()).astype(int)).max(2);print('pixels visibly off',int((d>40).sum()),'of',d.size)
# metatiles
PADS=set(PORT.values());M=Meta()
def mid(x,y):
    w=[int(ent[n][y*2+j,x*2+i]) for n in 'abc' for j in(0,1) for i in(0,1)]
    b='MB_AQUA_HIDEOUT_WARP' if (x,y) in PADS and (x,y)!=PORT['A0'] else 'MB_INDOOR_ENCOUNTER' if (x,y) in grass else 'MB_NORMAL';k=(tuple(w),b)
    if k not in M.k:M.k[k]=len(M.m);M.m.append(w);M.b.append(EN.index(b))
    return M.k[k]
g=np.array([[mid(x,y) for x in range(W)] for y in range(H)]);print('metatiles',len(M.m));assert len(M.m)<=1024
blk=np.array([[g[y,x]|((3<<12) if (x,y) in walk else (1<<10)) for x in range(W)] for y in range(H)])
void=next((x,y) for y in range(H) for x in range(W) if (L0[y*16:y*16+16,x*16:x*16+16,:3]==SKYC[0]).all() and L0[y*16,x*16,3] and not L1[y*16:y*16+16,x*16:x*16+16,3].any() and not L2[y*16:y*16+16,x*16:x*16+16,3].any())
border=[g[void[1],void[0]]|1<<10 for b in(0,1) for a in(0,1)]
def install_all():
    install(('GalaxyRoute','GalaxyRouteSky'),('primary/galaxy_route','secondary/galaxy_route_sky'),T,pal,M)
    # map section names for the pop-up
    p=RP+'src/data/region_map/region_map_sections.json';j=json.load(open(p))
    for i,n in(('MAPSEC_DRESCO_CITY','DRESCO CITY'),('MAPSEC_GALAXY_ROUTE','GALAXY ROUTE')):
        if not any(q['id']==i for q in j['map_sections']):j['map_sections'].append({'id':i,'name':n})
    json.dump(j,open(p,'w'),indent=2)
    pair={'A1':'B0','B1':'L0','U1':'C0','C1':'D0','Cx':'H0','D1':'E0'};pair.update({v:k for k,v in list(pair.items())});order=[k for k in PORT if k!='A0']
    wv=[dict(x=PORT[k][0],y=PORT[k][1],elevation=0,dest_map='MAP_GALAXY_ROUTE',dest_warp_id=str(order.index(pair[k]))) for k in order]
    ob=lambda gfx,x,y,mv,sc,flag='0',tt='TRAINER_TYPE_NONE',si='0':dict(graphics_id='OBJ_EVENT_GFX_'+gfx,x=x,y=y,elevation=3,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=1,movement_range_y=1,trainer_type=tt,trainer_sight_or_berry_tree_id=si,script=sc,flag=flag)
    items=[('ITEM_STARDUST',IT[0]),('ITEM_GREAT_BALL',IT[1]),('ITEM_SUPER_POTION',IT[2]),('ITEM_MOON_STONE',IT[3])]
    objs=[ob('PSYCHIC_M',*TR[0],'FACE_RIGHT','GalaxyRoute_Nova',tt='TRAINER_TYPE_NORMAL',si='3'),ob('SCIENTIST_1',*TR[1],'FACE_DOWN','GalaxyRoute_Orion',tt='TRAINER_TYPE_NORMAL',si='3'),ob('HEX_MANIAC',*TR[2],'FACE_RIGHT','GalaxyRoute_Lyra',tt='TRAINER_TYPE_NORMAL',si='3')]
    objs+=[ob('ITEM_BALL',x,y,'LOOK_AROUND','Common_EventScript_FindItem',f'FLAG_ITEM_GALAXY_ROUTE_{i+1}',si=it) for i,(it,(x,y)) in enumerate(items)]
    for o in objs:assert (o['x'],o['y']) in walk,(o['script'],o['x'],o['y'])
    tr=lambda x,y,s,var='VAR_TEMP_7':dict(type='trigger',x=x,y=y,elevation=0,var=var,var_value='0',script=s)
    sg=[sh(c) for c in(SIGNA,SIGNE)]
    addmap('GalaxyRoute','LAYOUT_GALAXY_ROUTE','MAP_GALAXY_ROUTE',blk,border[0],('GalaxyRoute','GalaxyRouteSky'),'PetalburgCity',warp_events=wv,object_events=objs,coord_events=[tr(*PORT['A0'],'GalaxyRoute_ToLab'),tr(*sh(GATE[0]),'GalaxyRoute_Gate'),tr(*sh(GATE[1]),'GalaxyRoute_Gate')],
      bg_events=[dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s) for (x,y),s in zip(sg,('GalaxyRoute_SignA','GalaxyRoute_SignE'))],
      region_map_section='MAPSEC_GALAXY_ROUTE',show_map_name=True,map_type='MAP_TYPE_ROUTE',weather='WEATHER_NONE',music='MUS_RG_SEVII_ROUTE' if 'MUS_RG_SEVII_ROUTE' in open(RP+'include/constants/songs.h').read() else 'MUS_ROUTE101',allow_running=True,allow_cycling=True,allow_escaping=False,requires_flash=False)
    np.array(border,'<u2').tofile(RP+'data/layouts/GalaxyRoute/border.bin')
    open(RP+'data/maps/GalaxyRoute/scripts.inc','w').write('''GalaxyRoute_MapScripts::
	.byte 0

GalaxyRoute_ToLab::
	lockall
	warpteleport MAP_DRESCO_CITY_RED_DOOR_LAB, 7, 5
	waitstate
	releaseall
	end

GalaxyRoute_Gate::
	lockall
	playse SE_WARP_IN
	msgbox GalaxyRoute_TextGate, MSGBOX_DEFAULT
	releaseall
	end

GalaxyRoute_SignA::
	msgbox GalaxyRoute_TextSignA, MSGBOX_SIGN
	end

GalaxyRoute_SignE::
	msgbox GalaxyRoute_TextSignE, MSGBOX_SIGN
	end

GalaxyRoute_Nova::
	trainerbattle_single TRAINER_NOVA, GalaxyRoute_NovaIntro, GalaxyRoute_NovaLose
	msgbox GalaxyRoute_NovaAfter, MSGBOX_AUTOCLOSE
	end

GalaxyRoute_Orion::
	trainerbattle_single TRAINER_ORION, GalaxyRoute_OrionIntro, GalaxyRoute_OrionLose
	msgbox GalaxyRoute_OrionAfter, MSGBOX_AUTOCLOSE
	end

GalaxyRoute_Lyra::
	trainerbattle_single TRAINER_LYRA, GalaxyRoute_LyraIntro, GalaxyRoute_LyraLose
	msgbox GalaxyRoute_LyraAfter, MSGBOX_AUTOCLOSE
	end

GalaxyRoute_TextGate:
	.string "The gate hums with distant voices…$"
GalaxyRoute_TextSignA:
	.string "GALAXY ROUTE\\n"
	.string "Step onto a pad to cross the void.$"
GalaxyRoute_TextSignE:
	.string "NEBULANE BASE\\n"
	.string "Through the gate.$"
GalaxyRoute_NovaIntro:
	.string "You came through the old portal?\\n"
	.string "Then you can keep up with me!$"
GalaxyRoute_NovaLose:
	.string "Out of my orbit!$"
GalaxyRoute_NovaAfter:
	.string "The pads always come in pairs. If you\\n"
	.string "feel lost, step back on.$"
GalaxyRoute_OrionIntro:
	.string "Careful! That grass is glowing with\\n"
	.string "readings I can't explain!$"
GalaxyRoute_OrionLose:
	.string "Remarkable data!$"
GalaxyRoute_OrionAfter:
	.string "I counted one more pad on this island\\n"
	.string "than my map shows. How odd…$"
GalaxyRoute_LyraIntro:
	.string "Shh… The stars are listening.\\n"
	.string "Battle quietly.$"
GalaxyRoute_LyraLose:
	.string "They're laughing at me…$"
GalaxyRoute_LyraAfter:
	.string "Something purple passed by here last\\n"
	.string "night. The stars went dark.$"
''')
    # lab portal now really leads here
    p=RP+'data/maps/DrescoCity_RedDoor_Lab/scripts.inc';t=open(p).read()
    t=t.replace("	playse SE_WARP_IN\n	msgbox RedDoorLab_TextPortal, MSGBOX_DEFAULT\n	releaseall\n	end","	msgbox RedDoorLab_TextPortal, MSGBOX_DEFAULT\n	closemessage\n	warpteleport MAP_GALAXY_ROUTE, %d, %d\n	waitstate\n	releaseall\n	end"%PORT['A0']);t=re.sub(r'warpteleport MAP_GALAXY_ROUTE, \d+, \d+','warpteleport MAP_GALAXY_ROUTE, %d, %d'%PORT['A0'],t);open(p,'w').write(t)
    for n in('DrescoCity',):
        p=RP+f'data/maps/{n}/map.json';m=json.load(open(p));m['region_map_section']='MAPSEC_DRESCO_CITY';m['show_map_name']=True;json.dump(m,open(p,'w'),indent=2)
    p=RP+'include/constants/flags.h';t=open(p).read()
    for i in range(4):t=re.sub(r'#define FLAG_UNUSED_0x04%d .*'%i,'#define FLAG_ITEM_GALAXY_ROUTE_%d 0x4%d'%(i+1,i),t)
    open(p,'w').write(t)
    p=RP+'include/constants/opponents.h';t=open(p).read()
    if 'TRAINER_NOVA' not in t:
        t=t.replace("#define TRAINER_MAY_PLACEHOLDER             854\n","#define TRAINER_MAY_PLACEHOLDER             854\n#define TRAINER_NOVA                        855\n#define TRAINER_ORION                       856\n#define TRAINER_LYRA                        857\n").replace("#define TRAINERS_COUNT_EMERALD     855","#define TRAINERS_COUNT_EMERALD     858");open(p,'w').write(t)
    p=RP+'src/data/trainers.party';t=open(p).read()
    t=t.split('\n=== TRAINER_NOVA')[0]
    if 1:
        def tb(i,n,c,pic,gen,mu,mons):return f'\n=== TRAINER_{i} ===\nName: {n}\nClass: {c}\nPic: {pic}\nGender: {gen}\nMusic: {mu}\nDouble Battle: No\nAI: Check Bad Move / Try To Faint\n'+''.join(f'\n{m}\nLevel: {l}\nIVs: 6 HP / 6 Atk / 6 Def / 6 SpA / 6 SpD / 6 Spe\n' for m,l in mons)
        t=t.rstrip()+'\n'+tb('NOVA','NOVA','Psychic','Psychic M','Male','Intense',[('Elgyem',8),('Lunatone',8)])+tb('ORION','ORION','Scientist Frlg','Scientist Frlg','Male','Intense',[('Magnemite',9),('Solrock',9)])+tb('LYRA','LYRA','Hex Maniac','Hex Maniac','Female','Suspicious',[('Cleffa',9),('Gastly',10)])
        open(p,'w').write(t)
    p=RP+'src/data/wild_encounters.json';j=json.load(open(p));e=j['wild_encounter_groups'][0]['encounters']
    if not any(q['map']=='MAP_GALAXY_ROUTE' for q in e):
        sp=['ELGYEM','CLEFAIRY','LUNATONE','SOLROCK','ELGYEM','CLEFAIRY','STARYU','STARYU','MUNNA','MINIOR_METEOR_RED','MUNNA','MINIOR_METEOR_RED'];lv=[7,7,7,7,8,8,7,8,8,8,9,9]
        e.append(dict(map='MAP_GALAXY_ROUTE',base_label='gGalaxyRoute',land_mons=dict(encounter_rate=15,mons=[dict(min_level=l,max_level=l+1,species='SPECIES_'+s) for s,l in zip(sp,lv)])));json.dump(j,open(p,'w'),indent=2)
    # ---- animated stars and warp pads ----
    def tix(im,x,y,n):v=int(ent[n][y,x]);return (v&1023),v
    frames={}
    a=L1;blue=None
    for y in range(H*2):
        for x in range(W*2):
            s=L1[y*8:y*8+8,x*8:x*8+8]
            for k in(0,1):
                if (s==STAR[k]).all():frames[int(ent['b'][y,x])&1023]=('star',k)
    px,py=PORT['B0']
    for j in(0,1):
        for i in(0,1):frames[int(ent['b'][py*2+j,px*2+i])&1023]=('pad',0)
    ids=sorted(frames);out=[]
    for fr in range(4):
        for t in ids:
            kind,k=frames[t];b=T[t-1].copy()
            if kind=='star':
                if (fr+k*2)%4==0:b[:]=0
                elif (fr+k*2)%4==2 and k==1:c=b[3,3];b[:]=0;b[3,3]=c
            elif fr==2:
                p=int(asg[t-1]);u=[v for v in np.unique(b) if v];u.sort(key=lambda v:pal[p][v]@np.array([3,6,1]))
                all_=sorted(range(1,16),key=lambda v:pal[p][v]@np.array([3,6,1]));br=[v for v in all_ if pal[p][v][2]>pal[p][u[-1]][2]-2 and pal[p][v]@np.array([3,6,1])>pal[p][u[-1]]@np.array([3,6,1]) and pal[p][v][0]<14]
                b[b==u[-1]]=br[0] if br else u[-1]
            out.append(b)
    os.makedirs(RP+'data/tilesets/primary/galaxy_route/anim',exist_ok=True)
    raw=np.array(out).reshape(-1,64);pk=(raw[:,0::2]|(raw[:,1::2]<<4)).astype(np.uint8);pk.tofile(RP+'data/tilesets/primary/galaxy_route/anim/twinkle.bin')
    p=RP+'src/tileset_anims.c';t=open(p).read()
    t=re.sub(r'\n// Galaxy Route: .*?// end Galaxy Route\n','',t,flags=re.S).rstrip()+'''

// Galaxy Route: twinkling stars and pulsing warp pads
static const u8 sGalaxyRouteAnim[] = INCBIN_U8("data/tilesets/primary/galaxy_route/anim/twinkle.bin");
static const u16 sGalaxyRouteAnimTiles[] = {%s};
static void TilesetAnim_GalaxyRoute(u16 timer)
{
    u32 i, count = ARRAY_COUNT(sGalaxyRouteAnimTiles);
    if (timer %% 24 == 0)
    {
        u32 frame = (timer / 24) %% 4;
        for (i = 0; i < count; i++)
            AppendTilesetAnimToBuffer((const u16 *)&sGalaxyRouteAnim[(frame * count + i) * TILE_SIZE_4BPP], (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(sGalaxyRouteAnimTiles[i])), TILE_SIZE_4BPP);
    }
}
void InitTilesetAnim_GalaxyRoute(void)
{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 96;
    sPrimaryTilesetAnimCallback = TilesetAnim_GalaxyRoute;
}
// end Galaxy Route
'''%', '.join(map(str,ids));open(p,'w').write(t)
    p=RP+'include/tileset_anims.h';t=open(p).read()
    if 'GalaxyRoute' not in t:open(p,'w').write(t.replace('void InitTilesetAnim_General(void);','void InitTilesetAnim_General(void);\nvoid InitTilesetAnim_GalaxyRoute(void);'))
    p=RP+'src/data/tilesets/headers.h';t=open(p).read();i=t.index('gTileset_GalaxyRoute =');k=t.index('.callback = ',i);e_=t.index(',',k);t=t[:k]+'.callback = InitTilesetAnim_GalaxyRoute'+t[e_:];open(p,'w').write(t)
    print('animated tiles',len(ids))
import os
near=lambda x,y:(lambda x,y:min((c for c in walk if c not in PADS and c not in grass and c not in pv),key=lambda c:(c[0]-x)**2+(c[1]-y)**2))(*sh((x,y)))
IT=[near(15,57),near(25,42),near(3,23),near(55,58)];TR=[near(8,42),near(56,31),near(6,13)]
bl=set(IT+TR+[sh(c) for c in ()]);lk={'A1':'B0','B1':'L0','U1':'C0','C1':'D0','Cx':'H0','D1':'E0'};lk.update({v:k for k,v in lk.items()});iv_={v:k for k,v in PORT.items()};sn={PORT['A0']};qq=[PORT['A0']]
while qq:
    c=qq.pop()
    for d_ in [(c[0]+a,c[1]+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))]+([PORT[lk[iv_[c]]]] if iv_.get(c) in lk else []):
        if d_ in walk and d_ not in bl and d_ not in sn:sn.add(d_);qq.append(d_)
assert all(p in sn for p in PORT.values()) and sh(GATE[0]) in sn
for q in IT+TR:assert any((q[0]+a,q[1]+b) in sn for a,b in((1,0),(-1,0),(0,1),(0,-1))),q
print('items',IT,'trainers',TR)
if __name__=='__main__':install_all()
