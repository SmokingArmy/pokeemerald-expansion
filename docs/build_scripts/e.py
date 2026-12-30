from PIL import Image,ImageDraw
import numpy as np
P='/home/claude/repo/graphics/object_events/pics/people/multiverse_test/multiverse_'
W=Image.new('RGB',(12*100+60,12*100),(120,170,120));D=ImageDraw.Draw(W);y=0
for g in('male','female'):
    for k in('normal','machbike','surfing','fieldmove','fishing'):
        im=Image.open(P+f'{g}_{k}.png');a=np.array(im);r=np.array(im.convert('RGBA'));r[a==0]=0
        p=im.getpalette()[:48];print(g,k,['%02x%02x%02x'%tuple(p[i*3:i*3+3]) for i in range(1,16)])
        n=a.shape[1]//32
        for s in range(9 if k=='normal' else 0,n):
            f=Image.fromarray(r[:,s*32:s*32+32]).resize((96,96),0);W.paste(f,((s-(9 if k=='normal' else 0))*100+50,y),f)
        D.text((0,y),g[0]+' '+k,fill='white');y+=100
W.save('e.png')
