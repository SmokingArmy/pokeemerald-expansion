from coll import *
import gal,json,re,os
import sys
_s=open('/home/claude/w/gx/inst.py').read();import totile as TT;from totile import Meta,install,addmap,EN,F
exec(_s[_s.index('def convertL'):_s.index('for y in range(0,H*16,8):')])
RP='/home/claude/repo/'
C=lambda x,y:(slice(y*16,y*16+16),slice(x*16,x*16+16))
for y in(11,12):N[C(57,y)]=N[C(58,y)];L1[C(57,y)]=L1[C(58,y)];L0[C(57,y)]=L0[C(58,y)]      # rocks that blocked the bridge
BLD=[(7,5,11,10),(6,23,9,26),(28,9,31,14),(32,6,37,14),(38,9,41,14),(51,5,54,8),(58,5,61,8),(26,24,32,29),(37,24,43,29),(5,34,9,38),(12,34,16,38),(58,23,61,26),(33,41,36,44),(55,36,59,41),(3,47,6,49)]
LAMPS=[(6,12),(12,12),(5,27),(32,17),(37,17),(29,32),(42,32),(33,29),(36,29),(57,28),(62,28),(32,45),(37,45),(54,42),(60,42)]
ex=lambda r:{(x,y) for y in range(r[1],r[3]+1) for x in range(r[0],r[2]+1)}
for r in[(22,16,23,17),(48,20,49,21),(34,37,35,39),(49,33,50,34),(24,43,25,44),(25,18,26,18),(29,22,31,22),(39,22,41,22),(32,23,38,23),(57,11,57,12),(24,35,25,37),(34,19,35,20),(59,9,60,10),(48,18,49,19)]:walk|=ex(r)
tops=set();core=set()
L2=blank()
for x,y in trees:
    cx=x//16;cy=y//16;wd=2 if x%16==0 else 3
    core|={(cx+i,cy+j) for i in range(wd) for j in(1,2) if TM[(cy+j)*16:(cy+j)*16+16,(cx+i)*16:(cx+i)*16+16].mean()>.3};tops|={(cx+i,cy) for i in range(wd)}
for x,y in tops-core:
    if OUT[y,x] or y==0:continue
    s=C(x,y);m=TM[s];rest=N[s][~m]
    if len(rest) and isb(rest).mean()>.97:
        walk.add((x,y));a=L1[s].copy();L2[s]=np.where(m[...,None],np.dstack([N[s],np.full((16,16),255,np.uint8)]),0);L1[s]=0;L0[s]=np.dstack([G,np.full((16,16),255,np.uint8)])
for r in BLD:walk-=ex(r)
walk-=set(LAMPS)|core|ex((17,12,20,12))|ex((55,21,56,21));walk={c for c in walk if not OUT[c[1],c[0]]}
grass&=walk
GATE=[(4,49),(5,49)];walk|=set(GATE)
walk|={(17,49),(57,16),(57,17)}
PADS={'a':[(24,36),(25,36)],'b':[(34,20),(35,20)],'c':[(48,18),(49,18)],'d':[(59,10),(60,10)]};PAIR=dict(a='b',b='a',c='d',d='c')
for v in PADS.values():walk|=set(v)
def reach(src,pads=True):
    inv={c:(k,i) for k,v in PADS.items() for i,c in enumerate(v)};seen={src};q=[src]
    while q:
        c=q.pop();n=[(c[0]+a,c[1]+b_) for a,b_ in((1,0),(-1,0),(0,1),(0,-1))]
        if pads and c in inv:k,i=inv[c];n.append(PADS[PAIR[k]][i])
        for d in n:
            if d in walk and d not in seen:seen.add(d);q.append(d)
    return seen
sn=reach((4,50));DOOR=dict(NW=(9,11),W=(7,27),HQ=(34,15),NE1=(52,9),NE2=(59,9),PC=(29,30),MART=(40,30),H1=(7,39),H2=(14,39),SE=(57,42),U1=(59,27),U2=(34,45),TWR=(4,50))
if __name__=='__main__':
    print('reach',len(sn),'of',len(walk),{k:v in sn for k,v in DOOR.items()},{k:v[0] in sn for k,v in PADS.items()});print('cut off',sorted(walk-sn)[:60])
    from PIL import ImageDraw
    im=flat().resize((WW*2,HH*2),0);D_=ImageDraw.Draw(im,'RGBA')
    for x,y in walk:D_.rectangle((x*32+9,y*32+9,x*32+23,y*32+23),fill=(255,255,0,190) if (x,y) in sn else (255,0,0,200))
    for x in range(0,W):
        for yy in(2,560,1100):D_.text((x*32+8,yy),str(x),fill='white')
    for y in range(H):
        for xx in(2,1056):D_.text((xx,y*32+8),str(y),fill='white')
    im.save('/tmp/ov.png')
    if len(sys.argv)>1:sys.exit()
