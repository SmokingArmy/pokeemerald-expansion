import subprocess,io,numpy as np
from PIL import Image
R='/home/claude/repo/';D='graphics/object_events/pics/people/multiverse_test/';import os;os.chdir(R)
def old(p):return Image.open(io.BytesIO(subprocess.check_output(['git','show','backup-before-kit14:'+p])))
K='/home/claude/in/p3/GBA_4BPP/runtime_sheets_and_palettes/'
for n in('normal','machbike','surfing','fieldmove','fishing'):
    p=D+f'multiverse_female_{n}.png';i=Image.open(K+p);a=np.array(i).copy();c=np.array(i.getpalette()[:48]).reshape(-1,3).astype(int)
    oi=old(p);o=np.array(oi);oc=np.array(oi.getpalette()[:48]).reshape(-1,3).astype(int)
    om=oc[o];mag=(om[...,0]-om[...,1]>60)&(om[...,2]-om[...,1]>25)&(o>0)
    nm=c[a];skin=(nm[...,0]>nm[...,1]+20)&(nm[...,1]>nm[...,2]+15)&(a>0)
    t=int(np.abs(c-[208,56,160]).sum(1)[1:].argmin())+1
    hit=mag&skin;a[hit]=t;print(n,c[t],hit.sum());j=Image.fromarray(a);j.putpalette([int(v) for v in c.reshape(-1)]);j.save(p,bits=4)
