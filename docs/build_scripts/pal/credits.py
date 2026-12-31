# credits: OMNEXION runs through the landscapes, LUMINEX catches up (their overworld walk cycles)
from PIL import Image
import os
os.chdir('/home/claude/repo')
for name,out,seq,dy in (('omnexion','brendan',[7,6,8,6,6,6,6],-5),('luminex','may',[4,5,4,5,4,4,4],-5)):
    im=Image.open(f'graphics/pokemon/{name}/overworld.png')
    o=Image.new('P',(64,448),0);o.putpalette(im.getpalette()[:48])
    for k,f in enumerate(seq):
        c=im.crop((f*64,0,f*64+64,64))
        o.paste(c.crop((0,-dy,64,64)),(0,k*64))
    o.save(f'graphics/intro/scene_2/{out}_credits.png',bits=4)
def sub(p,a,b,n=1):
    s=open(p).read()
    if b in s:return
    assert s.count(a)==n,(p,a,s.count(a))
    open(p,'w').write(s.replace(a,b))
sub('src/credits.c','        if (gSaveBlock2Ptr->playerGender == MALE)\n        {\n            LoadCompressedSpriteSheet(gSpriteSheet_CreditsBrendan);','        if (TRUE) // OMNEXION in the middle for both heroes, LUMINEX catches up\n        {\n            LoadCompressedSpriteSheet(gSpriteSheet_CreditsBrendan);')
s=open('src/credits.c').read()
s=s.replace("            LoadCompressedSpriteSheet(gSpriteSheet_CreditsBicycle);\n","")
s=s.replace("    sprite->invisible = gSprites[sprite->sMonSpriteId].invisible;\n    sprite->oam.objMode","    sprite->invisible = TRUE; // no coloured square behind the POKéMON\n    sprite->oam.objMode")
open('src/credits.c','w').write(s)
p='src/intro_credits_graphics.c';s=open(p).read()
s=s.replace("    sprite->invisible = gSprites[sprite->sPlayerSpriteId].invisible;\n","    sprite->invisible = gSprites[sprite->sPlayerSpriteId].invisible || gMain.vblankCallback != NULL_BIKE;\n") if False else s
for w in('Brendan','May'):
    s=s.replace(f"    u8 bicycleSpriteId = CreateSprite(&sSpriteTemplate_{w}Bicycle, x, y + 8, 3);\n    gSprites[bicycleSpriteId].sPlayerSpriteId = playerSpriteId;\n",f"    if (GetSpriteTileStartByTag(TAG_BICYCLE) != 0xFFFF) // no bike in the credits\n    {{\n        u8 bicycleSpriteId = CreateSprite(&sSpriteTemplate_{w}Bicycle, x, y + 8, 3);\n        gSprites[bicycleSpriteId].sPlayerSpriteId = playerSpriteId;\n    }}\n")
open(p,'w').write(s)
sub('src/battle_bg.c','            return BATTLE_ENVIRONMENT_CHAMPION;\n    }','            return gBattleEnvironment == BATTLE_ENVIRONMENT_PALACE_GARDEN ? gBattleEnvironment : BATTLE_ENVIRONMENT_CHAMPION;\n    }')
