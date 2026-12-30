from a1 import *
CAN[0]['cl']=(208,196,216);fin.MAT[0]['cl']='cl'
for T in(fin.OUT,fin.LIT,fin.INN):T[0]['cl']='bl'
names[:]=list(CAN[0])
I=lambda n:ix(0,n)
def bighead(a,poly,anc,z,box):
    im=Image.fromarray(a.astype(np.uint8));m=Image.new('L',im.size);ImageDraw.Draw(m).polygon(poly,fill=255)
    x0,y0,x1,y1=box;h=im.crop(box);hm=m.crop(box);w,hh=int((x1-x0)*z),int((y1-y0)*z);h=h.resize((w,hh),Image.LANCZOS);hm=hm.resize((w,hh),Image.LANCZOS)
    X,Y=int(anc[0]-(anc[0]-x0)*z),int(anc[1]-(anc[1]-y0)*z);pad=200
    J=Image.new('RGB',(im.width,im.height+pad),(255,255,255));base=im.copy();base.paste((255,255,255),mask=m);J.paste(base,(0,pad));J.paste(h,(X,Y+pad),hm);return np.array(J).astype(int)
def finish(o,flame):
    """outer edge gets a line everywhere except on the flame, then shading and tinted linework"""
    p=np.pad(o,1);out=(p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0)
    e=(o>0)&out&~flame;o=o.copy();o[e]=I('ink')
    f=o.copy()
    o=shade(o,0,'b','bh','bl',th=.27);o=shade(o,0,'r','rh','rl',th=.3);o=shade(o,0,'o','oh','ol',th=.36,area=8)
    return o
if __name__=='__main__':
    # final stage: head 18% bigger, same drawing
    P=[(1075,30),(1500,30),(1500,130),(1420,195),(1335,285),(1262,275),(1250,262),(1180,262),(1110,275),(1070,240)]
    a=bighead(con,P,(1215,262),1.17,(1070,30,1500,290));Image.fromarray(a.astype(np.uint8)).crop((860,150,1774,1087)).save('/tmp/fr/bh.png')
    k,l,c=classes(a);b=np.isin(l,[i for i in range(1,l.max()+1) if c[i]>60 and not(np.argwhere(l==i).mean(0)[0]<440 and c[i]<700)])
    ys,xs=np.where(~b[:,885:]);y0,y1=ys.min(),ys.max()+1;print(y0,y1)
    o,F=cells(k,b,(885,y0,1754,y1),64,64,.36);np.save('d3.npy',o)
    show([o],'/tmp/fr/t2.png',14)
