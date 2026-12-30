from verdant2 import *
a=np.array(TREEG);print((a[...,3]>0).sum(1)[:12]);I=Image.new('RGB',(1300,400),(255,0,255));q=TREEG.resize((512,384),0);I.paste(q,(0,0),q)
f=Image.new('RGBA',(64,48))
for j,y in enumerate((8,9,10)):
    for i,x in enumerate((14,15,16,17)):
        for k in range(3):f.alpha_composite(Image.fromarray(layers(SRC['L'],int(SRC['L'].d[y,x]&1023))[k]),(i*16,j*16))
I.paste(f.convert('RGB').resize((512,384),0),(600,0));I.save('/tmp/fr/t.png')
