from sheet import *
from PIL import ImageDraw,ImageFont
F=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
def strip(f,Z=5):
    W=Image.new('RGBA',(1080,1500),(26,24,40,255));d=ImageDraw.Draw(W)
    for k,n in enumerate(('cubilume','cubivault','cubiverse')):
        y=k*490+20;p=pal(G+n+'/normal.pal');sp=pal(G+n+'/shiny.pal');a=np.array(Image.open(G+n+'/anim_front.png'));b=np.array(Image.open(G+n+'/back.png'));o=np.array(Image.open(G+n+'/overworld.png'));i=Image.open(G+n+'/icon.png')
        d.rounded_rectangle((14,y,1066,y+470),16,fill=(150,190,140,255));d.text((34,y+10),n.capitalize(),font=F(30),fill=(20,20,40))
        fr=a[:64] if f==0 else a[64:]
        for x,z,q,t in((30,fr,p,'Front (yours)'),(376,b,p,'Back (new)'),(722,fr,sp,'Shiny (new)')):
            W.alpha_composite(rend(z,q).resize((320,320),0),(x,y+34));d.text((x+8,y+352),t,font=F(20),fill=(20,20,40))
        x=30
        for j in(0,2,4):W.alpha_composite(rend(o[:,(j+f)*32:(j+f)*32+32],pal(G+n+'/overworld_normal.pal')).resize((96,96),0),(x,y+376));x+=110
        x+=30
        for j in(0,2,4):W.alpha_composite(rend(o[:,(j+f)*32:(j+f)*32+32],pal(G+n+'/overworld_shiny.pal')).resize((96,96),0),(x,y+376));x+=110
        ip=[tuple(c) for c in np.array(i.getpalette()[:48]).reshape(16,3).tolist()];W.alpha_composite(rend(np.array(i)[f*32:f*32+32],ip).resize((96,96),0),(880,y+376));d.text((976,y+410),'Icon',font=F(20),fill=(20,20,40))
    return W.convert('RGB')
a,b=strip(0),strip(1);a.save('/mnt/user-data/outputs/cubi_line_preview.png');a.save('/mnt/user-data/outputs/cubi_line_moving.gif',save_all=True,append_images=[b],duration=[420,420],loop=0)
