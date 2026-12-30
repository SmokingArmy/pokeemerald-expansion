from pathlib import Path
import json,csv,zipfile,shutil,hashlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=Path('/mnt/data/Cyberpunk_Native_Family_v01');report=json.loads((R/'manifest.json').read_text());base=R/'data/tilesets/primary/multiverse_cyberpunk_common'
def load(p):
 a=np.array(Image.open(p/'tiles.png')); assert a.shape==(256,128) and a.max()<=15
 t=a.reshape(32,8,16,8).transpose(0,2,1,3).reshape(512,8,8);m=np.fromfile(p/'metatiles.bin',dtype='<u2').reshape(512,8);attrs=np.fromfile(p/'metatile_attributes.bin',dtype='<u2');assert attrs.shape==(512,)
 pals=np.array([[[int(v) for v in l.split()] for l in (p/'palettes'/f'{i:02}.pal').read_text().splitlines()[3:]] for i in range(16)],np.uint8);assert pals.shape==(16,16,3);return t,m,pals
pt,pm,pp=load(base);rendered={}
for st in report:
 name=st['name'];p=R/'data/tilesets'/st['type']/name; t,m,pal=load(p); issec=st['type']=='secondary';alltiles=np.concatenate([pt,t]) if issec else np.concatenate([t,np.zeros_like(t)]);pals=np.concatenate([pp[:6],pal[6:]]) if issec else pp
 used=m&1023; assert (used[used<512]<report[0]['graphics_tiles']).all()
 if issec:assert ((used[used>=512]-512)<st['graphics_tiles']).all()
 else:assert used.max()<512
 assert (m>>12).max()<=12
 # Render from binaries, not source PNG composites.
 a=np.zeros((1024,128,4),np.uint8)
 for i,words in enumerate(m):
  x,y=(i%8)*16,(i//8)*16
  for layer in range(2):
   for k,w in enumerate(words[layer*4:layer*4+4]):
    w=int(w);q=alltiles[w&1023];q=q[:,::-1] if w&1024 else q;q=q[::-1,:] if w&2048 else q;rgb=pals[w>>12][q];yy=y+(k//2)*8;xx=x+(k%2)*8;d=a[yy:yy+8,xx:xx+8];mask=q!=0;d[mask,:3]=rgb[mask];d[mask,3]=255
 pr=R/'review'/name;native=np.array(Image.open(pr/'native_rgba.png'));mask=native[:,:,3]>0;aa=a[:len(native)];assert np.array_equal(aa[mask],native[mask]),name
 Image.fromarray(a).save(pr/'compiled_metatile_atlas.png');rendered[name]=a;st['native_binary_render_matches_opaque_source_pixels']=int(mask.sum());st['validated']=True
print('Verified',len(report),'banks',sum(x['native_binary_render_matches_opaque_source_pixels'] for x in report),'opaque pixels')
# Core atlas proof, original sheet layout and native binary render on the same page.
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';title=ImageFont.truetype(bold,31);sub=ImageFont.truetype(font,18);label=ImageFont.truetype(bold,20)
keys=['multiverse_cyberpunk_yellow_district_core','multiverse_cyberpunk_magenta_district_core','multiverse_cyberpunk_cyan_district_core','multiverse_cyberpunk_gym'];names=['Yellow district','Magenta district','Cyan district','Gym / approach'];W=4*340+40;H=1020;out=Image.new('RGB',(W,H),(20,24,34));d=ImageDraw.Draw(out);d.text((25,18),'MULTIVERSE  /  CYBERPUNK NATIVE FAMILY 01',font=title,fill=(230,240,250));d.text((26,58),'Rendered from compiled metatile words, indexed graphics and actual palette banks',font=sub,fill=(161,182,205));
for i,(k,n) in enumerate(zip(keys,names)):
 st=next(s for s in report if s['name']==k);x=25+340*i;d.text((x,100),n,font=label,fill=(225,235,245));d.text((x,128),f"{st['graphics_tiles']}/512 graphics  ·  {st['populated_metatiles']} metatiles",font=sub,fill=(159,180,200));a=Image.fromarray(rendered[k][:416 if 'core' in k else 352,:112]);a=a.resize((224,a.height*2),Image.Resampling.NEAREST);out.paste(a,(x+42,166),a)
out.save('/mnt/data/Cyberpunk_Native_v01_Preview.png')
# Full reconstructed source catalog: preserves layout, separate bank cuts clearly indicated.
keys2=['yellow_city','neutral_city','industrial_accents','earth_rooftops','magenta_city','cyan_city'];maxh=max(s['source_spans'][0][3]+s['source_spans'][0][1] for s in report if s['type']=='secondary' and not s.get('production_core_candidate'));W=6*244+30;H=maxh*2+100;out=Image.new('RGB',(W,H),(20,24,34));d=ImageDraw.Draw(out);d.text((20,10),'CYBERPUNK  /  COMPLETE NATIVE CATALOG',font=title,fill=(235,240,250));
for i,k in enumerate(keys2):
 x=20+i*244;d.text((x,54),k.replace('_',' ').title(),font=label,fill=(220,235,250));pages=[s for s in report if s['type']=='secondary' and not s.get('production_core_candidate') and s['source_spans'][0][2]==k]
 for st in pages:
  span=st['source_spans'][0];a=Image.open(R/'review'/st['name']/'native_rgba.png').crop((0,0,104,span[1]));a=a.resize((208,span[1]*2),Image.Resampling.NEAREST);y=90+span[3]*2;out.paste(a,(x,y),a);d.line((x,y,x+208,y),fill=(115,159,190),width=1)
out.save('/mnt/data/Cyberpunk_Native_v01_Full_Catalog.png')
(R/'manifest.json').write_text(json.dumps(report,indent=2));shutil.copy('/mnt/data/Cyberpunk_Native_v01_Preview.png',R/'review'/'District_Cores_Preview.png');shutil.copy('/mnt/data/Cyberpunk_Native_v01_Full_Catalog.png',R/'review'/'Full_Catalog_Preview.png')
with (R/'bank_inventory.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['bank','type','graphics_used','populated_metatiles','palette_banks','role','seam_opaque_pixels']);w.writerows([[s['name'],s['type'],s['graphics_tiles'],s['populated_metatiles'],s['palette_banks'],'district candidate' if s.get('production_core_candidate') else 'shared base' if s['type']=='primary' else 'catalog',s.get('seam_opaque_pixels',0)] for s in report])
(R/'README_FIRST.txt').write_text('''MULTIVERSE CYBERPUNK NATIVE FAMILY v01\n\nNative-format staging, NOT an installed or playtested project patch.\n\nPrimary: multiverse_cyberpunk_common (palette slots 0-5). Pair with ONE secondary at a time (palette slots 6-12). Do not pair with General. No existing files are replaced. The four district/gym candidate banks have dedicated production art sections. The 20 catalog banks preserve all threshold-visible source regions of the six original sheets in their original coordinates, but are NOT all designed to be used as map tilesets directly: some source objects cross page boundaries. All sources remain byte-identical in source_originals (including Phase139 compact gym components).\n\nEach folder under data/tilessets uses project-compatible dimensions and binary sizes (see actual data/tilesets folder): 128x256 indexed 4bpp tiles.png, 512 x 16-byte two-layer metatile words, 512 x 2-byte draft attributes, and 16 JASC palette files. Primary bank uses 0-511 tile indices; secondary bank uses 512-1023, with references to primary graphics for shared pavement and district graphic reuse. Palettes are hardware 5-bit approximations; alpha threshold 128, no invented AI art. Source previews preserve transparent silhouettes; compiled previews show shared pavement under partial metatiles.\n\nImportant: attributes are zero placeholders, and collision, elevation, foreground occlusion, doors/warps, animations, game registry, and Porymap/mGBA tests are not complete. Copying directories alone does not register them. Register only chosen production sets in your project tileset graphics/metatiles/headers, then create a test layout in Porymap and review each building stamp. No changes to protected General, existing maps, or original gym.\n\nUse bank_inventory.csv and manifest.json for exact bank budgets and source span information. See review/<bank>/metatile_source_coordinates.csv for each source-to-global-ID mapping. All 25 native binary renders independently checked against their quantized source on visible pixels.\n'''.replace('data/tilessets','data/tilesets'))
# Include reproducible scripts, with their original source archive prerequisites described in README.
q=R/'build_scripts';q.mkdir(exist_ok=True)
for p in ['/tmp/cyber.py','/tmp/core.py','/tmp/gym.py','/tmp/verify_cyber.py']:shutil.copy(p,q/Path(p).name)
# Scripts are workspace build record, not install scripts.
(q/'README.txt').write_text('Build records use workspace absolute paths and require original organized source ZIP and Phase139 ZIP; not standalone user installers.\n')
zipname='/mnt/data/Multiverse_Cyberpunk_Native_Family_v01.zip'
with zipfile.ZipFile(zipname,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(R))
with zipfile.ZipFile(zipname) as z:assert z.testzip() is None;print('ZIP',len(z.namelist()),Path(zipname).stat().st_size)
