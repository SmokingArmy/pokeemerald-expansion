import sys;sys.path.insert(0,'/home/claude/w')
from view import fr,lib
import numpy as np,colorsys
from PIL import Image,ImageDraw,ImageFont
ks=list(lib);F=ImageFont.load_default(22)
def rec(im):
    a=np.array(im)
    for y in range(32):
        for x in range(a.shape[1]):
            r,g,b,al=map(int,a[y,x])
            if al:
                h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255)
                if s>.35 and (h>.9 or h<.02): h,s=.51,min(1,s*.95); a[y,x,:3]=[int(c*255) for c in colorsys.hsv_to_rgb(h,s,v)]
    return Image.fromarray(a)
R=[('A  purple',289,0),('B  red',291,0),('C  B recoloured cyan',291,1),('D  white',312,0),('E  black',313,0)]
W=Image.new('RGB',(900,5*170),(120,170,120));D=ImageDraw.Draw(W)
for n,(t,i,c) in enumerate(R):
    print(t,ks[i],lib[ks[i]]['n'],lib[ks[i]]['slots'])
    D.text((8,n*170+4),t,fill='white',font=F)
    for j,s in enumerate((0,1,2,3,5,7)):
        f=fr(ks[i],s);f=rec(f) if c else f
        f=f.resize((f.width*4,f.height*4),0);W.paste(f,(20+j*145,n*170+34),f)
W.save('/mnt/user-data/outputs/cape_costume_options.png')
