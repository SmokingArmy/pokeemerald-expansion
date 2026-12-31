import sys,glob;sys.path.insert(0,'/home/claude/w')
from fr import *
from PIL import ImageFont
D='/tmp/claude-tool-results/86efd593-85c6-5b64-97e5-d46f3c72b436/'
def nat(c):
    i=Image.open(glob.glob(D+f'*-{c}-*.png')[0]).convert('RGBA');n=64 if i.width%64==0 else 65;s=i.width/n
    a=np.array(i);o=np.zeros((n,n,4),np.uint8)
    for y in range(n):
        for x in range(n):o[y,x]=a[int((y+.5)*s),int((x+.5)*s)]
    o[...,3]=(o[...,3]>127)*255;return Image.fromarray(o)
B=['xlp04v','fzq52y','xaqz7z','4b7tp5','iel3bc'];G=['ymohby','d94yp5','j7wquo','jm39fm','kpv8k5']
if __name__=='__main__':
    ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);c=230
    W=Image.new('RGB',(6*c,3*(c+40)),(222,232,216));d=ImageDraw.Draw(W)
    R=[[('NOW',rd(T+'brendan.png'))]+[(str(k+1),nat(x)) for k,x in enumerate(B)],[('NOW',rd(T+'may.png'))]+[('ABCDE'[k],nat(x)) for k,x in enumerate(G)],
       [(n,rd(T+f+'.png')) for n,f in(('RED','red'),('LEAF','leaf'),('STEVEN','steven'),('WALLY','wally'),('ACE','cooltrainer_m'),('ACE','cooltrainer_f'))]]
    for y,r in enumerate(R):
        for x,(n,i) in enumerate(r):
            j=i.resize((i.width*3,i.height*3),0);W.paste(j,(x*c+18,y*(c+40)+42),j);d.text((x*c+c//2,y*(c+40)+8),n,fill=(160,40,40) if n=='NOW' else (30,40,60),font=ft,anchor='ma')
    W.save('/mnt/user-data/outputs/Hero_Fronts_Pick.png')