# ---- pad with sky, hide what is covered ----
OX,OY,XR,YB=6,5,6,3;h0,w0=H,W
import builtins
gal.LV=np.pad(gal.LV,((12,30),(12,30)),mode='reflect');gal.PADX+=12;gal.PADY+=12
def grow(im):return np.pad(im,((OY*16,YB*16),(OX*16,XR*16),(0,0)))
L0,L1,L2=map(grow,(L0,L1,L2));H+=OY+YB;W+=OX+XR
for y in range(H):
    for x in range(W):
        if OX<=x<OX+w0 and OY<=y<OY+h0:
            if not OUT[y-OY,x-OX]:continue
        else:L0[C(x,y)]=np.dstack([gal.sky(x-OX-8,y-OY-1,0),np.full((16,16),255,np.uint8)])
        q=gal.skycell(x-OX-8,y-OY-1)
        if not L1[C(x,y)][...,3].any() and q.min()==q.max() and q.max()<3 and hsh(x,y,8)<(.2,.32,.38)[q.max()]:
            t=STAR[0 if hsh(x,y,9)<.4 else 1 if hsh(x,y,9)<.55 else 2];i,j=int(hsh(x,y,10)*2)*8,int(hsh(x,y,11)*2)*8;L1[y*16+j:y*16+j+8,x*16+i:x*16+i+8]=t
def tidy():
    for y in range(0,H*16,8):
        for x in range(0,W*16,8):
            q=(slice(y,y+8),slice(x,x+8));a1,a2=L1[q][...,3]>0,L2[q][...,3]>0
            if a2.all():L1[q]=0;a1=a2
            if (a1|a2).all():L0[q]=0
            for l in(L0,L1,L2):l[q][l[q][...,3]==0]=0
tidy()
def comp(s):
    o=L0[s].copy()
    for l in(L1,L2):m=l[s][...,3]>0;o[m]=l[s][m]
    return o[...,:3].astype(np.float32)
# nearly identical cells become one: always the rarest, always the smallest visible change
def squeeze(limit):
    cells={}
    for y in range(H):
        for x in range(W):cells.setdefault(b''.join(l[C(x,y)].tobytes() for l in(L0,L1,L2)),[]).append((x,y))
    ks=list(cells);v=np.array([comp(C(*cells[k][0])).ravel() for k in ks]);top=np.array([L2[C(*cells[k][0])][...,3].any() for k in ks]);n=np.array([len(cells[k]) for k in ks],float);alive=np.ones(len(ks),bool);D=np.stack([np.abs(v-v[i]).sum(1) for i in range(len(v))]);np.fill_diagonal(D,1e12);D[top[:,None]!=top[None]]=1e12;mx=0
    while alive.sum()>limit:
        cst=D*n[:,None];cst[~alive]=1e15;cst[:,~alive]=1e15;i,j=np.unravel_index(cst.argmin(),cst.shape);mx=max(mx,D[i,j]);s0=C(*cells[ks[j]][0])
        for c in cells[ks[i]]:
            for l in(L0,L1,L2):l[C(*c)]=l[s0]
        cells[ks[j]]+=cells[ks[i]];n[j]+=n[i];alive[i]=False
    print('cells',len(ks),'->',alive.sum(),'worst avg change per pixel',mx/768)
