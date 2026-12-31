from PIL import Image,ImageDraw
import subprocess,io,numpy as np,os,re
os.chdir('/home/claude/repo');T='graphics/trainers/front_pics/'
def rd(p,ref=None):
    d=subprocess.run(['git','show',f'{ref}:{p}'],capture_output=True).stdout if ref else open(p,'rb').read()
    i=Image.open(io.BytesIO(d));a=np.array(i)[:64,:64];n=os.path.basename(p)[:-4]
    pal=np.array((i.getpalette()+[0]*768)[:768]).reshape(-1,3)
    pp='graphics/trainers/palettes/'+n+'.pal'
    q=subprocess.run(['git','show',f'{ref or "HEAD"}:{pp}'],capture_output=True,text=True).stdout
    if q.startswith('JASC'):
        L=[list(map(int,l.split())) for l in q.split('\n')[3:19] if l.strip()];pal[:len(L)]=L
    o=np.zeros((64,64,4),np.uint8);o[...,:3]=pal[a];o[...,3]=(a>0)*255;return Image.fromarray(o)
if __name__=='__main__':
    F=[]
    for n in('brendan','may'):F+=[(n+' '+str(r),rd(T+n+'.png',r)) for r in(None,'e3ced9973','bf644515e','855113e46','57c4682b9','7a464f8be')]
    for n in('red','leaf','steven','wally','cooltrainer_m','cooltrainer_f'):F.append((n,rd(T+n+'.png')))
    W=Image.new('RGB',(6*260,3*260),(225,235,220))
    for k,(n,i) in enumerate(F):j=i.resize((256,256),0);W.paste(j,(k%6*260,k//6*260),j);ImageDraw.Draw(W).text((k%6*260+3,k//6*260+3),n,fill=(0,0,0))
    W.save('/tmp/z.png')
