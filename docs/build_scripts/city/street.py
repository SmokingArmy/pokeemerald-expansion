"""Dresco street traffic, light pools under the lamps, windows that light up"""
import numpy as np,pickle
from PIL import Image
R='/home/claude/repo/';A=R+'graphics/field_effects/pics/ambient/'
D=pickle.load(open('/home/claude/w/city/cars.pkl','rb'));o=np.zeros((128,64,4),np.uint8)
for n,k in enumerate(('green','black','taxi','van')):
    q=D[k,'left'].copy();h,w=q.shape[:2];q=q[:,::-1]
    o[n*32+31-h:n*32+31,(64-w)//2:(64-w)//2+w]=q
    y=n*32+31;o[y,(64-w)//2+4:(64+w)//2-4]=(24,24,36,255)
m=o[...,3]>0;px=o[m][:,:3]//8*8
q=Image.fromarray(px.reshape(1,-1,3)).quantize(15,method=Image.Quantize.MEDIANCUT,kmeans=6,dither=0);P=[(0,0,0)]+[tuple(v//8*8 for v in q.getpalette()[i*3:i*3+3]) for i in range(15)]
d=((o[:,:,None,:3].astype(int)-np.array(P[1:]))**2).sum(3).argmin(2)+1;d[~m]=0
i=Image.fromarray(d.astype(np.uint8),'P');i.putpalette([v for c in P for v in c]);i.save(A+'street_cars.png',bits=4)
sp=lambda p,f:open(f,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in p));sp(P,A+'street_cars.pal')
i.convert('RGB').resize((256,512),0).save('/tmp/fr/sc.png')
yy,xx=np.mgrid[0:32,0:64];r=np.hypot((xx-31.5)/31,(yy-15.5)/15);z=np.zeros((32,64),np.uint8);ch=(xx+yy)%2==0
z[r<.98]=0;z[(r<.98)&ch&((xx//1+yy)%4<2)]=4;z[(r<.86)]=4;z[(r<.68)&ch]=5;z[r<.58]=5;z[(r<.38)&ch]=6;z[r<.28]=6
L=[(0,0,0),(160,136,64),(240,200,80),(248,248,184),(56,40,8),(96,72,20),(144,112,40)]+[(0,0,0)]*9
i=Image.fromarray(z,'P');i.putpalette([v for c in L for v in c]);i.save(A+'light_pool.png',bits=4);sp(L,A+'street_light.pal')
# window colours that glow after dark
W={'primary/dresco_city/palettes/02':[4,6],'secondary/dresco_city_blocks/palettes/12':[4,8]}
for k,v in W.items():open(R+'data/tilesets/'+k+'.pla','w').write('# colours that turn into lit windows at night\n'+''.join(f'{i}\n' for i in v))
f=R+'src/multiverse_ambient.c';s=open(f).read()
if 'street_cars' not in s:
    s=s.replace('#define TAG_STREET_PAL','#define TAG_STREET_POOL 0x2E58\n#define TAG_STREET_CAR  0x2E59 // tiles and palette\n#define TAG_STREET_PAL',1)
    s=s.replace('static const u32 sHoverCars_Gfx[]','static const u32 sStreetCars_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/street_cars.png", ".4bpp", "-mwidth 8 -mheight 4");\nstatic const u16 sStreetCars_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/street_cars.pal", ".gbapal");\nstatic const u32 sLightPool_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/light_pool.png", ".4bpp");\nstatic const u16 sStreetLight_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/street_light.pal", ".gbapal");\nstatic const u32 sHoverCars_Gfx[]',1)
    s=s.replace('// ---------------------------------------------------------------- birds\n','''// ---------------------------------------------------------------- cars on Dresco's streets

#define STREET_CARS   4 // kinds: green, black, taxi, van
#define STREET_WEST   130 // the closed ends of the streets, in map pixels
#define STREET_EAST   893

#define sCarDir   data[1]
#define sCarLane  data[2]
#define sCarWait  data[3]

// Where the wheels of each lane touch the road. Even lanes go west, odd lanes go east: they keep to the right.
static const s16 sStreetLanes[] = {302, 318, 477, 493, 654, 670, 829, 845, 1006, 1022};

static bool32 IsInTheWay(struct Sprite *car, s32 x, s32 feet)
{
    s32 ahead = (x - ScreenX(car)) * car->sCarDir;

    return ahead > 0 && ahead < 42 && abs(feet - (ScreenY(car) + 15)) < 13;
}

static void SpriteCB_StreetCar(struct Sprite *sprite)
{
    s16 originX, originY;
    s32 x = ScreenX(sprite), mapX;
    bool32 stop = FALSE;

    if (x < -44 || x > DISPLAY_WIDTH + 44 || ScreenY(sprite) < -24 || ScreenY(sprite) > DISPLAY_HEIGHT + 24)
    {
        DestroySprite(sprite);
        return;
    }
    // Wait for people, Pokemon and other cars, and at the end of the open street
    for (u32 i = 0; i < OBJECT_EVENTS_COUNT && !stop; i++)
    {
        if (gObjectEvents[i].active)
        {
            struct Sprite *other = &gSprites[gObjectEvents[i].spriteId];

            stop = IsInTheWay(sprite, ScreenX(other), ScreenY(other) - other->centerToCornerVecY);
        }
    }
    for (u32 i = 0; i < MAX_SPRITES && !stop; i++)
    {
        struct Sprite *other = &gSprites[i];

        if (other != sprite && other->inUse && other->callback == SpriteCB_StreetCar && other->sCarLane == sprite->sCarLane)
        {
            s32 ahead = (ScreenX(other) - x) * sprite->sCarDir;

            stop = ahead > 0 && ahead < 58;
        }
    }
    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    mapX = sprite->x - originX;
    if (sprite->sCarDir > 0 ? mapX > STREET_EAST - 28 : mapX < STREET_WEST + 28)
        stop = TRUE;

    if (stop)
    {
        if (++sprite->sCarWait == 100 && !ArePlayerFieldControlsLocked() && IsInTheWay(sprite, ScreenX(&gSprites[gPlayerAvatar.spriteId]), ScreenY(&gSprites[gPlayerAvatar.spriteId]) + 16))
            PlaySE(SE_BIKE_BELL);
    }
    else
    {
        sprite->sCarWait = 0;
        sprite->x += sprite->sCarDir * (1 + (++sprite->data[0] & 1));
        sprite->y2 = (sprite->data[0] % 24) == 0 ? -1 : 0; // a little bump now and then
    }
    SetObjectSubpriorityByElevation(3, sprite, 1);
}

static void UpdateStreetTraffic(void)
{
    s16 originX, originY;
    s32 lane, dir, x, y, mapX;
    u32 palette, count = 0;
    struct Sprite *sprite;

    if (sTrafficTimer != 0)
    {
        sTrafficTimer--;
        return;
    }
    sTrafficTimer = 30 + Random() % 70;
    lane = Random() % ARRAY_COUNT(sStreetLanes);
    SetSpritePosToMapCoords(MAP_OFFSET, MAP_OFFSET, &originX, &originY);
    y = originY + sStreetLanes[lane] - 15 + gSpriteCoordOffsetY;
    if (y < -14 || y > DISPLAY_HEIGHT + 14)
    {
        sTrafficTimer = 2; // that street is not in sight, try another
        return;
    }
    dir = lane % 2 ? 1 : -1;
    x = dir > 0 ? -38 : DISPLAY_WIDTH + 38;
    mapX = x - gSpriteCoordOffsetX - originX;
    if (mapX < STREET_WEST + 24 || mapX > STREET_EAST - 24)
        return;
    for (u32 i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_StreetCar)
        {
            count++;
            if (gSprites[i].sCarLane == lane && abs(ScreenX(&gSprites[i]) - x) < 90)
                return;
        }
    }
    if (count >= 3 || !HasRoom(1, 0))
        return;
    palette = LoadPal(sStreetCars_Pal, TAG_STREET_CAR);
    if (palette == 0xFF || !LoadGfx(sStreetCars_Gfx, sizeof(sStreetCars_Gfx), TAG_STREET_CAR))
        return;
    sprite = CreateAmbientSprite(&sOam_64x32, TAG_STREET_CAR, palette, SpriteCB_StreetCar, x, y, 100);
    if (sprite == NULL)
        return;
    sprite->oam.priority = 2;
    sprite->oam.tileNum = sprite->sBase + Random() % STREET_CARS * 32;
    sprite->sCarDir = dir;
    sprite->sCarLane = lane;
    sprite->hFlip = dir < 0;
    sprite->oam.matrixNum = dir < 0 ? ST_OAM_HFLIP : 0;
}

// ---------------------------------------------------------------- birds
''',1)
    s=s.replace('''        sprite->data[1] = i;
        sprite->data[2] = gSaveBlock1Ptr->location.mapGroup;
        sprite->data[3] = gSaveBlock1Ptr->location.mapNum;
''','''        sprite->data[1] = i;
        sprite->data[2] = gSaveBlock1Ptr->location.mapGroup;
        sprite->data[3] = gSaveBlock1Ptr->location.mapNum;
        // and the light it throws on the pavement
        if (HasRoom(1, 0) && LoadGfx(sLightPool_Gfx, sizeof(sLightPool_Gfx), TAG_STREET_POOL))
        {
            sprite = CreateAmbientSprite(&sOamPool, TAG_STREET_POOL, palette, SpriteCB_StreetGlow, x, y + 18, 254);
            if (sprite != NULL)
            {
                sprite->data[1] = i | 0x100;
                sprite->data[2] = gSaveBlock1Ptr->location.mapGroup;
                sprite->data[3] = gSaveBlock1Ptr->location.mapNum;
            }
        }
''',1)
    s=s.replace("    const struct Coords16 *lights;\n","    static const struct OamData sOamPool = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(64x32), .size = SPRITE_SIZE(64x32), .priority = 2};\n    const struct Coords16 *lights;\n",1)
    s=s.replace("LoadPal(sStreetGlow_Pal, TAG_STREET_PAL)","LoadPal(sStreetLight_Pal, TAG_STREET_PAL)").replace("x < -16 || y < -16 || x > DISPLAY_WIDTH + 16 || y > DISPLAY_HEIGHT + 16)","x < -40 || y < -36 || x > DISPLAY_WIDTH + 40 || y > DISPLAY_HEIGHT + 36)").replace("if (x < -12 || y < -12 || x > DISPLAY_WIDTH + 12 || y > DISPLAY_HEIGHT + 12)","if (x < -34 || y < -34 || x > DISPLAY_WIDTH + 34 || y > DISPLAY_HEIGHT + 16)")
    s=s.replace("    if (sAmbientClock % 8 == 0)\n        UpdateStreetLights();","    if (sAmbientClock % 8 == 0)\n        UpdateStreetLights();\n    if (gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_DRESCO_CITY) && gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_DRESCO_CITY))\n        UpdateStreetTraffic();",1)
    if '"sound.h"' not in s:s=s.replace('#include "script.h"\n','#include "script.h"\n#include "sound.h"\n',1)
    if 'constants/songs.h' not in s:s=s.replace('#include "constants/layouts.h"\n','#include "constants/layouts.h"\n#include "constants/songs.h"\n',1)
    h=R+'src/data/multiverse_street_lights.h';t=open(h).read();i=t.index("static const u16 sStreetGlow_Pal");open(h,'w').write(t[:i])
    open(f,'w').write(s)
f=R+'src/overworld.c';s=open(f).read()
s=s.replace("[TIME_EVENING] = {.coeff = 4,  .blendColor = 0xA8B0E0,   .isTint = TRUE}","[TIME_EVENING] = {.coeff = 8,  .blendColor = TINT_EVENING, .isTint = TRUE}").replace("[TIME_MORNING] = {.coeff = 4,","[TIME_MORNING] = {.coeff = 2,").replace("[TIME_NIGHT]   = {.coeff = 10,","[TIME_NIGHT]   = {.coeff = 13,").replace("const struct BlendSettings gTimeOfDayBlend[] =","#define TINT_EVENING Q_8_8(0.98) | Q_8_8(0.77) << 8 | Q_8_8(0.66) << 16\n\n// With a tint, coeff only says how brightly windows and other lights glow\nconst struct BlendSettings gTimeOfDayBlend[] =",1) if 'TINT_EVENING' not in s else s;open(f,'w').write(s)
f=R+'src/palette.c';s=open(f).read();a=s.index("void TimeMixPalettes");s=s[:a]+s[a:].replace("coeff0 = tint0 ? 16 : blend0->coeff * 2;","coeff0 = blend0->coeff * 2; // tints use it for the lights only",1).replace("coeff1 = tint1 ? 16 : blend1->coeff * 2;","coeff1 = blend1->coeff * 2;",1);open(f,'w').write(s)
