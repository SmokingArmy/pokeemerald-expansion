import sys;sys.path.insert(0,'/home/claude/w/sf/his')
from h3 import *
def cool(P_):
    o=[]
    for r,g,b in P_:
        if r>g+22 and r<112 and b>g:r=int(r*.8);b=int(min(248,b*1.04+4))
        o.append((r//8*8,g//8*8,b//8*8))
    return o
def base(c,n):
    a=G_(c,n);ix,P_=pal15(a);return ix[-64:],cool(P_)
if __name__=='__main__':
    for c,n in(('4me86m',65),('d1yauf',64)):
        ix,P_=base(c,n);print(c,ix.shape,list(enumerate(P_)));print('   '+''.join(str(i%10) for i in range(ix.shape[1])))
        for y in range(ix.shape[0]):print('%2d '%y+''.join('%x'%v if v else '.' for v in ix[y]))
    W=Image.new('RGB',(1500,1000),(200,224,192));x=0
    for (c,n),k in((('4me86m',65),'b1'),(('d1yauf',64),'g1')):
        ix,P_=base(c,n);r=Image.fromarray(col(ix,P_));r=r.resize((r.width*15,r.height*15),0);W.paste(r,(x,20),r);x+=r.width+10
        x0,y0,x1,y1=BX[k];q=Image.fromarray(H_[y0:y1,x0:x1]);q.thumbnail((300,560));W.paste(q,(x-60,430 if 0 else 20));x+=170
    W.save('/tmp/z.png')
