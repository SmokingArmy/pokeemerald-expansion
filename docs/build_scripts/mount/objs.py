"""Two things of the mountain that move or are picked up: the mine cart and the geodes"""
from kit import *
def cart():
    i=Image.new('RGBA',(32,32),(0,0,0,0));d=ImageDraw.Draw(i);K=C('201820');w=[C('d0a068'),C('a07040'),C('704828')];g=[C('c0c8d0'),C('808890'),C('505860')]
    d.polygon([(2,11),(29,11),(26,26),(5,26)],fill=K);d.polygon([(4,13),(27,13),(25,25),(6,25)],fill=w[1]);d.rectangle((4,13,27,13),fill=w[0])
    for y in(17,21):d.line((5,y,26,y),fill=w[2]);d.line((5,y+1,26,y+1),fill=w[0])
    for x in(8,22):d.line((x,12,x+(1 if x<15 else -1),25),fill=g[0]);d.line((x+1,12,x+1+(1 if x<15 else -1),25),fill=g[2])
    d.rectangle((1,9,30,12),fill=K);d.rectangle((2,10,29,11),fill=g[1]);d.line((2,10,29,10),fill=g[0])
    for x in(9,22):d.ellipse((x-4,23,x+4,31),fill=K);d.ellipse((x-3,24,x+3,30),fill=g[1]);d.ellipse((x-1,26,x+1,28),fill=g[0]);d.point((x,27),fill=K)
    return i
def geode():
    i=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(i);K=C('201820');s=[C('c0c8d0'),C('808890'),C('505860')];v=[C('f8e8f8'),C('c890f0'),C('8048b8')]
    d.ellipse((1,4,14,15),fill=K);d.ellipse((2,5,13,14),fill=s[1]);d.ellipse((3,5,9,9),fill=s[0]);d.arc((2,5,13,14),20,150,fill=s[2]);d.polygon([(6,7),(11,6),(13,9),(10,12),(6,11)],fill=K);d.polygon([(7,8),(11,7),(12,9),(10,11),(7,10)],fill=v[2]);d.line((8,8,10,8),fill=v[1]);d.point((9,9),fill=v[1]);d.point((8,8),fill=v[0]);d.point((11,9),fill=v[0]);return i
def save():
    P=[(152,216,152)];ims=[cart(),geode()]
    for im in ims:
        a=np.array(im)
        for c in a[a[...,3]>0][:,:3]:
            t=tuple(int(v)//8*8 for v in c)
            if t not in P:P.append(t)
    print('colours',len(P)-1);assert len(P)<=16;P2=P+[(0,0,0)]*(16-len(P))
    for im,n in zip(ims,('mine_cart','geode')):
        a=np.array(im);o=np.zeros(a.shape[:2],np.uint8)
        for y,x in np.argwhere(a[...,3]>0):o[y,x]=P.index(tuple(int(v)//8*8 for v in a[y,x,:3]))
        q=Image.fromarray(o,'P');q.putpalette([v for c in P2 for v in c]);q.save(R+f'graphics/object_events/pics/misc/{n}.png',bits=4)
    open(R+'graphics/object_events/palettes/mine.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in P2))
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        if b in s:continue
        assert a in s,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
if __name__=='__main__':
    save();D='src/data/object_events/'
    ed('include/constants/event_objects.h',('    NUM_OBJ_EVENT_GFX,','    OBJ_EVENT_GFX_MINE_CART,\n    OBJ_EVENT_GFX_GEODE,\n    NUM_OBJ_EVENT_GFX,'),('#define OBJ_EVENT_PAL_TAG_TRUCK                   0x110D','#define OBJ_EVENT_PAL_TAG_TRUCK                   0x110D\n#define OBJ_EVENT_PAL_TAG_MINE                    0x11A7'))
    ed(D+'object_event_graphics.h',('const u16 gObjectEventPal_Truck[]','const u32 gObjectEventPic_MineCart[] = INCGFX_U32("graphics/object_events/pics/misc/mine_cart.png", ".4bpp");\nconst u32 gObjectEventPic_Geode[] = INCGFX_U32("graphics/object_events/pics/misc/geode.png", ".4bpp");\nconst u16 gObjectEventPal_Mine[] = INCGFX_U16("graphics/object_events/palettes/mine.pal", ".gbapal");\nconst u16 gObjectEventPal_Truck[]'))
    ed(D+'object_event_pic_tables.h',('static const struct SpriteFrameImage sPicTable_Truck[] = {','static const struct SpriteFrameImage sPicTable_MineCart[] = {\n    obj_frame_tiles(gObjectEventPic_MineCart),\n};\n\nstatic const struct SpriteFrameImage sPicTable_Geode[] = {\n    obj_frame_tiles(gObjectEventPic_Geode),\n};\n\nstatic const struct SpriteFrameImage sPicTable_Truck[] = {'))
    ed(D+'object_event_graphics_info_pointers.h',('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Truck;','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MineCart;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Geode;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Truck;'),('    [OBJ_EVENT_GFX_TRUCK] =  ','    [OBJ_EVENT_GFX_MINE_CART] =                &gObjectEventGraphicsInfo_MineCart,\n    [OBJ_EVENT_GFX_GEODE] =                    &gObjectEventGraphicsInfo_Geode,\n    [OBJ_EVENT_GFX_TRUCK] =  '))
    b=''
    for n,z,q in(('MineCart',32,512),('Geode',16,128)):b+=f'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{n} = {{\n    .tileTag = TAG_NONE,\n    .paletteTag = OBJ_EVENT_PAL_TAG_MINE,\n    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,\n    .size = {q},\n    .width = {z},\n    .height = {z},\n    .paletteSlot = PALSLOT_NPC_SPECIAL,\n    .shadowSize = SHADOW_SIZE_NONE,\n    .inanimate = TRUE,\n    .compressed = FALSE,\n    .tracks = TRACKS_NONE,\n    .oam = &gObjectEventBaseOam_{z}x{z},\n    .subspriteTables = sOamTables_{z}x{z},\n    .anims = sAnimTable_Inanimate,\n    .images = sPicTable_{n},\n}};\n\n'
    ed(D+'object_event_graphics_info.h',('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Truck = {',b+'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Truck = {'))
    ed('src/event_object_movement.c',('    {gObjectEventPal_Truck,                 OBJ_EVENT_PAL_TAG_TRUCK},','    {gObjectEventPal_Mine,                  OBJ_EVENT_PAL_TAG_MINE},\n    {gObjectEventPal_Truck,                 OBJ_EVENT_PAL_TAG_TRUCK},'))
    w=Image.new('RGB',(200,140),C('706858'));a=cart().resize((128,128),0);w.paste(a,(4,4),a);a=geode().resize((64,64),0);w.paste(a,(134,40),a);w.save('/tmp/fr/z.png')
