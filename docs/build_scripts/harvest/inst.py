import sys,os,re,json,numpy as np
from PIL import Image
R='/home/claude/repo/';z=np.load('final.npz');d=z['d']
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        if b in s:continue
        assert s.count(a)>=1,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
def png(ts,path):
    n=len(ts);a=np.zeros(((n+15)//16*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
P={k:z['pal%d'%k] for k in(4,6,9,10,12)};O_='data/tilesets/primary/evermere_outdoors';E_='data/tilesets/secondary/evermere_town'
H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
for n,q,sec,T,m,a,src,new in(('BellinHarvest','primary/bellin_harvest',0,z['TP'],z['PM'],z['PA'],O_,(4,)),('BellinHarvestB','secondary/bellin_harvest_b',1,z['T'],z['SM'],z['SA'],E_,(6,9,10,12))):
    q='data/tilesets/'+q;os.makedirs(R+q+'/palettes',exist_ok=True);png(T,R+q+'/tiles.png');m.astype('<u2').tofile(R+q+'/metatiles.bin');a.astype('<u2').tofile(R+q+'/metatile_attributes.bin')
    for k in range(16):
        t='JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in P[k]) if k in new else open(R+src+f'/palettes/{k:02d}.pal',newline='').read().replace('\r\n','\n').replace('\n','\r\n');open(R+q+f'/palettes/{k:02d}.pal','w',newline='').write(t)
    if f'gTileset_{n} =' not in H:
        b=f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {"TRUE" if sec else "FALSE"},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {"NULL" if sec else "InitTilesetAnim_Evermere"},\n}};\n\n'
        H=H.replace('const struct Tileset gTileset_EvermereOutdoors =',b+'const struct Tileset gTileset_EvermereOutdoors =')
        i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{q}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{q}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
        i=M.index('const u16 gMetatiles_EvermereOutdoors[]');M=M[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{q}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{q}/metatile_attributes.bin");\n'+M[i:]
open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(M)
f=R+'data/layouts/layouts.json';j=json.load(open(f));l=next(x for x in j['layouts'] if x.get('id')=='LAYOUT_OLDALE_TOWN');l['primary_tileset']='gTileset_BellinHarvest';l['secondary_tileset']='gTileset_BellinHarvestB';json.dump(j,open(f,'w'),indent=2);d.astype('<u2').tofile(R+l['blockdata_filepath'])
# lit windows: glass blues
lit={}
for k in(9,10):lit[k]=[i for i in range(1,16) if P[k][i][2]>P[k][i][0]+45 and P[k][i][2]>150]
print('blues',{k:[(i,tuple(int(v) for v in P[k][i])) for i in v] for k,v in lit.items()});LIT=json.load(open('lit.json')) if os.path.exists('lit.json') else {}
for k,v in LIT.items():open(R+f'data/tilesets/secondary/bellin_harvest_b/palettes/{int(k):02d}.pla','w').write('# colours that turn into lit windows at night\n'+'\n'.join(map(str,v))+'\n')
# the doors' frames in the new palettes, always from the first version
import subprocess
def old(p):return subprocess.run(['git','-C',R,'show','backup-before-autumn:'+p],capture_output=True).stdout
import io
s=open(R+'src/field_door.c').read()
for n,f_,opal,pfile,g,(x,y),om in(('BellinHouse1','bellin_house1',0,O_+'/palettes/00.pal',9,(11,15),545),('BellinHouse2','bellin_house2',9,'data/tilesets/secondary/bellin_town/palettes/09.pal',10,(11,35),564),('BellinGlass','bellin_glass',2,O_+'/palettes/02.pal',10,(31,28),578)):
    im=np.array(Image.open(io.BytesIO(old('graphics/door_anims/'+f_+'.png'))));pal=np.array([[int(v) for v in q.split()] for q in old(pfile).decode().split('\n')[3:19]]);rgb=pal[im].astype(float)
    def enc(g):o=((rgb[:,:,None]-P[g][None,None,1:])**2*np.array([1.4,2,1.4])).sum(3).argmin(2)+1;o[im==0]=0;return o.astype(np.uint8)
    def put(name,g):i=Image.fromarray(enc(g),'P');i.putpalette([v for k in range(16) for v in(k*17,)*3]);i.save(R+f'graphics/door_anims/{name}.png',bits=4)
    put(f_,g);s=re.sub(r'(sDoorAnimPalettes_'+n+r'\[\] = \{)[^}]*',lambda m:m[1]+', '.join([str(g)]*8),s);s=re.sub(r'\.metatileNum = \d+, \.tileset = &gTileset_Bellin\w+,(?=[^\n]*sDoorAnimTiles_'+n+',)','.metatileNum = %d, .tileset = &gTileset_BellinHarvest%s,'%(int(d[y,x])&1023,'B' if int(d[y,x])&1023>511 else ''),s)
    if n=='BellinGlass':                               # the shop's glass door has the other palette
        put('bellin_glass_mart',9);mid=int(d[27,11])&1023
        if 'BellinGlassMart' not in s:
            s=s.replace('static const u8 sDoorAnimTiles_BellinGlass[]','static const u8 sDoorAnimTiles_BellinGlassMart[] = INCGFX_U8("graphics/door_anims/bellin_glass_mart.png", ".4bpp");\nstatic const u8 sDoorAnimTiles_BellinGlass[]',1).replace('static const u8 sDoorAnimPalettes_BellinGlass[]','static const u8 sDoorAnimPalettes_BellinGlassMart[] = {9, 9, 9, 9, 9, 9, 9, 9};\nstatic const u8 sDoorAnimPalettes_BellinGlass[]',1)
            L=next(q for q in s.split('\n') if 'sDoorAnimTiles_BellinGlass,' in q);s=s.replace(L,L+'\n'+L.replace('BellinGlass,','BellinGlassMart,'),1)
        s=re.sub(r'\.metatileNum = \d+, \.tileset = &gTileset_Bellin\w+,(?=[^\n]*sDoorAnimTiles_BellinGlassMart,)','.metatileNum = %d, .tileset = &gTileset_BellinHarvest%s,'%(mid,'B' if mid>511 else ''),s)
s=s.replace('extern const struct Tileset gTileset_BellinTown;','extern const struct Tileset gTileset_BellinHarvest;\nextern const struct Tileset gTileset_BellinHarvestB;');open(R+'src/field_door.c','w').write(s)
ed('src/battle_setup.c',('|| gMapHeader.regionMapSectionId == MAPSEC_TIDEHAVEN)','|| gMapHeader.regionMapSectionId == MAPSEC_TIDEHAVEN || gMapHeader.regionMapSectionId == MAPSEC_OLDALE_TOWN)'))
ed('src/data/multiverse_street_lights.h',('{408, 545}, {360, 273}, {344, 545}','{408, 529}, {360, 273}, {344, 545}'))
# ---------------- falling leaves
os.makedirs(R+'graphics/field_effects/pics/ambient',exist_ok=True)
F=['..22....','.2331...','23331...','.23331..','..2331..','...11...','........','........'],['........','..222...','.23331..','2333331.','.11111..','........','........','........'],['....2...','...231..','..2331..','..2331..','..231...','...1....','........','........'],['........','........','.22222..','2333331.','..1111..','........','........','........']
a=np.zeros((32,8),np.uint8)
for k,f_ in enumerate(F):
    for y,r in enumerate(f_):
        for x,c in enumerate(r):a[k*8+y,x]=0 if c=='.' else int(c)
b=np.concatenate([a,np.where(a>0,a+3,0),np.where(a>0,a+6,0)]).astype(np.uint8);i=Image.fromarray(b,'P');i.putpalette([v for k in range(16) for v in(k*17,)*3]);i.save(R+'graphics/field_effects/pics/ambient/leaf.png',bits=4)
C=['0 0 0','160 72 24','224 120 48','248 176 80','128 32 32','200 64 48','232 104 72','144 104 24','216 168 48','248 224 112'];open(R+'graphics/field_effects/pics/ambient/leaf.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+'\r\n'.join(C+['0 0 0']*6)+'\r\n')
LV='''// Autumn in Bellin: leaves come off the trees and sway down
static void SpriteCB_Leaf(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0];

    sprite->x2 = (gSineTable[(t * 3 + sprite->data[2]) & 0xFF] * 10) / 256 - t / 3;
    sprite->y2 = t * sprite->data[1] / 16;
    if (t % 10 == 0)
        sprite->data[3] = (sprite->data[3] + 1) & 3;
    sprite->oam.tileNum = sprite->sBase + sprite->data[4] * 4 + sprite->data[3];
    if (t > 260 || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_OLDALE_TOWN) || ScreenY(sprite) > DISPLAY_HEIGHT + 8 || ScreenY(sprite) < -40 || ScreenX(sprite) < -16 || ScreenX(sprite) > DISPLAY_WIDTH + 40)
        DestroySprite(sprite);
}

static void UpdateLeaves(void)
{
    static const struct OamData sOamLeaf = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
    struct Sprite *sprite;
    u32 palette;

    if (sAmbientClock % 24 != 0 || CountSprites(SpriteCB_Leaf) >= 7 || !HasRoom(2, 0))
        return;
    palette = LoadPal(sLeaf_Pal, TAG_LEAF);
    if (palette == 0xFF || !LoadGfx(sLeaf_Gfx, sizeof(sLeaf_Gfx), TAG_LEAF))
        return;
    sprite = CreateAmbientSprite(&sOamLeaf, TAG_LEAF, palette, SpriteCB_Leaf, 10 + Random() % (DISPLAY_WIDTH + 30), Random() % 90 - 10, 1);
    if (sprite != NULL)
    {
        sprite->data[1] = 6 + Random() % 6;
        sprite->data[2] = Random() & 0xFF;
        sprite->data[4] = Random() % 3;
        sprite->oam.tileNum = sprite->sBase + sprite->data[4] * 4;
    }
}

'''
p=R+'src/multiverse_ambient.c';s=open(p).read()
if 'UpdateLeaves' not in s:
    s=s.replace('#define TAG_STREET_PAL','#define TAG_LEAF        0x2E5A // tiles and palette\n#define TAG_STREET_PAL',1).replace('static const u16 sSpace_Pal[]','static const u32 sLeaf_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/leaf.png", ".4bpp");\nstatic const u16 sLeaf_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/leaf.pal", ".gbapal");\nstatic const u16 sSpace_Pal[]',1)
    s=s.replace('// Runs every frame in the overworld\n',LV+'// Runs every frame in the overworld\n',1).replace('    if (sAmbientClock % 8 == 0)\n        UpdateStreetLights();','    if (sAmbientClock % 8 == 0)\n        UpdateStreetLights();\n    if (section == MAPSEC_OLDALE_TOWN)\n        UpdateLeaves();',1);open(p,'w').write(s)
print('installed')
