import a1,a2,a3
from draw import *
from sheet import img,game
NAME=dict(kindrake='Stardrake',murklume='Eclume',loomi='Astromi',synarel='Galarel',fizli='Pulsli',arcore='Quasarc')
# shiny: the energy changes kind, the body changes with it
SHN=dict(
 kindrake=['100c18','382028','704048','b07070','f8d8c0','1c1018','f8f8f8','086850','20d0a0','b0f8d8','905010','e8a828','f8f0a0','000000','000000'],
 murklume=['0c1014','283840','4c6470','88a8b0','d8f0f0','040810','f8f8f8','1858a8','40a8f0','c0f0f8','4c3c28','887048','000000','000000','000000'],
 loomi=['1c0c1c','502848','a05078','e098a8','f8d8d0','100810','f8f8f8','086078','28b0d8','a8e8f8','987018','e8b830','f8f0a8','000000','000000'],
 fizli=['140c08','40281c','785038','b89068','f0dcb8','080408','f8f8f8','187040','30d078','c0f8a8','78206c','d048b8','f8b8f0','000000','000000'])
SHN['synarel']=SHN['loomi'];SHN['arcore']=SHN['fizli']
SHP={k:np.array([Hx(q) for q in v]) for k,v in SHN.items()}
def pic(z,p):
    a=np.zeros((64,64,4),np.uint8);a[z>0,:3]=np.asarray(p)[z[z>0]-1];a[z>0,3]=255;return Image.fromarray(a)
if __name__=='__main__':
    B=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',s);M=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf',s)
    W=Image.new('RGB',(1290,1650),(24,20,44));d=ImageDraw.Draw(W);d.text((30,18),'Cosmic Forms: set 2',font=B(38),fill='white');TY=(160,203,140);d.text((30,78),'Made from Pokémon already in Multiverse',font=M(22),fill=(150,220,245))
    for i,n in enumerate(N2):
        assert len(np.unique(R[n][0]))<=16;X,Y=30+i%2*625,130+i//2*250
        for j,(q,t) in enumerate(((game(n),n.capitalize()),(pic(*R[n]),NAME[n]),(pic(R[n][0],SHP[n]),'Shiny'))):
            x=X+j*200;d.rectangle((x,Y,x+193,Y+193),fill=TY);p=q.resize((192,192),0);W.paste(p,(x+1,Y+1),p);d.text((x+2,Y+196),t,font=M(20),fill=(210,206,235))
    Y=890;d.text((30,Y),'Beside the Cosmic Forms you approved',font=B(26),fill='white')
    from sheet import R as R1
    L=[img(*R1['bird','c']),pic(*R['kindrake']),img(*R1['rock','c']),pic(*R['arcore']),img(*R1['ray','c']),pic(*R['synarel'])]
    for j,q in enumerate(L):x=30+j*207;d.rectangle((x,Y+46,x+197,Y+243),fill=(120,150,190) if j%2 else TY);p=q.resize((192,192),0);W.paste(p,(x+3,Y+49),p);d.text((x+2,Y+246),('In game','New')[j%2],font=M(20),fill=(210,206,235))
    Y=1190;d.text((30,Y),'In battle',font=B(26),fill='white');sys.path.insert(0,'/home/claude/w/bg');from env import rd
    for k,(e,n,y) in enumerate((('evermere_meadow','murklume',3),('space_nebula','arcore',3))):
        b=Image.fromarray(rd(e)[:112,:240]).convert('RGBA');b.alpha_composite(pic(*R[n]),(144,y));W.paste(b.convert('RGB').resize((600,280),0),(30+k*625,Y+46))
    W=W.crop((0,0,1290,1550));W.save('/mnt/user-data/outputs/Cosmic_Forms_Set_2.png')
