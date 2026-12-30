import sys;sys.path.insert(0,'/home/claude/w')
from view import fr,lib
from PIL import Image,ImageDraw
ks=list(lib);L=[(i,k) for i,k in enumerate(ks) if lib[k]['n']>=12 or lib[k]['n'] in(6,8)]
print(len(L),[(i,k,lib[k]['n'],lib[k]['tag']) for i,k in L])
S=2;C=2;H=74;R=-(-len(L)//C)
W=Image.new('RGB',(C*760,R*H),(120,170,120));D=ImageDraw.Draw(W)
for n,(i,k) in enumerate(L):
    x=(n%C)*760;y=(n//C)*H;D.text((x,y),f"{i} {k[-6:]} n{lib[k]['n']}",fill='white')
    for s in range(11):
        f=fr(k,s)
        if f:f=f.resize((f.width*2,f.height*2),0);W.paste(f,(x+70+s*62,y+8),f)
W.save('p.png');print(W.size)
