from PIL import Image,ImageDraw
import sys
def pal(f):return [tuple(map(int,l.split())) for l in open(f).read().split('\n')[3:19]]
def rgb(png,p):
    im=Image.open(png);assert im.mode=='P';o=Image.new('RGB',im.size);P=pal(p);o.putdata([P[i&15] if i&15 else (150,170,150) for i in im.getdata()]);return o
if __name__=='__main__':
    T='graphics/trainers/';M='graphics/object_events/'
    W=Image.new('RGB',(1500,1500),(90,90,90));x=0
    for n,m in(('brendan','boy'),('may','girl')):
        W.paste(rgb(f'graphics/mugshots/{m}_neutral.png',f'graphics/mugshots/{m}.pal').resize((320,320),0),(x,0))
        W.paste(rgb(T+f'front_pics/{n}.png',T+f'palettes/{n}.pal').resize((384,384),0),(x+330,0))
        b=rgb(T+f'back_pics/{n}.png',T+f'palettes/{n}.pal')
        for k in range(4):W.paste(b.crop((0,64*k,64,64*k+64)).resize((180,180),0),(x+k*183,390))
        g='male' if m=='boy' else 'female';y=580
        for s in('normal','machbike','surfing','fieldmove','fishing'):
            im=rgb(M+f'pics/people/multiverse_test/multiverse_{g}_{s}.png',M+f'palettes/multiverse_{g}_{s}.pal')
            im=im.crop((0,0,min(im.width,240),32));W.paste(im.resize((im.width*3,96),0),(x,y));y+=100
            P=pal(M+f'palettes/multiverse_{g}_{s}.pal');d=ImageDraw.Draw(W)
            for i,c in enumerate(P):d.rectangle((x+i*40,y,x+i*40+38,y+24),fill=c);d.text((x+i*40+2,y+4),str(i),fill=(255,255,0))
            y+=30
        P=pal(T+f'palettes/{n}.pal')
        for i,c in enumerate(P):d.rectangle((x+i*40,y,x+i*40+38,y+24),fill=c);d.text((x+i*40+2,y+4),str(i),fill=(255,255,0))
        x+=750
    W.crop((0,0,1500,1290)).save(sys.argv[1])