squeeze(1010)
def squeeze_t(limit):
    ts={};
    for li,l in enumerate((L0,L1,L2)):
        for y in range(0,H*16,8):
            for x in range(0,W*16,8):
                t=l[y:y+8,x:x+8]
                if not t[...,3].any():continue
                k=[f(t>>3).tobytes() for f in F];m=min(k);ts.setdefault(m,[]).append((li,y,x,k.index(m)))
    ks=list(ts);
    def can(k):li,y,x,f=ts[k][0];return F[f]((L0,L1,L2)[li][y:y+8,x:x+8]).copy()
    v=np.array([can(k) for k in ks]).astype(np.float32);A=v[...,3].reshape(len(ks),-1);R_=v.reshape(len(ks),-1);n=np.array([len(ts[k]) for k in ks],float);alive=np.ones(len(ks),bool);D=np.stack([np.where((A!=A[i]).any(1),1e12,np.abs(R_-R_[i]).sum(1)) for i in range(len(ks))]);np.fill_diagonal(D,1e12);mx=0
    while alive.sum()>limit:
        cst=D*n[:,None];cst[~alive]=1e15;cst[:,~alive]=1e15;i,j=np.unravel_index(cst.argmin(),cst.shape);mx=max(mx,D[i,j]);src=can(ks[j])
        for li,y,x,f in ts[ks[i]]:(L0,L1,L2)[li][y:y+8,x:x+8]=F[f](src)
        ts[ks[j]]+=ts[ks[i]];n[j]+=n[i];alive[i]=False
    print('tiles',len(ks),'->',alive.sum(),'worst avg change per pixel',mx/192)
squeeze_t(1000)
def flat():
    o=L0.copy()
    for l in(L1,L2):m=l[...,3]>0;o[m]=l[m]
    return Image.fromarray(o[...,:3])
T,pal,ent,asg,idx=convertL({'a':L0,'b':L1,'c':L2})
o=np.zeros((H*16,W*16,3),int)
for n in 'abc':
    for y in range(H*2):
        for x in range(W*2):
            v=int(ent[n][y,x])
            if v:t=F[(v>>10)&3](T[(v&1023)-1]);m=t>0;o[y*8:y*8+8,x*8:x*8+8][m]=pal[v>>12][t][m]
hw=Image.fromarray((o*8+(o>>2)).astype(np.uint8));hw.save('hw.png')
d=np.abs(np.array(hw).astype(int)-np.array(flat()).astype(int)).max(2);print('pixels visibly off',(d>40).sum())
sh=lambda c:(c[0]+OX,c[1]+OY);wk={sh(c) for c in walk};gr={sh(c) for c in grass};pads={sh(c) for v in PADS.values() for c in v}
M=Meta()
def mid(x,y):
    w=[int(ent[n][y*2+j,x*2+i]) for n in 'abc' for j in(0,1) for i in(0,1)];b='MB_AQUA_HIDEOUT_WARP' if (x,y) in pads else 'MB_INDOOR_ENCOUNTER' if (x,y) in gr else 'MB_NORMAL';k=(tuple(w),b)
    if k not in M.k:M.k[k]=len(M.m);M.m.append(w);M.b.append(EN.index(b))
    return M.k[k]
