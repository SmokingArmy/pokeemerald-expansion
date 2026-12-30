import sys;from PIL import Image
f=sys.argv[2:];n=min(4,len(f));k=int(960/240/ (1 if n<=4 else 1))
z=2 if n>2 else 3
W=Image.new('RGB',(n*240*z,-(-len(f)//n)*160*z))
for i,p in enumerate(f):W.paste(Image.open(p+'.ppm').resize((240*z,160*z),0),(i%n*240*z,i//n*160*z))
W.save(sys.argv[1])
