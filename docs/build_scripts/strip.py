import sys;sys.path.insert(0,'/home/claude/w')
from map import M;from view import fr,lib
from PIL import Image,ImageDraw
ks=list(lib);u=sorted(set(M.values()));print(len(u),{lib[ks[i]]['dim'] for i in u})
by={}
for i in u: by.setdefault(lib[ks[i]]['tag'],[]).append(i)
print({k:v for k,v in by.items() if len(v)>1})
for t,v in by.items():
    P={}
    for i in v:
        for a,b in lib[ks[i]]['pal'].items():
            if P.setdefault(a,b)!=b: print('conflict',t,i,a)
R=27
for pg in range(0,len(u),2*R):
    W=Image.new('RGB',(2*680,R*66),(120,170,120));D=ImageDraw.Draw(W)
    for n,i in enumerate(u[pg:pg+2*R]):
        x=(n//R)*680;y=(n%R)*66;D.text((x,y),f"{i} n{lib[ks[i]]['n']}",fill='white')
        for s in range(10):
            f=fr(ks[i],s)
            if f: f=f.resize((f.width*2,f.height*2),0);W.paste(f,(x+36+s*64,y),f)
    W.save(f'/home/claude/w/s{pg//(2*R)}.png')
