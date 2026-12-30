import numpy as np
from PIL import Image
G='/home/claude/repo/graphics/battle_environment/'
def rd(n):
    d=G+n+'/';i=Image.open(d+'tiles.png');a=np.array(i);T=a.reshape(a.shape[0]//8,8,a.shape[1]//8,8).swapaxes(1,2).reshape(-1,8,8);P=np.array([tuple(map(int,l.split())) for l in open(d+'palette.pal').read().split('\n')[3:] if l.strip()]).reshape(-1,16,3);M=np.fromfile(d+'map.bin','<u2').reshape(2,32,32);M=np.concatenate([M[0],M[1]],1);print(n,len(T),P.shape,np.unique(M>>12),i.mode)
    o=np.zeros((256,512,3),np.uint8);b=int(np.unique(M>>12).min())
    for y in range(32):
        for x in range(64):
            v=int(M[y,x]);t=T[v&1023];t=t[:,::-1] if v&1024 else t;t=t[::-1] if v&2048 else t;p=(v>>12)-b
            if p<len(P):o[y*8:y*8+8,x*8:x*8+8]=P[p][t]
    return o
if __name__=='__main__':
    W=Image.new('RGB',(1034,522))
    for k,n in enumerate(('space_orbit','building','space','stadium')):
        try:W.paste(Image.fromarray(rd(n)),(k%2*520,k//2*262))
        except Exception as e:print(n,e)
    W.save('/tmp/fr/env.png')
