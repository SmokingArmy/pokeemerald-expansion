exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
import pickle
b.warp('NeonCity',32,60,220);b.step(60);cap()
for x,y,d in((31,57,'UP'),(14,38,'RIGHT'),(19,54,'LEFT'),(32,41,'UP'),(46,30,'RIGHT'),(46,39,'LEFT'),(32,17,'UP'),(59,18,'LEFT'),(12,31,'RIGHT'),(8,14,'LEFT'),(33,25,'DOWN')):
    b.warp('NeonCity',x,y,200);b.step(30);b.step(34,(d,));b.step(90);cap();print(x,y,b.pos)
W=Image.new('RGB',(4*484,3*324))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*484,i//4*324))
W.save('/tmp/fr/c1.png')
