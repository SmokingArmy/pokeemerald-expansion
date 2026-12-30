import io,zipfile,json,csv,os,shutil
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits
R=Path('/mnt/data/Cyberpunk_Native_Family_v01');R.mkdir(exist_ok=True)
z=zipfile.ZipFile('/mnt/data/files/Multiverse_Cyberpunk_Sheets_Organized_v2.zip');S={}
for n in z.namelist():
 if n.startswith('01_originals/'):
  p=R/'source_originals'/Path(n).name;p.parent.mkdir(exist_ok=True);p.write_bytes(z.read(n));S[Path(n).stem[3:]]=np.array(Image.open(p).convert('RGBA'))
def hw(v):return (np.rint(np.rint(v.astype('float32')*31/255)*255/31)).astype(np.uint8)
def quant(p):
 u,c=np.unique(p,axis=0,return_counts=True)
 if not len(u):return np.zeros((15,3),np.uint8)
 if len(u)>15:
  # weighted palette fitting from 5-bit source colors
  u=hw(KMeans(n_clusters=15,n_init=1,max_iter=20,random_state=4).fit(u.astype('float32'),sample_weight=c).cluster_centers_)
 u=np.array(sorted(set(map(tuple,u.tolist())),key=lambda x:(sum(x),x)),np.uint8)
 return np.concatenate((u,np.repeat(u[-1:],15-len(u),axis=0)))
def block(a,s,e):
 b=np.zeros((e-s,128,4),np.uint8);b[:,:104]=a[s:e];return b
