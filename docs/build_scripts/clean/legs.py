from PIL import Image
import numpy as np
F='/home/claude/repo/graphics/pokemon/omnexion/overworld.png'
import subprocess,io
im=Image.open(io.BytesIO(subprocess.run('git -C /home/claude/repo show HEAD:graphics/pokemon/omnexion/overworld.png',shell=True,capture_output=True).stdout));a=np.array(im);pal=np.array(im.getpalette()).reshape(-1,3)
s=a[:,6*64:7*64].copy();lum=[int(pal[i%len(pal)].sum()) for i in range(16)];ink=min(range(1,16),key=lambda i:lum[i]);dark=sorted(range(1,16),key=lambda i:lum[i])[1]
FR=(22,32,50,61);HI=(33,43,50,58)                      # x0,x1,y0,y1 of the near legs
leg=lambda b:s[b[2]:b[3]+1,b[0]:b[1]].copy()
def step(front,hind,bob):
    o=s.copy();o[50:]=0;o=np.roll(o,-bob,0) if bob else o
    if bob:o[50-bob:50]=s[50-bob:50]
    def put(b,k,far=0,lift=0,dx=0):
        L=leg(b);n=len(L)
        if far:L=np.where(L==0,0,np.where(L==ink,ink,dark));L=L[:n-2]
        for r in range(len(L)):
            t=(r+1)/n;sh=int(round(k*t))+dx;yy=b[2]+r-(lift if r>n*0.45 else 0)
            for c in range(L.shape[1]):
                v=L[r,c];x=b[0]+c+sh
                if v and 0<=x<64 and yy<64:o[yy,x]=v
    def slim(cx,k,y0,y1):                              # a leg on the far side: thin and in shadow
        n=y1-y0
        for y in range(y0,y1+1):
            c=cx+int(round(k*(y-y0)/n));w=2
            for x in range(c-w,c+w+1):
                if o[y,x]==0:o[y,x]=ink if abs(x-c)==w or y==y1 else dark
    put(HI,hind,0,1 if hind<0 else 0);put(FR,front,0,1 if front>0 else 0)
    slim(31,-front if front<0 else -front-1,49,58);slim(38,-hind if hind<0 else -hind-1,49,56);return o
third=sorted(range(1,16),key=lambda i:lum[i])[2]
A=step(-4,-3,1);B=step(3,3,1)
n=a.copy();n[:,7*64:8*64]=A;n[:,8*64:9*64]=B
for l,r in((6,9),(7,10),(8,11),(14,15)):n[:,r*64:r*64+64]=n[:,l*64:l*64+64][:,::-1]
if __name__=='__main__':
    q=Image.fromarray(n,'P');q.putpalette(im.getpalette());q.save(F,bits=4)
    W=Image.new('RGB',(6*320,320),(110,150,110))
    for k,f in enumerate((6,7,8,9,10,11)):
        c=n[:,f*64:f*64+64];r=pal[c%len(pal)].astype(np.uint8);r[c==0]=(110,150,110);W.paste(Image.fromarray(r).resize((320,320),0),(k*320,0))
    W.save('/tmp/fr/leg.png')
    for nme in('nexspark','luminex'):
        i=Image.open(f'/home/claude/repo/graphics/pokemon/{nme}/overworld.png');b=np.array(i);p2=np.array(i.getpalette()).reshape(-1,3);r=p2[b%len(p2)].astype(np.uint8);r[b==0]=(110,150,110);Image.fromarray(r).resize((1536,256),0).save(f'/tmp/fr/{nme}.png');print(nme,i.size)
