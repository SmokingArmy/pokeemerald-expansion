from PIL import Image
import glob
f=sorted(glob.glob('/home/claude/emu/q*.ppm'));s=f[::max(1,len(f)//48)][:48]
W=Image.new('RGB',(8*240,6*160))
for i,p in enumerate(s):W.paste(Image.open(p).resize((240,160)),(i%8*240,i//8*160))
W.save('/home/claude/emu/o.png')
