from audit import *
from PIL import ImageDraw
def ov(n,s=2):
    m=Map(J[n]['layout']);im=m.render().convert('RGB');im=im.resize((im.width*s,im.height*s),0);o=im.copy();D=ImageDraw.Draw(o,'RGBA');k=16*s
    for y in range(m.h):
        for x in range(m.w):
            if (int(m.d[y,x])>>10)&3:D.rectangle((x*k,y*k,x*k+k-1,y*k+k-1),fill=(255,0,0,70),outline=(255,0,0,120))
            else:D.rectangle((x*k,y*k,x*k+k-1,y*k+k-1),outline=(255,255,255,60))
    for w_ in J[n]['warp_events']:x,y=w_['x'],w_['y'];D.rectangle((x*k+2,y*k+2,x*k+k-3,y*k+k-3),outline=(255,255,0,255),width=3)
    for e in J[n]['object_events']:x,y=e['x'],e['y'];D.ellipse((x*k+k//4,y*k+k//4,x*k+3*k//4,y*k+3*k//4),fill=(0,200,255,220))
    W=Image.new('RGB',(im.width*2+8,im.height));W.paste(im,(0,0));W.paste(o,(im.width+8,0));return W
if __name__=='__main__':
    ims=[ov(n) for n in sys.argv[2:]];W=Image.new('RGB',(max(i.width for i in ims),sum(i.height+8 for i in ims)));y=0
    for i in ims:W.paste(i,(0,y));y+=i.height+8
    W.save(sys.argv[1])
