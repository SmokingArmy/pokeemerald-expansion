import numpy as np,json,os,re
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
src=Image.open('/home/claude/w/assets/b4c0dd78-image.png').convert('RGB').crop((200+1108,3060+274,200+1108+76,3060+274+84));a=np.array(src)
bgc=a[0,0];from collections import deque
h,w=a.shape[:2];bg=np.zeros((h,w),bool);q=deque([(0,0),(0,w-1),(h-1,0),(h-1,w-1)])
while q:
    y,x=q.popleft()
    if 0<=y<h and 0<=x<w and not bg[y,x] and a[y,x].min()>=250:bg[y,x]=True;q+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
ys,xs=np.where(~bg);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
H=np.dstack([a,np.where(bg,0,255).astype(np.uint8)])[y0:y1,x0:x1];print('house',H.shape)
if __name__=='__main__':
    P='data/tilesets/';pa=P+'primary/evermere_outdoors';sa=P+'secondary/evermere_town'
    pal=[]
    for k in range(13):
        f=(pa if k<6 else sa)+f'/palettes/{k:02d}.pal';pal.append([tuple(map(int,l.split())) for l in open(f).read().split('\n')[3:19]])
    pal=np.array(pal)
    def tiles(d):
        t=np.array(Image.open(d+'/tiles.png'));return t.reshape(t.shape[0]//8,8,-1,8).swapaxes(1,2).reshape(-1,8,8)
    t1,t2=tiles(pa),tiles(sa);m1=np.fromfile(pa+'/metatiles.bin','<u2');m2=np.fromfile(sa+'/metatiles.bin','<u2')
    use=[set() for _ in range(16)]
    for v in np.concatenate([m1,m2]).tolist():
        i=v&1023
        t=t1[i] if i<512 and i<len(t1) else t2[i-512] if 512<=i<512+len(t2) else None
        if t is not None:use[v>>12]|=set((np.unique(t)&15).tolist())
    print({k:15-len(use[k]-{0}) for k in range(13)})
    big=np.zeros((80,64,4),np.uint8);ox=(64-H.shape[1])//2;oy=80-H.shape[0];big[oy:oy+H.shape[0],ox:ox+H.shape[1]]=H
    op=big[...,3]>0;c=np.unique(big[op][:,:3],axis=0);print('colours',len(c))
    for k in range(13):
        q=np.abs(c[:,None].astype(int)-pal[k][None,1:]).sum(2).min(1);print(k,int(q.mean()),int(q.max()))
    src.resize((456,504),0).save('/tmp/s.png')
