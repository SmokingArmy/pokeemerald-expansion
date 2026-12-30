from PIL import Image,ImageDraw
import numpy as np,glob,os
O='/tmp/pk/Fire_Dragon_Polish_Pack/';P={tuple(map(int,l.split('|')[1].split(','))) for l in open(O+'palette.txt').read().splitlines()[2:16]}
R=[]
for f in sorted(glob.glob(O+'*/game_size/*.png')):
    b=os.path.basename(f);g=[q for q in glob.glob('/tmp/pol/**/'+b,recursive=True)]
    if not g:print('MISSING',b);continue
    g=[q for q in g if 'game_size' in q] or g
    x=np.array(Image.open(f).convert('RGBA'));y=np.array(Image.open(g[0]).convert('RGBA'));ex={tuple(c[:3]) for c in y.reshape(-1,4) if c[3]}-P
    print(b,y.shape,'alpha',np.unique(y[...,3]),'extra',len(ex),'changed',int((x!=y).any(2).sum()) if x.shape==y.shape else 'SIZE');R.append((b,x,y))
def im(a,z):i=Image.fromarray(a);return i.resize((i.width*z,i.height*z),0)
S=[r for r in R if 'overworld' not in r[0]];W=Image.new('RGB',(3*2*330,3*330),(150,190,140))
for i,(b,x,y) in enumerate(S):
    for k,a in enumerate((x,y)):q=im(a,5);W.paste(q,((i%3)*660+k*330,(i//3)*330),q)
W.save('/tmp/fr/z1.png')
S=[r for r in R if 'overworld' in r[0]];W=Image.new('RGB',(192*8,6*32*8),(150,190,140))
for i,(b,x,y) in enumerate(S):
    for k,a in enumerate((x,y)):q=im(a,8);W.paste(q,(0,(i*2+k)*256),q)
W.save('/tmp/fr/z2.png')
