from tall3 import *
D={c:i for i,c in enumerate('.0123456789ABCDE')}
def P(g,L):
    for y,x,s in L:
        for i,c in enumerate(s):
            if c!='_':g[y,3+x+i]=D[c]
def hand(w):
    g=np.load(w+'v.npy')
    if w=='b':
        P(g,[(1,21,'0000.'),(1,36,'.'),(2,21,'0330.'),(8,15,'00'),(9,15,'08800'),(10,15,'.07876'),(11,17,'076'),
             (15,15,'0000'),(16,15,'088872'),(17,16,'.0762'),(17,33,'000'),(18,33,'00E8'),(19,33,'0CE8'),(20,33,'CCEB'),(21,33,'CCEB'),(19,42,'.'),(20,42,'.'),
             (22,30,'AB'),(24,29,'999B'),(25,30,'BB'),
             (35,31,'EE'),(36,31,'DE'),(37,31,'EE'),(38,31,'DE'),(39,31,'EE'),
             (36,43,'5'),(37,43,'5'),(38,44,'5'),(39,44,'5'),(40,44,'5'),(41,45,'5'),(42,45,'5'),(43,46,'5'),(44,46,'5'),(45,43,'34433'),(46,44,'5555')])
    else:
        P(g,[(42,32,'EE'),(43,32,'DE'),(44,32,'EE'),(45,32,'DE'),(46,32,'EE'),(42,31,'3'),(46,31,'1')])
        for y in range(38,56):
            for x in range(38,56):
                if g[y,x]==7:g[y,x]=8
                if g[y,x] in(10,11) and x<49:g[y,x]=4
    # bumps off the outline
    for _ in range(2):
        p=np.pad(g>0,1);c=p[:-2,1:-1].astype(int)+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:];m=(g==1)&(c<=1);m[:33]=False;g[m]=0
    return g
if __name__=='__main__':
    W_=Image.new('RGB',(1900,1010),(120,168,200));x=0
    for w in 'bg':
        up=27 if w=='b' else 33;g=hand(w);np.save(w+'w.npy',g);b=FBx[w];S=Image.fromarray(np.uint8(SRC)).crop((b[0]-6,b[1]-6,b[2]+6,b[3]+6));k=9/3.75
        W_.paste(S.resize((int(S.width*k),int(S.height*k)),Image.LANCZOS),(x,0));x+=int(S.width*k)-10
        r=Image.fromarray(rgb2(g,up,w));W_.paste(r.resize((576,r.height*9),0).crop((30,0,540,990)),(x,0));x+=490
    W_.save('/tmp/fr/hd.png')
