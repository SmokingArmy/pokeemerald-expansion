exec(open('/tmp/cyber.py').read().split('with threadpool_limits(limits=1):')[0])
P=R/'data/tilesets/primary/multiverse_cyberpunk_common';pimg=np.array(Image.open(P/'tiles.png')); report=json.loads((R/'manifest.json').read_text());pc=report[0]['graphics_tiles'];pd=[pimg[i//16*8:i//16*8+8,i%16*8:i%16*8+8].copy() for i in range(pc)];g=np.fromfile(P/'metatiles.bin',dtype='<u2').reshape(-1,8)[0,:4]
def flips(t):return [(0,t),(1024,t[:,::-1]),(2048,t[::-1,:]),(3072,t[::-1,::-1])]
def key(t):return min(r.tobytes() for f,r in flips(t))
known={key(t) for t in pd};enc={};missing={}
with threadpool_limits(limits=1):
 for color in ['yellow','magenta','cyan']:
  a=block(S[color+'_city'],0,416);en=encode(a,7,0);enc[color]=(a,en);missing[color]={key(t) for t in en[1]}-known;print(color,len(en[1]),len(missing[color]))
# Reserve only as many shared graphics as necessary for all three complete banks.
while max(map(len,missing.values()))>511 and len(pd)<512:
 counts={k:sum(k in m for m in missing.values()) for m in missing.values() for k in m}; k=max(counts,key=lambda x:(counts[x],x));pd.append(np.frombuffer(k,dtype=np.uint8).reshape(8,8).copy());known.add(k)
 for m in missing.values():m.discard(k)
print('primary extended',len(pd),'remaining', {k:len(v) for k,v in missing.items()});assert max(map(len,missing.values()))<=511
ix=np.zeros((256,128),np.uint8);lookup={}
for i,t in enumerate(pd):
 ix[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
 for f,r in flips(t):lookup.setdefault(r.tobytes(),(i,f))
im=Image.fromarray(ix,'P');im.putpalette([v for i in range(256) for v in [i,i,i]]);im.save(P/'tiles.png',bits=4);report[0]['graphics_tiles']=len(pd);report[0]['shared_core_graphics_added']=len(pd)-pc
for color,(a,en) in enc.items():
 pals,d,w,rec,mae=en;new=[np.zeros((8,8),np.uint8)];remap={}
 for i,t in enumerate(d):
  if t.tobytes() in lookup:remap[i]=lookup[t.tobytes()]
  else:remap[i]=(512+len(new),0);new.append(t)
 nw=w.copy()
 for y,x in np.ndindex(w.shape):
  old=int(w[y,x]);i=(old&1023);ni,f=remap[i];nw[y,x]=((old&0xf000)+0x6000)|((old&0xc00)^f)|ni
 st,_=save('multiverse_cyberpunk_'+color+'_district_core',a,'secondary',(pals,new,nw,rec,mae),g,[[0,416,color+'_city',0]]);st['production_core_candidate']=True;report.append(st)
(R/'manifest.json').write_text(json.dumps(report,indent=2))
