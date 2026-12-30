import numpy as np,json
from PIL import Image,ImageDraw
im=np.array(Image.open('final.png'));z=np.load('native.npz');ent=z['ent'];t=ent&1023
c=np.bincount(t.ravel(),minlength=1024);ids=[i for i in np.argsort(-c) if c[i]>=6]
W=Image.new('RGB',(24*44,(len(ids)//24+1)*52));D=ImageDraw.Draw(W)
for n,i in enumerate(ids):
    y,x=np.argwhere(t==i)[0];W.paste(Image.fromarray(im[y*8:y*8+8,x*8:x*8+8]).resize((40,40),0),(n%24*44,n//24*52));D.text((n%24*44,n//24*52+40),f'{i}',fill='yellow')
W.save('g.png');print(len(ids))
