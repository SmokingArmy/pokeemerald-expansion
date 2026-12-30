from PIL import Image
import sys
a=Image.open('o.png');ks=list(map(int,sys.argv[1:]));W=Image.new('RGB',(1440,((len(ks)+1)//2)*480))
for i,k in enumerate(ks):W.paste(a.crop((k%6*240,k//6*160,k%6*240+240,k//6*160+160)).resize((720,480),0),(i%2*720,i//2*480))
W.save('c1.png')
