import re,json
N='cindrite cinderoid obsidinova dewlune tidalune abyslune astrobud florastra verdastra'.split();C=str.capitalize
def sub(p,a,b):
    s=open(p).read();assert a in s,(p,a);open(p,'w').write(s.replace(a,b,1))
g=open('/tmp/g.txt').read();g=re.sub(r'INCGFX_COMP\("([^"]+)"\)',r'INCGFX_COMP("\1", ".4bpp", "-mwidth 4 -mheight 4")',g)
sub('src/data/graphics/pokemon.h','    const u32 gMonFrontPic_Omnexion[]',g+'    const u32 gMonFrontPic_Omnexion[]')
sub('src/data/object_events/object_event_pic_tables_followers.h','static const struct SpriteFrameImage sPicTable_Omnexion[]',''.join(f'static const struct SpriteFrameImage sPicTable_{C(n)}[] = {{\n    overworld_ascending_frames(gObjectEventPic_{C(n)}, 4, 4),\n}};\n' for n in N)+'static const struct SpriteFrameImage sPicTable_Omnexion[]')
sub('src/graphics.c','icon_palettes/pal6.pal", ".gbapal"),\n','icon_palettes/pal6.pal", ".gbapal"),\n    INCGFX_U16("graphics/pokemon/icon_palettes/pal7.pal", ".gbapal"), // Multiverse starters\n')
sub('src/pokemon_icon.c','POKE_ICON_BASE_PAL_TAG + 6 },\n','POKE_ICON_BASE_PAL_TAG + 6 },\n    { gMonIconPalettes[7], POKE_ICON_BASE_PAL_TAG + 7 },\n')
# dex orders
sp=open('src/data/pokemon/species_info/multiverse_families.h').read()
W={n:(int(re.search(r'SPECIES_'+n.upper()+r'\].*?\.weight = (\d+)',sp,re.S)[1]),int(re.search(r'SPECIES_'+n.upper()+r'\].*?\.height = (\d+)',sp,re.S)[1])) for n in N}
p='src/data/pokemon/pokedex_orders.h';s=open(p).read();A=re.split(r'(?=const u16 gPokedexOrder_)',s);print(len(A),[a[:40] for a in A[1:]])
out=[]
for a in A:
    if 'Alphabetical' in a[:60]:
        L=a.split('\n')
        for n in N:
            i=next(i for i,l in enumerate(L) if (m:=re.match(r'\s+NATIONAL_DEX_(\w+),',l)) and m[1]>n.upper() and m[1][0].isalpha() and m[1]!='NONE')
            L.insert(i,f'    NATIONAL_DEX_{n.upper()},')
        a='\n'.join(L)
    elif 'Weight' in a[:60] or 'Height' in a[:60]:
        k=0 if 'Weight' in a[:60] else 1;pat=r'/ ([\d.]+) ?kg' if k==0 else r'/ ([\d.]+) ?m'
        for n in N:
            L=a.split('\n');v=W[n][k]/10;i=[j for j,l in enumerate(L) if (m:=re.search(pat,l)) and float(m[1])>v]
            i=i[0] if i else len(L)-2;L.insert(i,f'    NATIONAL_DEX_{n.upper()},');a='\n'.join(L)
    out.append(a)
open(p,'w').write(''.join(out))
# the starter forest
p='data/maps/EvermereStarterGrove/scripts.inc';s=open(p).read()
for a,b in(('TREECKO','ASTROBUD'),('TORCHIC','CINDRITE'),('MUDKIP','DEWLUNE')):s=s.replace(a,b).replace('Choose'+C(a),'Choose'+C(b)).replace('Text'+C(a),'Text'+C(b))
open(p,'w').write(s)
p='data/maps/EvermereStarterGrove/map.json';s=open(p).read()
for i,a,b in((16636,'Treecko','Astrobud'),(16639,'Torchic','Cindrite'),(16642,'Mudkip','Dewlune')):s=s.replace(f'"graphics_id": "{i}"',f'"graphics_id": "OBJ_EVENT_GFX_SPECIES({b.upper()})"').replace('Choose'+a,'Choose'+b)
open(p,'w').write(s)
