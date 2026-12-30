import sys;sys.path.insert(0,'/home/claude/w/five')
from art import *
G='/home/claude/repo/graphics/pokemon/'
def nat(n,back=0):
    p=[tuple(map(int,l.split()[:3])) for l in open(G+n+'/normal.pal').read().split('\n')[3:19]];a=np.array(Image.open(G+n+('/back.png' if back else '/anim_front.png')))[:64]%16
    c=np.array([q+(255,) for q in p],np.uint8);c[0]=0;return Image.fromarray(c[a])
C=[['charmander','charmeleon','salamence'],['misdreavus','umbreon','absol'],['shuppet','banette','gengar'],['ralts','mew','gardevoir'],['magnemite','magneton','zapdos']]
def stats(im):
    a=np.array(im);m=a[...,3]>0;l=a[...,:3]@np.array([.3,.59,.11]);k=m&(l<45);P=np.pad(k,1);b=k&P[2:,1:-1]&P[1:-1,2:]&P[2:,2:];return round(k.sum()/m.sum(),2),round(b.sum()/m.sum(),3)
W=Image.new('RGB',(6*262,5*262),(200,214,200))
for i in range(5):
    r=[]
    for s in range(3):
        x=nat(NAMES[i][s].lower());y=nat(C[i][s]);r.append((NAMES[i][s],stats(x),C[i][s],stats(y)))
        W.paste(x.resize((256,256),0),(s*524,i*262),x.resize((256,256),0));W.paste(y.resize((256,256),0),(s*524+262,i*262),y.resize((256,256),0))
    print(r)
W.save('/tmp/fr/cmp.png')
