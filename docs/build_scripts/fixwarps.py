import sys;sys.path.insert(0,'/home/claude/w')
from audit import *
def setb(tname,ids):
    s=open(R+'src/data/tilesets/headers.h').read();mt=open(R+'src/data/tilesets/metatiles.h').read()
    h=s[s.index('struct Tileset '+tname+' '):];sym=re.search(r'metatileAttributes\s*=\s*(\w+)',h).group(1)
    p=R+re.search(re.escape(sym)+r'\[\]\s*=\s*INCBIN_U16\("([^"]+)"',mt).group(1);a=np.fromfile(p,'<u2')
    for i,b in ids.items():print(tname,i,en[a[i-512]&255],'->',b);a[i-512]=(int(a[i-512])&0xFF00)|en.index(b)
    a.tofile(p)
setb('gTileset_EvermereHouse',{648:'MB_UP_RIGHT_STAIR_WARP',646:'MB_NORMAL',782:'MB_SOUTH_ARROW_WARP'})
setb('gTileset_EvermereBedroomMale',{646:'MB_DOWN_LEFT_STAIR_WARP'});setb('gTileset_EvermereBedroomFemale',{646:'MB_DOWN_LEFT_STAIR_WARP'})
for h in('Brendans','Mays'):
    p=R+f'data/maps/LittlerootTown_{h}House_1F/map.json';j=json.load(open(p))
    for w_ in j['warp_events']:
        if (w_['x'],w_['y'])==(7,9):w_['x']=9
    json.dump(j,open(p,'w'),indent=2)
    p=R+f'data/maps/LittlerootTown_{h}House_2F/scripts.inc';t=open(p).read()
    m_=re.search(r'\w*EvermereTransition:+\n',t)
    if 'SetDecorationFlags\n@evermere' not in t:
        t=t[:m_.end()]+'\tcall SecretBase_EventScript_SetDecorationFlags\n@evermere: hides unused decoration objects\n'+t[m_.end():];open(p,'w').write(t)
