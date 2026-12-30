import pickle,numpy as np
from PIL import Image
R=pickle.load(open('p.pkl','rb'))
def near(P,c):return int((abs(P-np.array(c)).sum(1)).argmin())+1
MM={'boy':[ {'d':[(x,48) for x in range(34,39)]},
 {'b':[(33,47),(40,47)],'d':[(x,48) for x in range(34,40)]},
 {'b':[(36,47),(37,47),(35,48),(38,48),(35,49),(38,49),(36,50),(37,50)],'r':[(36,48),(37,48),(36,49),(37,49)]},
 {'d':[(33,49),(39,49)],'b':[(x,48) for x in range(34,39)]},
 {'b':[(35,48),(36,48),(37,48)],'d':[(34,49),(38,49)]},
 {'b':[(39,47),(40,46)],'d':[(x,48) for x in range(33,39)]}],
'girl':[{'d':[(x,49) for x in range(41,46)]},
 {'d':[(40,48),(46,48)]+[(x,49) for x in range(41,46)]},
 {'b':[(43,47),(44,47),(42,48),(45,48),(42,49),(45,49),(43,50),(44,50)],'r':[(43,48),(44,48),(43,49),(44,49)]},
 {'d':[(x,48) for x in range(41,45)]+[(40,49),(45,49)]},
 {'d':[(42,48),(43,48),(44,48),(41,49),(45,49)]},
 {'d':[(x,49) for x in range(41,45)]+[(45,48),(46,47)]}]}
O={}
W=Image.new('RGB',(3*640+20,4*330),(8,24,40));row=0
for n in('boy','girl'):
    g,P=R[n];s=near(P,(236,176,132));c={'d':near(P,(180,114,82)),'b':near(P,(120,72,56)) if n=='boy' else near(P,(192,120,88)),'r':near(P,(120,72,56)) if n=='boy' else near(P,(136,32,88))}
    if n=='girl':c['b']=near(P,(88,24,64))
    bx=(33,41,46,51) if n=='boy' else (40,47,47,51)
    if n=='boy':c['d']=near(P,(176,112,80))
    G=[]
    for i,z in enumerate(g):
        z=z.copy();z[bx[2]:bx[3],bx[0]:bx[1]]=s
        for k in MM[n][i]:
            for x,y in MM[n][i][k]:z[y,x]=c[k]
        G.append(z)
        a=Image.fromarray(np.uint8(np.vstack([[(8,24,40)],P])[z])).crop((14,24,64,56)).resize((500,320),0);W.paste(a,((i%3)*640,(row+i//3)*330))
    O[n]=(G,P);row+=2
pickle.dump(O,open('final.pkl','wb'));W.save('/tmp/fr/mo.png')
