import sys;sys.path[:0]=['/home/claude/w/cosmicforms'];import os;os.chdir('/home/claude/w/cosmicforms')
from sheet import *
def full(o):
    o=o[-64:,:64];h,w=o.shape;z=np.zeros((64,64),int);z[64-h:,(64-w)//2:(64-w)//2+w]=o;return z
def show(items,path,Z=10,cols=3):
    W=Image.new('RGB',(cols*(64*Z+20),-(-len(items)//cols)*(64*Z+20)),(40,40,40));d=ImageDraw.Draw(W);f=ImageFont.load_default()
    for k,(z,p) in enumerate(items):
        x0,y0=k%cols*(64*Z+20)+16,k//cols*(64*Z+20)+12;a=np.full((64,64,3),(160,203,140),np.uint8);a[z>0]=np.asarray(p)[z[z>0]-1];W.paste(Image.fromarray(a).resize((64*Z,64*Z),0),(x0,y0))
        for t in range(0,64,8):
            d.line((x0+t*Z,y0,x0+t*Z,y0+64*Z),fill=(90,120,80));d.line((x0,y0+t*Z,x0+64*Z,y0+t*Z),fill=(90,120,80));d.text((x0+t*Z,y0-11),str(t),fill='white',font=f);d.text((x0-15,y0+t*Z),str(t),fill='white',font=f)
    W.save(path)
if __name__=='__main__':
    for v in 'nc':
        show([(full(R[n,v][0])[:,::-1],R[n,v][1]) for n in N],f'/tmp/fr/g_{v}.png',9)
        for n in N:print(n,v,[(k+1,tuple(int(q) for q in c)) for k,c in enumerate(R[n,v][1])])
