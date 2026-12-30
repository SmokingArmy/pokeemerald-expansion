exec(open('act.py').read().split("S='Slate")[0])
M='EvermereLakeside'
go(M,19,35,0,0,["shot e0"],out=1)
go(M,20,27,1,0,["press UP 40 6","shot e1"],out=0)
go(M,29,15,0,0,["press UP 16 0","press UP 40 6","shot e2"],out=1)
go(M,31,9,0,0,["press UP 4 40","shot e3"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(4)])
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.load_default(26)
m=Image.open('/home/claude/w/lk.png');W=Image.new('RGB',(1344,1216+50+2*462),(18,22,34));D=ImageDraw.Draw(W)
D.text((12,8),'Evermere Lakeside - full map',fill='white',font=F);W.paste(m,(0,46))
for i in range(4):
    W.paste(Image.open('e%d.ppm'%i).resize((666,444),0),((i%2)*678,1216+60+(i//2)*456))
W.save('/mnt/user-data/outputs/evermere_lakeside_example.png')
