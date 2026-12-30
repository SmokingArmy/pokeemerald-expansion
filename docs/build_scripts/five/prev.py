from art import *;from PIL import ImageFont,ImageDraw
A,W=pickle.load(open('art.pkl','rb'));F=lambda z:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',z)
def im(a,p,z):c=np.array([tuple(q)+(255,) for q in p],np.uint8);c[0]=0;x=Image.fromarray(c[a]);return x.resize((x.width*z,x.height*z),0)
V=[]
for f in(0,1):
    I=Image.new('RGB',(1240,5*400+10),(26,24,40));d=ImageDraw.Draw(I)
    for i in range(5):
        d.rounded_rectangle((10,i*400+10,1230,i*400+400),14,fill=(150,190,140))
        for s in range(3):
            x=20+s*405;y=i*400+16;d.text((x+8,y+2),NAMES[i][s],font=F(22),fill=(20,20,40));q=im(A[i,s][f],pal16(i),3);I.paste(q,(x,y+24),q);q=im(A[i,s][2],pal16(i),3);I.paste(q,(x+200,y+24),q);q=im(A[i,s][f],shiny(i),2);I.paste(q,(x,y+240),q);
            for k,c in enumerate((0,2,4)):q=im(W[i,s][:,(c+f)*32:(c+f)*32+32],pal16(i),2);I.paste(q,(x+145+k*74,y+290),q)
    V.append(I)
V[0].save('/mnt/user-data/outputs/five_families_preview.png');V[0].save('/mnt/user-data/outputs/five_families_moving.gif',save_all=True,append_images=[V[1]],duration=[420,420],loop=0)
