from cut2 import *
T=(120,176,120);W=Image.new('RGB',(1700,1150),T);im=lambda a,P,z:Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
def row(ks,hh,y,z,step,lam=.8):
    q,P=quant([shr(*cut2(k),hh,lam) for k in ks],seed=SO)
    for i,a in enumerate(q):W.paste(im(a,P,z),(i*step,y));print(ks[i],a.shape,end=' ')
    print()
row(['bf','bb','q34','b34','front','back'],64,0,4,270)
row(['front','back','side'],46,270,4,210);row(['front','back','side'],52,480,4,240)
q,P=quant([shr(*cut2(k),44) for k in('c0','c2','c3')],seed=SO)
for i,a in enumerate(q):W.paste(im(a,P,4),(780+i*180,480))
q,P=quant([shr(*cut2('ico'),30,.8,32),shr(*cut2('bf'),32,.8,32)],seed=SO)
for i,a in enumerate(q):W.paste(im(a,P,5),(780+i*200,280))
for i,k in enumerate(('lum','b34','side','back')):
    c,m=cut2(k);c[~m]=T;W.paste(Image.fromarray(c.astype('uint8')).resize((c.shape[1]*2,c.shape[0]*2),0),(i*420,720))
W.save('/tmp/fr/k1.png')
