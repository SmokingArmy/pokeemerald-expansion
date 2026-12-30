import pickle,colorsys,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=pickle.load(open('r.pkl','rb'));N=['bird','shroom','gecko','hare','rock','ray'];G='/home/claude/repo/graphics/pokemon/'
# shiny cosmic: another kind of energy for each, never just a hue turn of the whole creature. fracture, crystal, body (hue, saturation x, value x)
SH=dict(bird=((.12,1,1.05),(.02,.9,1),(.60,.55,1.35)),shroom=((.36,.95,1),(.13,.9,1.1),(.47,.75,1.0)),gecko=((.04,1,1.1),(.13,.85,1.1),(.98,.70,1.15)),hare=((.52,1,1.05),(.58,.5,1.1),(.62,.30,1.75)),rock=((.09,1,1.1),(.95,.8,1.1),(.09,.35,1.0)),ray=((.44,.9,1.05),(.14,.8,1.1),(.86,.65,1.35)))
def shiny(p,n):
    o=[]
    for c in p:
        h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c]);f,k,b=SH[n]
        if s<.18 and v>.7 or v<.13:t=(h,s,v)
        elif .74<h<.95 and s>.38 and v>.55:t=(f[0],min(1,s*f[1]),min(1,v*f[2]))
        elif .42<h<.58 and v>.5:t=(k[0],min(1,s*k[1]),min(1,v*k[2]))
        else:t=(b[0],min(1,s*b[1]),min(1,v*b[2]))
        o.append([int(x*255)//8*8 for x in colorsys.hsv_to_rgb(*t)])
    return np.array(o)
def img(o,p):
    a=np.zeros((64,64,4),np.uint8);o=o[-64:];h,w=o.shape;o=o[:,:64];w=o.shape[1];y,x=64-h,(64-w)//2;z=np.zeros((64,64),int);z[y:y+h,x:x+w]=o;a[z>0,:3]=np.asarray(p)[z[z>0]-1];a[z>0,3]=255;return Image.fromarray(a)
def game(n):
    i=Image.open(G+n+'/anim_front.png');i=i.crop((0,0,64,64));a=np.array(i);r=np.array(i.convert('RGBA'));r[a==0]=0;return Image.fromarray(r)
if __name__=='__main__':
    B=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s);M=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf',s)
    W=Image.new('RGB',(1290,1560),(24,20,44));d=ImageDraw.Draw(W);d.text((30,18),'Cosmic Forms: native 64x64 test',font=B(38),fill=(255,255,255));Z=3;TY=(160,203,140)
    for i,n in enumerate(N):
        X,Y=30+i%2*625,140+i//2*250
        for j,(q,t) in enumerate(((img(*R[n,'n']),'Normal'),(img(*R[n,'c']),'Cosmic'),(img(R[n,'c'][0],shiny(R[n,'c'][1],n)),'Shiny Cosmic'))):
            x=X+j*200;d.rectangle((x,Y,x+193,Y+193),fill=TY);p=q.resize((192,192),0);W.paste(p,(x+1,Y+1),p);d.text((x+2,Y+196),t,font=M(20),fill=(210,206,235))
    d.text((30,88),'Every sprite here uses 15 colors, like the game needs',font=M(22),fill=(150,220,245))
    Y=905;d.text((30,Y),'Next to Pokémon already in the game, same scale',font=B(26),fill=(255,255,255));L=[img(*R['bird','c']),game('voltaris'),img(*R['rock','c']),game('noovara'),img(*R['ray','c']),game('requilume')]
    for j,q in enumerate(L):x=30+j*207;d.rectangle((x,Y+46,x+197,Y+243),fill=TY if j%2==0 else (120,150,190));p=q.resize((192,192),0);W.paste(p,(x+3,Y+49),p);d.text((x+2,Y+246),('New','In game')[j%2],font=M(20),fill=(210,206,235))
    Y=1195;d.text((30,Y),'Battle mock-up',font=B(26),fill=(255,255,255));import sys;sys.path.insert(0,'/home/claude/w/bg');from env import rd
    for k,(e,n,y) in enumerate((('evermere_meadow','shroom',10),('space_nebula','ray',0))):
        b=Image.fromarray(rd(e)[:112,:240]).convert('RGBA');q=img(*R[n,'c']);b.alpha_composite(q,(144,8+y//5));W.paste(b.convert('RGB').resize((600,280),0),(30+k*625,Y+46))
    W.save('/mnt/user-data/outputs/Cosmic_Forms_Comparison.png')
