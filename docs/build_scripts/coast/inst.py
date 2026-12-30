import re,json,os,numpy as np
from PIL import Image
R='/home/claude/repo/';z=np.load('final.npz')
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        if b in s:continue
        assert s.count(a)>=1,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
# ---------------- tilesets
def png(ts,path):
    n=len(ts);h=(n+15)//16;a=np.zeros((h*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
def pals(src,dst,new):
    os.makedirs(R+dst,exist_ok=True)
    for k in range(16):
        if k in new:t='JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in new[k])
        else:t=open(R+src+f'/{k:02d}.pal',newline='').read()
        open(R+dst+f'/{k:02d}.pal','w',newline='').write(t)
O_='data/tilesets/primary/evermere_outdoors';E_='data/tilesets/secondary/evermere_town'
z['PM0'].astype('<u2').tofile(R+O_+'/metatiles.bin');z['PA0'].astype('<u2').tofile(R+O_+'/metatile_attributes.bin')
P={k:z['pal%d'%k] for k in range(1,13)}
SETS=[('TidehavenHarbor','primary/tidehaven_harbor',0,z['TP'],z['PM'],z['PA'],O_,{k:P[k] for k in(1,3,4)}),('EvermereCoast','secondary/evermere_coast',1,z['T'],z['SM'],z['SA'],E_,{k:P[k] for k in(6,9,10,12)})]
H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
for n,d,sec,T,m,a,src,new in SETS:
    q='data/tilesets/'+d;os.makedirs(R+q,exist_ok=True);png(T,R+q+'/tiles.png');m.astype('<u2').tofile(R+q+'/metatiles.bin');a.astype('<u2').tofile(R+q+'/metatile_attributes.bin');pals(src+'/palettes',q+'/palettes',new)
    if f'gTileset_{n} =' not in H:
        b=f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {"TRUE" if sec else "FALSE"},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {"NULL" if sec else "InitTilesetAnim_Evermere"},\n}};\n\n'
        H=H.replace('const struct Tileset gTileset_EvermereOutdoors =',b+'const struct Tileset gTileset_EvermereOutdoors =')
        i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{q}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{q}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
        i=M.index('const u16 gMetatiles_EvermereOutdoors[]');M=M[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{q}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{q}/metatile_attributes.bin");\n'+M[i:]
open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(M)
# ---------------- code
s=open(R+'src/overworld.c').read()
if 'previousPrimary' not in s:
    i=s.index('void LoadMapFromCameraTransition(u8 mapGroup');j=s.index('InitSecondaryTilesetAnimation();',i);b=s[i:j]
    b=b.replace('{\n    SetWarpDestination','{\n    const struct Tileset *previousPrimary = gMapHeader.mapLayout->primaryTileset;\n    bool32 newPrimary;\n\n    SetWarpDestination',1)
    b=b.replace('    CopySecondaryTilesetToVramUsingHeap(gMapHeader.mapLayout);\n    LoadSecondaryTilesetPalette(gMapHeader.mapLayout, TRUE);','''    // Tidehaven has its own first tileset. The ground both maps show at the border keeps its place in it.
    newPrimary = gMapHeader.mapLayout->primaryTileset != previousPrimary;
    if (newPrimary)
    {
        CopyPrimaryTilesetToVram(gMapHeader.mapLayout);
        LoadPrimaryTilesetPalette(gMapHeader.mapLayout, TRUE);
    }
    CopySecondaryTilesetToVramUsingHeap(gMapHeader.mapLayout);
    LoadSecondaryTilesetPalette(gMapHeader.mapLayout, TRUE);''',1)
    b=b.replace('    ApplyWeatherColorMapToPals(GetNum','    if (newPrimary)\n        ApplyWeatherColorMapToPals(0, GetNumPalsInPrimary(gMapHeader.mapLayout));\n    ApplyWeatherColorMapToPals(GetNum',1)
    b+='if (newPrimary)\n        InitTilesetAnimations();\n    else\n        ' if 0 else ''
    s=s[:i]+b+s[j:];open(R+'src/overworld.c','w').write(s)
ed('src/battle_setup.c',('    if (gMapHeader.mapLayout->primaryTileset == &gTileset_EvermereOutdoors)','    if (gMapHeader.mapLayout->primaryTileset == &gTileset_EvermereOutdoors || gMapHeader.regionMapSectionId == MAPSEC_TIDEHAVEN)'))
lamps=json.load(open('lamps.json'));t=', '.join('{%d, %d}'%(x*16+8,y*16+17) for x,y in lamps)+', {891, 582}'
s=open(R+'src/data/multiverse_street_lights.h').read()
if 'sStreetLights_Tidehaven' not in s:s=s.replace('static const u32 sStreetGlow_Gfx[]','static const struct Coords16 sStreetLights_Tidehaven[] = {\n    0\n};\n\nstatic const u32 sStreetGlow_Gfx[]',1)
s=re.sub(r'(sStreetLights_Tidehaven\[\] = \{\n)[^\n]*',lambda m:m[1]+'    '+t+',',s);open(R+'src/data/multiverse_street_lights.h','w').write(s)
ed('src/multiverse_ambient.c',('    case MAP_EVERMERE_LAKESIDE: lights','    case MAP_TIDEHAVEN: lights = sStreetLights_Tidehaven; count = ARRAY_COUNT(sStreetLights_Tidehaven) - (VarGet(VAR_TIDEHAVEN_BEACON) < 3); break; // the last one is the lighthouse\n    case MAP_EVERMERE_LAKESIDE: lights'))
# ---------------- layouts
for n,lid,b,prim in(('Route103Coast','LAYOUT_ROUTE103_COAST',z['route'],'gTileset_EvermereOutdoors'),('Tidehaven','LAYOUT_TIDEHAVEN',z['town'],'gTileset_TidehavenHarbor')):
    p=f'data/layouts/{n}';os.makedirs(R+p,exist_ok=True);b.astype('<u2').tofile(R+p+'/map.bin');np.array([97|1<<10|1<<12]*4,'<u2').tofile(R+p+'/border.bin')
    f=R+'data/layouts/layouts.json';j=json.load(open(f));l=dict(next(x for x in j['layouts'] if x.get('id')=='LAYOUT_EVERMERE_LAKESIDE'));l.update(id=lid,name=n+'_Layout',width=b.shape[1],height=b.shape[0],primary_tileset=prim,secondary_tileset='gTileset_EvermereCoast',border_filepath=p+'/border.bin',blockdata_filepath=p+'/map.bin')
    k=[i for i,x in enumerate(j['layouts']) if x.get('id')==lid]
    if k:j['layouts'][k[0]]=l
    else:j['layouts'].append(l)
    json.dump(j,open(f,'w'),indent=2)
print('ok')
for f,l in json.load(open('lit.json')).items():open(R+f'data/tilesets/'+('primary/tidehaven_harbor' if f!='12' else 'secondary/evermere_coast')+f'/palettes/{f}.pla','w').write('# colours that turn into lit windows at night\n'+'\n'.join(map(str,l))+'\n')