g_=np.array([[mid(x,y) for x in range(W)] for y in range(H)]);print('metatiles',len(M.m));assert len(M.m)<=1024
blk=np.array([[g_[y,x]|((3<<12) if (x,y) in wk else (1<<10)) for x in range(W)] for y in range(H)])
void=next((x,y) for y in range(H) for x in range(W) if (L0[C(x,y)][...,:3]==SKYC[0]).all() and L0[C(x,y)][...,3].all() and not L1[C(x,y)][...,3].any());bd=int(g_[void[1],void[0]]|1<<10)
if __name__=='__main__':
    install(('NebulaneBase','NebulaneBaseTown'),('primary/nebulane_base','secondary/nebulane_base_town'),T,pal,M)
    p=RP+'src/data/region_map/region_map_sections.json';j=json.load(open(p))
    if not any(q['id']=='MAPSEC_NEBULANE_BASE' for q in j['map_sections']):j['map_sections'].append({'id':'MAPSEC_NEBULANE_BASE','name':'NEBULANE BASE'});json.dump(j,open(p,'w'),indent=2)
    order=[(k,i) for k in 'abcd' for i in(0,1)];wv=[dict(x=sh(PADS[k][i])[0],y=sh(PADS[k][i])[1],elevation=0,dest_map='MAP_NEBULANE_BASE',dest_warp_id=str(order.index((PAIR[k],i)))) for k,i in order]
    sg=lambda c,s:dict(type='sign',x=sh(c)[0],y=sh(c)[1],elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s)
    B=[sg((29,29),'NebulaneBase_Center'),sg((40,29),'NebulaneBase_Mart'),sg((34,14),'NebulaneBase_HQ'),sg((35,14),'NebulaneBase_HQ')]+[sg(c,'NebulaneBase_Locked') for c in((9,10),(7,26),(52,8),(59,8),(7,38),(14,38),(57,41),(59,26),(60,26),(34,44),(35,44))]
    ob=lambda gfx,c,mv,sc:dict(graphics_id='OBJ_EVENT_GFX_'+gfx,x=sh(c)[0],y=sh(c)[1],elevation=3,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=2,movement_range_y=2,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=sc,flag='0')
    O=[ob('SCIENTIST_1',(38,32),'FACE_DOWN','NebulaneBase_Tech'),ob('WOMAN_1',(12,40),'WANDER_AROUND','NebulaneBase_Woman'),ob('BOY_1',(29,41),'WANDER_AROUND','NebulaneBase_Boy')]
    for q in O:assert (q['x'],q['y']) in wk,q
    tr=lambda c,s:dict(type='trigger',x=sh(c)[0],y=sh(c)[1],elevation=0,var='VAR_TEMP_7',var_value='0',script=s)
    addmap('NebulaneBase','LAYOUT_NEBULANE_BASE','MAP_NEBULANE_BASE',blk,bd,('NebulaneBase','NebulaneBaseTown'),'PetalburgCity',warp_events=wv,object_events=O,coord_events=[tr(c,'NebulaneBase_ToRoute') for c in GATE],bg_events=B,region_map_section='MAPSEC_NEBULANE_BASE',show_map_name=True,map_type='MAP_TYPE_CITY',weather='WEATHER_NONE',music='MUS_LILYCOVE',allow_running=True,allow_cycling=True,allow_escaping=False,requires_flash=False)
    msg=lambda l,t:f'NebulaneBase_{l}::\n\tmsgbox NebulaneBase_Text{l}, MSGBOX_{t}\n\tend\n\n'
    open(RP+'data/maps/NebulaneBase/scripts.inc','w').write('''NebulaneBase_MapScripts::
	.byte 0

NebulaneBase_ToRoute::
	lockall
	warpteleport MAP_GALAXY_ROUTE, 56, 12
	waitstate
	releaseall
	end

NebulaneBase_Center::
	lockall
	msgbox NebulaneBase_TextCenter, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NebulaneBase_End
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox NebulaneBase_TextHealed, MSGBOX_DEFAULT
NebulaneBase_End:
	releaseall
	end

NebulaneBase_Mart::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart NebulaneBase_MartList
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end
	.align 2
NebulaneBase_MartList:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_NONE

'''+msg('HQ','SIGN')+msg('Locked','SIGN')+msg('Tech','NPC')+msg('Woman','NPC')+msg('Boy','NPC')+'''NebulaneBase_TextCenter:
	.string "Rest your POKéMON here?$"
NebulaneBase_TextHealed:
	.string "Your POKéMON are fully healed!$"
NebulaneBase_TextHQ:
	.string "NEBULANE HEADQUARTERS\\n"
	.string "The doors are sealed for now.$"
NebulaneBase_TextLocked:
	.string "It's locked.$"
NebulaneBase_TextTech:
	.string "The PROFESSOR works in the big\\n"
	.string "building. Only the pads reach it.$"
NebulaneBase_TextWoman:
	.string "I still look down by accident.\\n"
	.string "There is a lot of down out here.$"
NebulaneBase_TextBoy:
	.string "My ball rolled off the edge once.\\n"
	.string "It came back a week later!$"
''')
    p=RP+'data/maps/GalaxyRoute/scripts.inc';t=open(p).read();t=re.sub(r'GalaxyRoute_Gate::\n(?:\t.*\n)*',f'GalaxyRoute_Gate::\n\tlockall\n\tplayse SE_WARP_IN\n\twarpteleport MAP_NEBULANE_BASE, {sh((4,51))[0]}, {sh((4,51))[1]}\n\twaitstate\n\treleaseall\n\tend\n',t);open(p,'w').write(t)
    p=RP+'data/scripts/debug.inc';t=open(p).read();t=re.sub(r'(Debug_EventScript_Script_8::\n)(?:\t.*\n)*',lambda k:k.group(1)+f'\tclosemessage\n\twarp MAP_NEBULANE_BASE, {sh((4,51))[0]}, {sh((4,51))[1]}\n\twaitstate\n\tend\n',t);open(p,'w').write(t)
    p=RP+'src/debug.c';t=open(p).read();open(p,'w').write(t.replace('COMPOUND_STRING("Script 8")','COMPOUND_STRING("Go: Nebulane Base")'))
    json.dump(dict(P={k:sh(v[0]) for k,v in PADS.items()},D={k:sh(v) for k,v in DOOR.items()},walk=sorted(map(list,wk)),W=W,H=H),open('nb.json','w'))
