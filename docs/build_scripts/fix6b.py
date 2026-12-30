exec(open('/home/claude/w/grove.py').read().split("if __name__=='__main__':")[0])
R='/home/claude/repo/';I=json.load(open('/home/claude/w/fix6.json'))['p']
L=json.load(open(R+'data/layouts/layouts.json'));by={l.get('id'):l for l in L['layouts']}
g=by['LAYOUT_EVERMERE_STARTER_GROVE'];g['width'],g['height']=W,H;blk.astype('<u2').tofile(R+g['blockdata_filepath']);json.dump(L,open(R+'data/layouts/layouts.json','w'),indent=2)
p=R+'data/maps/EvermereStarterGrove/map.json';m=json.load(open(p));m['warp_events']=[dict(x=20,y=28,elevation=0,dest_map='MAP_LITTLEROOT_TOWN',dest_warp_id='3')]
c=lambda x,y,s,v:dict(type='trigger',x=x,y=y,elevation=0,var=v,var_value='0',script=s)
m['coord_events']=[c(x,14,'EvermereStarterGrove_Emerge','VAR_TEMP_0') for x in range(W) if (x,14) in WK]+[c(x,29,'EvermereStarterGrove_Leave','VAR_TEMP_7') for x in range(W) if (x,29) in WK]
for o in m['object_events'][:3]:o['x'],o['y']=17,11
json.dump(m,open(p,'w'),indent=2)
p=R+'data/maps/EvermereStarterGrove/scripts.inc';s=open(p).read()
s=re.sub(r"(EvermereStarterGrove_ClearPortal:\n)(?:\s+setmetatile.*\n)+",lambda q:q.group(1)+''.join(f"\tsetmetatile {x}, {y}, 0, FALSE\n" for y in(9,10) for x in(16,17,18)),s)
s=re.sub(r"(EvermereStarterGrove_ShowPortal:\n)(?:\s+setmetatile.*\n)+",lambda q:q.group(1)+''.join(f"\tsetmetatile {x}, {y}, {I[(y-9)*3+x-16]}, TRUE\n" for y in(9,10) for x in(16,17,18)),s)
for a,b in(("setobjectxyperm 1, 9, 10","setobjectxyperm 1, 15, 11"),("setobjectxyperm 2, 13, 10","setobjectxyperm 2, 19, 11"),("setobjectxyperm 3, 11, 11","setobjectxyperm 3, 17, 12")):assert a in s;s=s.replace(a,b)
if '_Leave::' not in s:s=s.replace("EvermereStarterGrove_Emerge::","EvermereStarterGrove_Leave::\n\tlockall\n\tplayse SE_EXIT\n\twarp MAP_LITTLEROOT_TOWN, 9, 6\n\twaitstate\n\treleaseall\n\tend\n\nEvermereStarterGrove_Emerge::",1)
open(p,'w').write(s)
# ---- town ----
l=by['LAYOUT_LITTLEROOT_TOWN'];d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])
for x,y,t,sol in((10,3,82,1),(11,3,4,0),(10,4,0,0),(11,4,6,0),(10,5,0,0),(11,5,5,0)):d[y,x]=t|(sol<<10)|(3<<12)
d.tofile(R+l['blockdata_filepath'])
fr=lambda x,y:0<=x<l['width'] and 0<=y<l['height'] and not d[y,x]>>10&3
D={(9,6):0};q=[(9,6)]
for a in q:
    for u,v in((1,0),(-1,0),(0,1),(0,-1)):
        n_=(a[0]+u,a[1]+v)
        if fr(*n_) and n_ not in D and n_!=(9,5) and n_ not in((8,4),(9,4),(8,5),(10,4),(10,5)):D[n_]=D[a]+1;q.append(n_)
cut=[k for k,v in D.items() if v==4];print('portal appears at',cut)
p=R+'data/maps/LittlerootTown/map.json';m=json.load(open(p));m['coord_events']=[e for e in m['coord_events'] if 'Portal' not in e.get('script','')]+[c(x,y,'EvermereTown_PortalAppears','VAR_TEMP_6') for x,y in cut]+[c(9,5,'EvermereTown_PortalEnter','VAR_TEMP_7')];json.dump(m,open(p,'w'),indent=2)
p=R+'data/maps/LittlerootTown/scripts.inc';s=open(p).read()
a=s.index("    @ The grove portal is only visible once");b=s.index("    setmetatile 28, 13, 612, TRUE")
s=s[:a]+"    @ The portal opens as the player walks up; once seen, it stays open.\n    call_if_ge VAR_EVERMERE_BRIDGE_WARNED, 2, EvermereTown_PortalAlreadyOpen\n"+s[b:]
show=''.join(f"    setmetatile {x}, {y}, {I[(y-4)*3+x-8]}, {'FALSE' if (x,y)==(9,5) else 'TRUE'}\n" for y in(4,5) for x in(8,9,10))
s=s.replace("EvermereTown_BlockBridgeTiles:",f"""EvermereTown_PortalAlreadyOpen:
    setvar VAR_TEMP_5, 5
    setvar VAR_TEMP_6, 1
EvermereTown_ShowPortal:
{show}    return
EvermereTown_PortalAppears::
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BridgeEnd
    lockall
    setvar VAR_TEMP_6, 1
    setvar VAR_EVERMERE_BRIDGE_WARNED, 2
    setvar VAR_TEMP_5, 0
    call EvermereTown_ShowPortal
    special DrawWholeMapView
    playse SE_WARP_IN
    call EvermereStarterGrove_OpenPortal
    playse SE_PIN
    applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
    waitmovement 0
    applymovement LOCALID_PLAYER, Common_Movement_Delay48
    waitmovement 0
    msgbox EvermereTown_TextPortal, MSGBOX_DEFAULT
    releaseall
    end
EvermereTown_PortalEnter::
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BridgeEnd
    lockall
    warpteleport MAP_EVERMERE_STARTER_GROVE, 20, 27
    waitstate
    releaseall
    end
EvermereTown_TextPortal:
    .string "Whoa... What is this?$"
EvermereTown_BlockBridgeTiles:""",1)
s=s.replace("goto_if_eq VAR_EVERMERE_BRIDGE_WARNED, 1, EvermereTown_BridgeRepeat","goto_if_ge VAR_EVERMERE_BRIDGE_WARNED, 1, EvermereTown_BridgeRepeat")
a=s.index("EvermereTown_TextBridge:");print(s[a:a+260])
s=re.sub(r'(EvermereTown_TextBridge:\n)(?:\s+\.string.*\n)+',lambda q:q.group(1)+'    .string "Huh? What was that?\\p"\n    .string "It came from the trees over there...\\n"\n    .string "I need to go check it out!$"\n',s);open(p,'w').write(s)
# rug: only the tile the mat is on leads outside
for n in('Brendans','Mays'):
    p=R+f'data/maps/LittlerootTown_{n}House_1F/map.json';m=json.load(open(p));m['warp_events'][0]['x']=8;json.dump(m,open(p,'w'),indent=2)
p=R+'src/tileset_anims.c';s=open(p).read()
s=s.replace("""    if (gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_EVERMERE_STARTER_GROVE)
     && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_EVERMERE_STARTER_GROVE))
""","    // Both maps drive the opening and closing frames through VAR_TEMP_5.\n");open(p,'w').write(s)
