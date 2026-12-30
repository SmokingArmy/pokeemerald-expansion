from lib import *
W=Image.new('RGB',(1500,1100),(120,176,120))
f,m=cut('b',(355,500,625,748));b,mb=cut('b',(800,500,1070,748));print(m.shape,mb.shape)
for i,(c,k) in enumerate(((f,m),(b,mb))):
    r=reduce(c,k,60);print(r.shape);W.paste(img(r,10),(i*720,0));W.paste(img(outline(r),10) if 0 else img(outline(r),3),(i*720+520,400))
for i in range(6):
    c,k=cut('o',(OC[i][0],OR[2][0],OC[i][1],OR[2][1]));r=reduce(c,k,int(round(k.shape[0]*42/187)));print(k.shape,r.shape);W.paste(img(r,5),(i*250,640));W.paste(img(outline(r),5),(i*250,870))
W.save('/tmp/fr/c1.png')
