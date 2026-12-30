import sys
exec(open('/home/claude/w/hut3.py').read())
import json
R_='/home/claude/repo/'
# stones share palette 5 from now on
mp=np.zeros(16,int)
for i in range(1,16):mp[i]=1+int(np.abs(old12[i].astype(int)-pal[5][1:].astype(int)).sum(1).argmin())
def raw(d):im=Image.open(d+'/tiles.png');return im,np.array(im)
im1,p1=raw(pa);im2,p2=raw(sa)
def setT(arr,i,t):y,x=i//16*8,i%16*8;arr[y:y+8,x:x+8]=t
M1=m1.copy();M2=m2.copy().reshape(-1,12);done=set()
for n,v in enumerate(M1.tolist()):
    if v>>12==12 and 61<=(v&1023)<=64:
        i=v&1023
        if i not in done:setT(p1,i,np.where(t1[i]&15,mp[t1[i]&15],0));done.add(i)
        M1[n]=(v&0xFFF)|(5<<12)
used=set((m1&1023).tolist())|set((m2&1023).tolist());free=[512+i for i in range(504) if 512+i not in used]
seen={}
def tid(ix):
    if not ix.any():return 0
    for f,t in enumerate((ix,ix[:,::-1],ix[::-1],ix[::-1,::-1])):
        if t.tobytes() in seen:return seen[t.tobytes()]|f<<10
    i=free.pop(0);seen[ix.tobytes()]=i;setT(p2,i-512,ix);return i
b=np.fromfile(R_+'data/layouts/Route102/map.bin','<u2').reshape(45,77);X0,Y0=56,2
used_m=set(um) if 'um' in globals() else set()
em=[i for i in range(512) if not M2[i].any()];at=np.fromfile(sa+'/metatile_attributes.bin','<u2').copy()
MB=re.findall(r'^\s+(MB_\w+)',open('include/constants/metatile_behaviors.h').read(),re.M)
G_=m1[4:8].tolist()
for cy in range(5):
    for cx in range(4):
        w_=[0]*12
        under=int(b[Y0+cy,X0+cx])&1023 if cy==0 else 0
        uw=(m1[under*12:under*12+12] if under<512 else m2[(under-512)*12:(under-512)*12+12]).tolist();assert not any(uw[:4]) and not any(uw[8:]),(under,uw)
        w_[:4]=uw[4:8]
        for k in range(4):
            y,x=cy*16+k//2*8,cx*16+k%2*8;a_=tid(A[y:y+8,x:x+8]);c_=tid(Bc[y:y+8,x:x+8])
            if a_:w_[4+k]=a_|12<<12
            if c_:w_[8+k]=c_|kc<<12
        i=em.pop(0);M2[i]=w_;door=(cx,cy)==(1,4);at[i]=(int(at[i])&0xFF00)|(MB.index('MB_NON_ANIMATED_DOOR') if door else 0);b[Y0+cy,X0+cx]=(512+i)|(0 if door else 1<<10)|(3<<12)
for k,t in enumerate((16,17,18)):b[7,56+k]=t|3<<12
for y in range(3,8):
    if int(b[y,60])&1023 in(1,):pass
print('new tiles',len(seen),'free left',len(free))
b.tofile(R_+'data/layouts/Route102/map.bin');M1.tofile(pa+'/metatiles.bin');M2.tofile(sa+'/metatiles.bin');at.tofile(sa+'/metatile_attributes.bin')
for im_,arr,d in((im1,p1,pa),(im2,p2,sa)):
    o=Image.fromarray(arr.astype(np.uint8),'P');o.putpalette(im_.getpalette());o.save(d+'/tiles.png',bits=4)
