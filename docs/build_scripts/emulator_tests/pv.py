from PIL import Image
d=Image.open('/tmp/fr/dres.png');e=Image.open('/tmp/fr/dres2.png');c=lambda i,x,y:i.crop((x*245,y*165,x*245+240,y*165+160)).resize((480,320),0)
W=Image.new('RGB',(3*485+5,2*325+5),(10,10,24))
for k,t in enumerate((c(d,0,2),c(d,4,2),c(d,1,1),c(e,3,0),c(e,0,2),c(e,3,2))):W.paste(t,(5+k%3*485,5+k//3*325))
W.save('/mnt/user-data/outputs/Dresco_City_life.png')
