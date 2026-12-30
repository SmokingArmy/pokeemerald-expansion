from dcut import *
import sys;sys.argv=['x']
exec(open('/home/claude/w/ship/conv.py').read().split("D={}")[0].replace("from gpt import *","from gpt import *")) if 0 else None
S='/home/claude/repo/graphics/ship_flight/'
def rd(n):
    i=Image.open(S+n+'.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(16,3);return a,p
if __name__=='__main__':
    a,p=rd('ship');I=Image.new('RGB',(1536,1100),(200,60,160))
    def pst(z,p,x,y,k):q=Image.fromarray(np.dstack([p[z],(z>0)*255]).astype(np.uint8));q=q.resize((q.width*k,q.height*k),0);I.paste(q,(x,y),q)
    for k in range(4):pst(a[k*64:k*64+64],p,k*384,0,6)
    b,q=rd('leave_ship');z=np.concatenate([np.concatenate([b[0:64],b[64:128]],1),np.concatenate([b[128:192],b[192:256]],1)]);pst(z,q,0,400,5)
    b,q=rd('enter_ship');pst(np.concatenate([b[:64],b[64:128]],1),q,700,400,5);b,q=rd('pad_ship');pst(np.concatenate([b[256:320],b[320:384]],1),q,700,740,5);I.save('/tmp/fr/pl.png')