def encode(a,k,off):
 h,w=a.shape[:2];t=a.reshape(h//8,8,16,8,4).transpose(0,2,1,3,4).reshape(-1,64,4); m=t[:,:,3]>=128; ids=np.flatnonzero(m.any(1));v=hw(t[ids,:,:3]).astype('float32');mask=m[ids];b=(v.astype(int)//64).clip(0,3);ix=b[:,:,0]*16+b[:,:,1]*4+b[:,:,2];hist=np.stack([np.bincount(i[mm],minlength=64)/mm.sum() for i,mm in zip(ix,mask)]);lab=KMeans(n_clusters=k,n_init=2,max_iter=25,random_state=4).fit_predict(np.sqrt(hist))
 for step in range(2):
  pals=np.stack([quant(v[lab==j][mask[lab==j]].astype(np.uint8)) for j in range(k)])
  ds=np.stack([((v[:,:,None,:]-p[None,None,:,:])**2).sum(-1).min(-1) for p in pals],1);lab=(ds*mask[:,None,:]).sum(-1).argmin(1)
 pals=np.stack([quant(v[lab==j][mask[lab==j]].astype(np.uint8)) for j in range(k)]);ind=np.zeros((len(t),64),np.uint8);bank=np.zeros(len(t),np.uint8);rec=np.zeros_like(t)
 for j,p in enumerate(pals):
  idx=ids[lab==j];q=(((hw(t[idx,:,:3]).astype('float32')[:,:,None,:]-p[None,None,:,:])**2).sum(-1)).argmin(-1)+1;q[~m[idx]]=0;ind[idx]=q;bank[idx]=j;rec[idx,:,:3]=np.vstack(([0,0,0],p))[q];rec[idx,:,3]=m[idx]*255
 data=[np.zeros((8,8),np.uint8)];lookup={data[0].tobytes():(0,0)};words=[]
 for q,j in zip(ind,bank):
  q=q.reshape(8,8);key=q.tobytes()
  if key not in lookup:
   i=len(data);data.append(q.copy())
   for f,r in [(0,q),(1024,q[:,::-1]),(2048,q[::-1,:]),(3072,q[::-1,::-1])]:lookup.setdefault(r.tobytes(),(i,f))
  i,f=lookup[key];words.append((i+off)|f|((int(j)+(6 if off else 0))<<12))
 mae=float(np.abs(rec[:,:,:3].astype('int16')-t[:,:,:3].astype('int16'))[m].mean());return pals,data,np.array(words,dtype=np.uint16).reshape(h//8,16),rec.reshape(h//8,16,8,8,4).transpose(0,2,1,3,4).reshape(a.shape),round(mae,2)
def save(name,a,typ,en,ground,spans):
 pals,data,w,rec,mae=en;off=512 if typ=='secondary' else 0;assert len(data)<=512;folder=R/'data'/'tilesets'/typ/name;folder.mkdir(parents=True,exist_ok=True);(folder/'palettes').mkdir(exist_ok=True);g=w[:2,:2].flatten() if ground is None else ground
 ms=np.zeros((512,8),dtype='<u2');rows=[];atlas=np.zeros((1024,128,4),np.uint8);atlas[:len(rec)]=rec
 for y in range(a.shape[0]//16):
  for x in range(8):
   i=y*8+x;c=rec[y*16:y*16+16,x*16:x*16+16];q=w[y*2:y*2+2,x*2:x*2+2].flatten()
   if not c[:,:,3].any():continue
   opaque=bool((c[:,:,3]==255).all());ms[i,:4]=q if opaque else g
   if not opaque:ms[i,4:]=q
   span=next(s for s in spans if s[0]<=y*16<s[1]);rows.append([i+off,span[2],x*16,y*16-span[0]+span[3],'opaque' if opaque else 'overlay'])
 ms.tofile(folder/'metatiles.bin');np.zeros(512,dtype='<u2').tofile(folder/'metatile_attributes.bin');ix=np.zeros((256,128),np.uint8)
 for i,t in enumerate(data):ix[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
 im=Image.fromarray(ix,'P');im.putpalette([v for i in range(256) for v in [i,i,i]]);im.save(folder/'tiles.png',bits=4);assert np.array_equal(np.array(Image.open(folder/'tiles.png')),ix)
 for i in range(16):
  j=i-(6 if off else 0);p=np.vstack(([255,0,255],pals[j])) if 0<=j<len(pals) else np.zeros((16,3),np.uint8);(folder/'palettes'/f'{i:02}.pal').write_text('JASC-PAL\n0100\n16\n'+'\n'.join(' '.join(map(str,r)) for r in p)+'\n')
 # Validate tile refs against actual bank allocation, including flips and 4bpp index range.
 used=ms&1023;assert ((used<512)|(used>=512)).all();assert ix.max()<=15
 own=used[used>=512] if off else used;assert (own-off<len(data)).all();assert (ms>>12).max()<=12
 pr=R/'review'/name;pr.mkdir(parents=True,exist_ok=True);Image.fromarray(rec).save(pr/'native_rgba.png');Image.fromarray(a).save(pr/'source_rgba.png');Image.fromarray(atlas).save(pr/'metatile_atlas_128x1024.png')
 with open(pr/'metatile_source_coordinates.csv','w',newline='') as f:
  wr=csv.writer(f);wr.writerow(['global_metatile_id','source','source_x','source_y','layer_review']);wr.writerows(rows)
 st=dict(name=name,type=typ,graphics_tiles=len(data),populated_metatiles=len(rows),palette_banks=len(pals),mean_absolute_rgb_error=mae,source_spans=spans);print(st,flush=True);return st,g
with threadpool_limits(limits=1):
 # The first 16px is genuine pavement; first 128px of neutral + all 160px industrial.
 parts=[('yellow_city',0,16),('neutral_city',0,128),('industrial_accents',0,160)];chunks=[];spans=[];at=0
 for key,s,e in parts:
  b=block(S[key],s,e);chunks.append(b);spans.append([at,at+len(b),key,s]);at+=len(b)
 a=np.concatenate(chunks);en=encode(a,6,0);print('primary',len(en[1]),flush=True);assert len(en[1])<=512;st,g=save('multiverse_cyberpunk_common',a,'primary',en,None,spans);report=[st]
 for key,a0 in S.items():
  end=(np.where(a0[:,:,3]>=128)[0].max()//16+1)*16;s=0;page=1
  while s<end:
   maxend=min(end,s+416);cand=list(range(maxend,s+47,-16));seams=[e for e in cand if e>=s+208 and e<end and (a0[e-1:e+1,:,3]>=128).sum()<10];cand=([end] if end<=s+416 else seams)+[e for e in cand if e not in seams];cand=list(dict.fromkeys(cand));
   for e in cand:
    a=block(a0,s,e);en=encode(a,7,512)
    if len(en[1])<=512:break
   else:raise RuntimeError('overflow')
   name=f'multiverse_cyberpunk_{key}_{page:02}';st,_=save(name,a,'secondary',en,g,[[0,len(a),key,s]]);st['seam_opaque_pixels']=int((a0[e-1:e+1,:,3]>=128).sum()) if e<end else 0;report.append(st);s=e;page+=1
(R/'manifest.json').write_text(json.dumps(report,indent=2))
