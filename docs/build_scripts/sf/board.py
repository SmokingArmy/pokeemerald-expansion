"""The clothes detail of the walking pictures on the hoverboard pictures: the change (old -> new walking frame) is laid
over the board frame wherever the old walking frame fits"""
import numpy as np,subprocess,io,sys
from PIL import Image
P='graphics/object_events/pics/people/multiverse_test/multiverse_%s_%s.png';OLD='4e0c08684^'
def rd(p,r=None):return np.array(Image.open(io.BytesIO(subprocess.run(['git','show',r+':'+p],capture_output=True).stdout) if r else p))
OUT=[]
for g in('male','female'):
    o=rd(P%(g,'normal'),OLD);n=rd(P%(g,'normal'));hp=P%(g,'hoverboard');im=Image.open(hp);h=np.array(im);w=h.copy()
    PN=np.array(Image.open(P%(g,'normal')).getpalette()[:48]).reshape(16,3);PH_=np.array(im.getpalette()[:48]).reshape(-1,3)
    mp=np.array([0]+[1+int(np.abs(PH_[1:]-c).sum(1).argmin()) for c in PN[1:]]);print('nearest colours off by',[int(np.abs(PH_[mp[i]]-PN[i]).sum()) for i in range(16)]);o=mp[o];n=mp[n]
    fw=32
    for f in range(h.shape[1]//64):
        H=h[:,f*64:f*64+64];best=(0,)
        if not H.any():continue
        for k in range(o.shape[1]//fw):
            a=o[:,k*fw:k*fw+fw];d=a!=n[:,k*fw:k*fw+fw]
            if not d.any():continue
            m=a>0;rows=np.zeros_like(m);ys=np.where(d.any(1))[0];rows[max(0,ys.min()-6):ys.max()+1]=1
            for dy in range(0,33):
                for dx in range(8,25):
                    s=H[dy:dy+32,dx:dx+32];q=m&rows&(a==s);r=(m&rows).sum();ok=(q&d).sum()/d.sum();sc=q.sum()/r*.5+ok*.5
                    if sc>best[0]:best=(sc,k,dy,dx,ok,int(d.sum()))
        if best[0]>.62:
            sc,k,dy,dx,ok,_=best;a=o[:,k*fw:k*fw+fw];b=n[:,k*fw:k*fw+fw];s=w[dy:dy+32,f*64+dx:f*64+dx+32];q=(a!=b)&(a==s);s[q]=b[q]
        print(g,f,[round(float(v),2) for v in best])
    OUT.append((h,w,im.getpalette()))
    if 'write' in sys.argv:q=Image.fromarray(w);q.putpalette(im.getpalette());q.save(hp,bits=4)
W=Image.new('RGB',(9*160+10,4*150),(120,170,110))
for i,(h,w,p) in enumerate(OUT):
    pal=np.array(p[:48]+[0]*0).reshape(-1,3)
    for j,a in enumerate((h,w)):
        for c in range(9):
            q=a[20:64,c*64+12:c*64+52] if 0 else a[:,c*64+12:c*64+52];r=np.dstack([pal[q],(q>0)*255]).astype(np.uint8);z=Image.fromarray(r,'RGBA').crop((0,18,40,56)).resize((160,152),0);W.paste(z,(c*160,(i*2+j)*150),z)
W.save('/tmp/z.png')
