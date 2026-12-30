import numpy as np
from PIL import Image
R='/home/claude/repo/graphics/field_effects/pics/ambient/'
P=['000000','101018','303040','505868','9098b0','d8e0f0','f8f8f8','b82088','f04098','ffb0d8','c07018','f8b030','fff098','2070c8','38b8f0','b0f8f8']
sh=np.zeros((48,32),np.uint8)
def car(o,a,b,c,kind):
    def r(x0,y0,x1,y1,v):o[y0:y1,x0:x1]=v
    if kind==0:   # sports car, nose to the right
        r(9,2,21,3,1);r(7,3,23,7,1);r(9,3,20,4,5);r(8,4,14,7,14);r(15,4,22,7,14);r(9,4,11,5,6);r(16,4,18,5,6)
        r(2,7,29,8,1);r(1,8,31,12,1);r(2,8,29,9,c);r(2,9,30,10,b);r(2,10,30,11,a);r(27,8,30,9,6);r(1,9,3,10,8);r(4,12,28,13,1);r(5,13,11,14,b);r(20,13,26,14,b);r(6,14,10,15,a);r(21,14,25,15,a)
    if kind==1:   # van
        r(4,1,25,2,1);r(3,2,27,11,1);r(4,2,25,3,c);r(4,3,26,10,b);r(20,4,27,7,14);r(21,4,23,5,6);r(5,5,17,8,2);r(6,6,9,7,6);r(11,6,16,7,c);r(27,7,30,11,1);r(26,8,29,10,b);r(28,8,30,9,6);r(3,9,28,10,a);r(3,11,29,12,1);r(6,12,12,13,b);r(20,12,26,13,b);r(7,13,11,14,a);r(21,13,25,14,a)
    if kind==2:   # long taxi with a roof light
        r(13,0,17,1,6);r(12,1,18,2,1);r(8,2,24,6,1);r(9,2,23,3,b);r(9,3,14,6,14);r(15,3,19,6,14);r(20,3,23,6,14);r(9,3,10,4,6);r(15,3,16,4,6)
        r(1,6,30,7,1);r(0,7,32,11,1);r(1,7,30,8,c);r(1,8,31,9,b);r(1,9,31,10,a);r(29,7,31,8,6);r(0,8,2,9,8);r(8,8,24,9,1);[r(x,8,x+2,9,6) for x in range(8,24,4)];r(3,11,29,12,1);r(4,12,10,13,b);r(21,12,27,13,b)
car(sh[0:16],7,8,9,0);car(sh[16:32],13,14,15,1);car(sh[32:48],10,11,12,2)
i=Image.fromarray(sh,'P');q=[int(c[k:k+2],16) for c in P for k in(0,2,4)];i.putpalette(q);i.save(R+'hover_cars.png',bits=4)
open(R+'hover_cars.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(q[k*3:k*3+3]) for k in range(16)))
i.convert('RGB').resize((320,480),0).save('/tmp/fr/cars.png')
p='/home/claude/repo/src/multiverse_ambient.c';s=open(p).read()
if 'TAG_CAR' not in s:
    s=s.replace('#define TAG_SHADOW    0x2E55\n','#define TAG_SHADOW    0x2E55\n#define TAG_CAR       0x2E56 // tiles and palette\n')
    s=s.replace('static const u16 sSpace_Pal[]','static const u32 sHoverCars_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/hover_cars.png", ".4bpp", "-mwidth 4 -mheight 2");\nstatic const u16 sHoverCars_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/hover_cars.pal", ".gbapal");\nstatic const u16 sSpace_Pal[]')
    s=s.replace('static EWRAM_DATA u8 sAmbientClock = 0;','static EWRAM_DATA u16 sTrafficTimer = 0;\nstatic EWRAM_DATA u8 sAmbientClock = 0;')
    s=s.replace('// ---------------------------------------------------------------- birds','''// ---------------------------------------------------------------- traffic over the city

#define HOVER_CARS     3 // kinds
#define TRAFFIC_LANES  4

static void SpriteCB_HoverCar(struct Sprite *sprite)
{
    s32 x;

    sprite->data[0]++;
    sprite->x += sprite->data[1];
    sprite->y2 = gSineTable[(sprite->data[0] * 4) & 0xFF] / 160;
    x = ScreenX(sprite);
    if (sprite->data[1] > 0 ? x > DISPLAY_WIDTH + 40 : x < -40)
        DestroySprite(sprite);
}

// Cars keep to lanes high above the streets. Every lane has its own direction, so they never meet head on.
static void UpdateTraffic(void)
{
    static const u8 sLaneY[TRAFFIC_LANES] = {10, 34, 126, 148};
    u32 palette, lane, i, count = 0;
    s32 dir;
    struct Sprite *sprite;

    if (sTrafficTimer != 0)
    {
        sTrafficTimer--;
        return;
    }
    sTrafficTimer = 40 + Random() % 80;
    lane = Random() % TRAFFIC_LANES;
    for (i = 0; i < MAX_SPRITES; i++)
    {
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_HoverCar)
        {
            count++;
            if (gSprites[i].data[2] == lane)
                return;
        }
    }
    palette = LoadPal(sHoverCars_Pal, TAG_CAR);
    if (count >= 3 || palette == 0xFF || !HasRoom(1, 0) || !LoadGfx(sHoverCars_Gfx, sizeof(sHoverCars_Gfx), TAG_CAR))
        return;
    dir = lane % 2 ? -1 : 1;
    sprite = CreateAmbientSprite(&sOam_32x16, TAG_CAR, palette, SpriteCB_HoverCar, dir > 0 ? -24 : DISPLAY_WIDTH + 24, sLaneY[lane], 1);
    if (sprite == NULL)
        return;
    sprite->oam.priority = 1;
    sprite->oam.tileNum = sprite->sBase + Random() % HOVER_CARS * 8;
    sprite->data[1] = dir * (2 + Random() % 2);
    sprite->data[2] = lane;
    sprite->hFlip = dir < 0;
    sprite->oam.matrixNum = dir < 0 ? ST_OAM_HFLIP : 0;
}

// ---------------------------------------------------------------- birds''',1)
    s=s.replace('''        UpdateSpace();
        return;
    }
    if (!MapHas''','''        UpdateSpace();
        return;
    case MAPSEC_NEON_CITY:
        UpdateSpace();
        UpdateTraffic();
        return;
    }
    if (!MapHas''');open(p,'w').write(s)
