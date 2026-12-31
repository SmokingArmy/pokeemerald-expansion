"""Costume tiles, maps, palettes and tables -> repo"""
import pickle,numpy as np,os,re
from PIL import Image
os.chdir('/home/claude/repo')
res,out,PALS,names,ST=pickle.load(open('/home/claude/w/outfits/cut.pkl','rb'))
G='graphics/object_events/outfits/';os.makedirs(G,exist_ok=True)
def tiles_png(t,p,f):
    t=list(t)
    while len(t)%16:t.append(np.zeros((8,8),int))
    a=np.concatenate([np.concatenate(t[i:i+16],1) for i in range(0,len(t),16)]).astype(np.uint8);i=Image.fromarray(a);i.putpalette([int(v) for c in p for v in c][:48]);i.save(f,bits=4)
N={'cape':'NexusCape','casual':'Everyday','rift':'RiftRunner','star':'StarWalker','frost':'FrostNova','agent':'DarkAgent'}
SN={'normal':'Normal','machbike':'MachBike','surfing':'Surfing','fieldmove':'FieldMove','fishing':'Fishing','jet':'JetPack','hover':'Hoverboard'}
AN=dict(normal='sAnimTable_BrendanMayNormal',machbike='sAnimTable_Standard',surfing='sAnimTable_Surfing',fieldmove='sAnimTable_FieldMove',fishing='sAnimTable_Fishing',jet='sAnimTable_Surfing',hover='sAnimTable_Hoverboard')
H=['// Made by docs/build_scripts/outfits/install.py: every costume frame is a list of shared 8x8 tiles.\n']
for g in res:
    tiles,maps=res[g];gg='Male' if g=='male' else 'Female'
    tiles_png(tiles,PALS['casual',g],G+f'tiles_{g}.png')
    H.append(f'static const u32 sOutfitTiles_{gg}[] = INCGFX_U32("{G}tiles_{g}.png", ".4bpp");\n')
    b=[];off={}
    for (n,k),m in maps.items():off[n,k]=len(b);b+=m
    open(G+f'map_{g}.bin','wb').write(np.array(b,'<u2').tobytes())
    H.append(f'static const u16 sOutfitMap_{gg}[] = INCBIN_U16("{G}map_{g}.bin");\n')
    res[g]=(tiles,maps,off)
    # the everyday hoverboard pictures, cut the same way
    h=Image.open(f'graphics/object_events/pics/people/multiverse_test/multiverse_{g}_hoverboard.png');a=np.array(h);pool={bytes(64):0};tl=[np.zeros((8,8),np.uint8)];m=[]
    for f in range(27):
        for y in range(0,64,8):
            for x in range(0,64,8):
                t=a[y:y+8,f*64+x:f*64+x+8];q=t.tobytes()
                if q not in pool:pool[q]=len(tl);tl.append(t)
                m.append(pool[q])
    pp=h.getpalette()[:48];pp+=[0]*(48-len(pp));tiles_png(tl,np.array(pp).reshape(16,3),G+f'hoverboard_{g}.png');open(G+f'hoverboard_{g}.bin','wb').write(np.array(m,'<u2').tobytes());print(g,'hoverboard',len(tl)*32+len(m)*2)
    H.append(f'static const u32 sHoverboardTiles_{gg}[] = INCGFX_U32("{G}hoverboard_{g}.png", ".4bpp");\nstatic const u16 sHoverboardMap_{gg}[] = INCBIN_U16("{G}hoverboard_{g}.bin");\n')
    H.append(f'static const struct TiledFrames sTiledFrames_Hoverboard{gg} = {{sHoverboardTiles_{gg}, sHoverboardMap_{gg}}};\nstatic const struct SpriteFrameImage sPicTable_Hoverboard{gg}[] = {{overworld_tiled_frames(sTiledFrames_Hoverboard{gg}, 8, 8)}};\n')
H.append('''
#define OUTFIT_INFO(palTag, px, anim, trk, refl, pics) { \\
    .tileTag = TAG_NONE, .paletteTag = palTag, .reflectionPaletteTag = refl, .size = px * px / 2, .width = px, .height = px, \\
    .paletteSlot = PALSLOT_PLAYER, .shadowSize = SHADOW_SIZE_M, .inanimate = FALSE, .compressed = FALSE, .tracks = trk, \\
    .oam = &gObjectEventBaseOam_##px##x##px, .subspriteTables = sOamTables_##px##x##px, .anims = anim, .images = pics}

''')
infos=[];tag=0x1A90;tags=[];pals=[];gfx=[];cnt=0
for n in names:
    for g in res:
        gg='Male' if g=='male' else 'Female';off=res[g][2];snake=re.sub(r'(?<!^)([A-Z])',r'_\1',N[n]).upper()
        pt=f'OBJ_EVENT_PAL_TAG_{snake}_{gg.upper()}'
        if n!='cape':tags.append(f'#define {pt} 0x{tag:X}\n');tag+=1
        low=snake.lower();open(f'graphics/object_events/palettes/{low}_{g}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in PALS[n,g]))
        H.append(f'const u16 gObjectEventPal_{N[n]}{gg}[] = INCGFX_U16("graphics/object_events/palettes/{low}_{g}.pal", ".gbapal");\n');pals.append(f'    {{gObjectEventPal_{N[n]}{gg}, {pt}}},\n')
        for k in ST:
            id=f'{N[n]}{gg}{SN[k]}';px=64 if k=='hover' else 32
            H.append(f'static const struct TiledFrames sTiledFrames_{id} = {{sOutfitTiles_{gg}, &sOutfitMap_{gg}[{off[n,k]}]}};\nstatic const struct SpriteFrameImage sPicTable_{id}[] = {{overworld_tiled_frames(sTiledFrames_{id}, {px//8}, {px//8})}};\n')
            trk={'machbike':'TRACKS_BIKE_TIRE','hover':'TRACKS_NONE'}.get(k,'TRACKS_FOOT');refl='OBJ_EVENT_PAL_TAG_NONE' if k in('surfing','jet') else 'OBJ_EVENT_PAL_TAG_BRIDGE_REFLECTION'
            infos.append(f'    OUTFIT_INFO({pt}, {px}, {AN[k]}, {trk}, {refl}, sPicTable_{id}),\n')
pv=[h for h in H if h.startswith('const u16 gObjectEventPal')];H=[h for h in H if h not in pv]
H.append('\n// outfit by outfit: seven states of the boy, seven of the girl (enum OutfitState in outfit_menu.h)\nstatic const struct ObjectEventGraphicsInfo sOutfitGraphicsInfos[NUM_OBJ_EVENT_GFX_OUTFITS] =\n{\n'+''.join(infos)+'};\n')
open('src/data/object_events/outfits.h','w').write(''.join(H))
open('src/data/object_events/outfit_palettes.h','w').write(''.join(pv))
pickle.dump((tags,pals),open('/home/claude/w/outfits/wire.pkl','wb'));print(''.join(tags),len(infos))
