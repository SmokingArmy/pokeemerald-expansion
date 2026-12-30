import json,glob,os,re
import numpy as np
from PIL import Image,ImageDraw
O='/home/claude/lib/01_EXTRACTION_AND_ATLASES/01_ORIGINAL_EXTRACTION/Unbound_v8.6/01_ORIGINAL_INDEXED_FRAMES/'
lib=json.load(open('/home/claude/w/lib.json'))
def fr(d,s):
    p=f'{O}{d}_slot_{s:03d}.png'
    if not os.path.exists(p): return None
    a=np.array(Image.open(p));o=np.zeros(a.shape+(4,),np.uint8)
    for i,v in lib[d]['pal'].items(): o[a==int(i)]=(v>>16&255,v>>8&255,v&255,255)
    return Image.fromarray(o)
if __name__=='__main__':
    ks=list(lib);S=3;per=64;cw,ch=2*32*S//1-20,32*S+16
    for pg in range(0,len(ks),per):
        W=Image.new('RGB',(8*(cw+4),8*ch),(120,170,120));D=ImageDraw.Draw(W)
        for n,k in enumerate(ks[pg:pg+per]):
            x,y=(n%8)*(cw+4),(n//8)*ch
            for j,s in enumerate((0,2)):
                f=fr(k,s)
                if f:
                    f=f.crop((4,0,28,32)) if f.width==32 else f
                    f=f.resize((f.width*S,f.height*S),0);W.paste(f,(x+j*80,y+14),f)
            D.text((x+2,y),f"{pg+n} {k[-6:]} n{lib[k]['n']}",fill='white')
        W.save(f'/home/claude/w/u{pg//per}.png')
    # current
    fs=sorted(glob.glob('/home/claude/cur/graphics/object_events/pics/people/**/*.png',recursive=True))
    fs=[f for f in fs if not re.search('/(brendan|may|multiverse_test|ruby_sapphire_\w+|red|leaf)/',f)]
    print(len(fs));cells=[]
    pg=0
    for pg in range(0,len(fs),90):
        W=Image.new('RGB',(10*140,9*112),(120,170,120));D=ImageDraw.Draw(W)
        for n,f in enumerate(fs[pg:pg+90]):
            im=Image.open(f);x,y=(n%10)*140,(n//10)*112
            a=im.convert('RGBA');q=np.array(a);b=np.array(im) if im.mode=='P' else None
            if b is not None:q[b==0]=0
            h=im.height;w=32 if im.width in(32,) or 'quinty' in f else 16
            c=Image.fromarray(q).crop((0,0,min(im.width,w),h));c=c.resize((c.width*3,c.height*3),0);W.paste(c,(x,y+12),c)
            if im.width>=3*w:
                c=Image.fromarray(q).crop((2*w,0,3*w,h));c=c.resize((c.width*3,c.height*3),0);W.paste(c,(x+c.width+4,y+12),c)
            D.text((x+2,y),os.path.basename(f)[:-4]+f' {im.width}x{h}',fill='white')
        W.save(f'/home/claude/w/c{pg//90}.png')
