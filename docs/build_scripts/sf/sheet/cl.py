# clothing details on the heroes' walking and running pictures; hair, faces and poses stay as they are
import numpy as np
from PIL import Image
P='/home/claude/repo/graphics/object_events/pics/people/'
def frames(n,f):im=Image.open(P+f'{n}/{f}.png');return im,np.array(im)
if __name__=='__main__':
    import sys
    for n in('brendan','may'):
        for f in('walking','running'):
            im,a=frames(n,f);print(n,f,a.shape)
            for i in ([4,5,6,7,8] if f=='walking' else range(9)):
                print('F',i)
                for y in range(21,31):
                    r=a[y,i*32:i*32+32];
                    if r.any():print('%2d '%y+''.join('%x'%v if v else '.' for v in r[5:27]))
from scipy import ndimage as nd
CFG={'brendan':dict(skin=(1,4),cloth=(8,5,12),acc=3,dk=6,shoe=(10,11)),'may':dict(skin=(3,5),cloth=(8,13),acc=7,dk=12,shoe=(13,))}
def dress(g,c,front):
    o=g.copy();l,n=nd.label(np.isin(g,c['skin']),np.ones((3,3)));cx=15
    for i in range(1,n+1):
        q=np.argwhere(l==i)
        if q[:,0].min()<22 or not 2<=len(q)<=9:continue            # that is the face
        y=q[:,0].min();x=int(round(q[q[:,0]==y][:,1].mean()));s=1 if x<cx else -1;k=0
        for t in range(1,5):                                       # up the sleeve, towards the shoulder
            for dx in((0,s,2*s,-s) if t<3 else (0,s,-s)):
                X=x+dx
                if y-t>=20 and 0<=X<32 and g[y-t,X] in c['cloth'][:2] and k<3:
                    o[y-t,X]=c['acc'] if k<2 else c['dk'];x=X;k+=1;break
    lo=[y for y in range(26,32) if np.isin(g[y],c['shoe']).any()]
    if lo:
        for y in lo[-2:]:
            xs=[x for x in range(32) if g[y,x] in c['shoe']];runs=[]
            for x in xs:
                if runs and x==runs[-1][-1]+1:runs[-1].append(x)
                else:runs.append([x])
            for r in runs:
                below=y+1<32 and any(g[y+1,x] in c['shoe'] for x in r)
                if len(r)<=3 and not below:
                    for x in r:o[y,x]=c['acc']
    return o
if __name__=='__main__':
    import subprocess,io
    W=[]
    for n,c in CFG.items():
        for f in('walking','running'):
            raw=subprocess.run(['git','-C','/home/claude/repo','show',f'HEAD:graphics/object_events/pics/people/{n}/{f}.png'],capture_output=True).stdout
            im=Image.open(io.BytesIO(raw));a=np.array(im);b=a.copy()
            for i in range(a.shape[1]//32):b[:,i*32:i*32+32]=dress(a[:,i*32:i*32+32],c,0)
            z=Image.fromarray(b,'P');z.putpalette(im.getpalette());z.save(f'/tmp/{n}_{f}.png',bits=4)
            pal=np.array(im.getpalette()[:48],np.uint8).reshape(16,3).copy();pal[0]=(200,224,192)
            W+= [pal[a],pal[b]]
    Image.fromarray(np.concatenate(W)).resize((288*6,32*8*6),0).save('/tmp/cl.png')