open(sa+'/palettes/12.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(map(int,c)) for c in pal[12]))
# ---- the house inside ----
N_='Route102_OldMansHouse';os.makedirs(f'data/maps/{N_}',exist_ok=True);m=json.load(open('data/maps/OldaleTown_House2/map.json'))
ow=m['object_events'][0];ow.update(graphics_id='OBJ_EVENT_GFX_EXPERT_M',script='OldMansHouse_OldMan',flag='0',movement_type='MOVEMENT_TYPE_FACE_DOWN')
m.update(id='MAP_ROUTE102_OLD_MANS_HOUSE',name=N_,region_map_section='MAPSEC_ROUTE_102',music='MUS_ROUTE101',object_events=[ow],bg_events=[],coord_events=[],show_map_name=False)
for w__ in m['warp_events']:w__.update(dest_map='MAP_ROUTE102',dest_warp_id='0')
json.dump(m,open(f'data/maps/{N_}/map.json','w'),indent=2)
p='data/maps/Route102/map.json';r=json.load(open(p));r['warp_events']=[dict(x=57,y=6,elevation=0,dest_map='MAP_ROUTE102_OLD_MANS_HOUSE',dest_warp_id='0')];json.dump(r,open(p,'w'),indent=2)
p='data/maps/map_groups.json';g=json.load(open(p));k=g['group_order'][0]
if N_ not in g[k]:g[k].append(N_);json.dump(g,open(p,'w'),indent=2)
p='data/event_scripts.s';t=open(p).read();a_='\t.include "data/maps/EvermereLakeside/scripts.inc"'
if N_ not in t:open(p,'w').write(t.replace(a_,a_+f'\n\t.include "data/maps/{N_}/scripts.inc"'))
p='include/constants/flags.h';t=open(p).read();open(p,'w').write(re.sub(r'#define FLAG_UNUSED_0x044 .*','#define FLAG_RECEIVED_OLD_MAN_GIFT 0x44',t))
open(f'data/maps/{N_}/scripts.inc','w').write('''Route102_OldMansHouse_MapScripts::
	.byte 0

OldMansHouse_OldMan::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_OLD_MAN_GIFT, OldMansHouse_After
	goto_if_unset FLAG_SYS_POKEMON_GET, OldMansHouse_NoPartner
	msgbox OldMansHouse_TextOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldMansHouse_Declined
	givemon SPECIES_BELDUM, 5
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, OldMansHouse_Party
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, OldMansHouse_PC
	goto Common_EventScript_NoMoreRoomForPokemon

OldMansHouse_Party:
	call OldMansHouse_Fanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldMansHouse_Done
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto OldMansHouse_Done

OldMansHouse_PC:
	call OldMansHouse_Fanfare
	call Common_EventScript_TransferredToPC
OldMansHouse_Done:
	setflag FLAG_RECEIVED_OLD_MAN_GIFT
OldMansHouse_After:
	msgbox OldMansHouse_TextAfter, MSGBOX_DEFAULT
	release
	end

OldMansHouse_Declined:
	msgbox OldMansHouse_TextDeclined, MSGBOX_DEFAULT
	release
	end

OldMansHouse_NoPartner:
	msgbox OldMansHouse_TextNoPartner, MSGBOX_DEFAULT
	release
	end

OldMansHouse_Fanfare:
	playfanfare MUS_OBTAIN_ITEM
	message OldMansHouse_TextReceived
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_BELDUM
	return

OldMansHouse_TextOffer:
	.string "A visitor? All the way up here?\\p"
	.string "Some nights ago the sky tore open.\\n"
	.string "Just for a blink.\\p"
	.string "This little one dropped out of it\\n"
	.string "and flattened my turnips.\\p"
	.string "I'm too old to raise a POKéMON.\\n"
	.string "Would you take BELDUM with you?$"
OldMansHouse_TextReceived:
	.string "{PLAYER} received BELDUM!$"
OldMansHouse_TextAfter:
	.string "It hums whenever the sky flickers.\\n"
	.string "Keep an eye on that.$"
OldMansHouse_TextDeclined:
	.string "Hm. It'll wait here with me, then.\\n"
	.string "Mind the turnips.$"
OldMansHouse_TextNoPartner:
	.string "Out here with no POKéMON at all?\\n"
	.string "Go home before the grass gets you.$"
''')
