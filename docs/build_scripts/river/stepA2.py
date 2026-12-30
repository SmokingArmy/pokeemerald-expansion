exec(open('stepA.py').read().split("print([[hex")[0])
Z=np.zeros((62,60),bool);Z[11:18,46:]=1;Z[13,46]=0;Z[12,46]=0;Z[11,46]=0
p=Paint(60,62,b);p.d[Z]=0;keep=[t for t in L if t[1]<12]
for y,x in np.argwhere(Z):p.put(x,y,0,0)
path=np.zeros((62,60),bool);path[:,:]=np.isin(b&1023,(8,9,10,16,17,18,24,25,26,12,13,20,21));path[20:]=0;path[:8]=0;path[:,25:36]&=np.arange(62)[:,None]>15;path[14:16,20:60]=1;ALLP=path.copy()                    # the new road, from the foot of the lookout stairs to the river
Z2=Z.copy()
for y in range(13,17):
    for x in range(18,60):
        if path[y,x]:p.put(x,y,path_id(path,x,y),0);Z2[y,x]=1
p.d[16,38]=0;SG=int(b[3,29]);print('sign',SG&1023,ENT(SG&1023))
p.grass([(x,y) for x in range(48,52) for y in(12,)] if 0 else [])
for x,y,i in((49,17,3),(48,12,5),(47,17,2),(55,12,2),(52,12,319 if 319<512 else 2)):p.put(x,y,i,1 if i in(2,319) else 0)
p.tr=keep;zone=Z2
p.bake(zone)
d=p.d.copy();d[~zone]=b[~zone]
for y,x in np.argwhere(zone):
    if y==17 and 0:pass
d[16,38]=SG;d[18,50]=8|3<<12;d[18,51:]=9|3<<12                                     # the sand under the palm
print(np.array2string(d[8:22,38:]&1023,max_line_width=250));print('new blocks',news,newp,[i for i in range(512,1024) if (SM[i-512]!=SM_COAST[i-512]).any()])
flat=d.astype('<u2');flat.tofile(R+'data/layouts/Route103Coast/map.bin')
m.d=flat;i=m.render().convert('RGB').crop((14*16,4*16,960,26*16)).resize((46*32,22*32),0);i.save('/tmp/fr/ra.png')
# collisions
print('\n'.join(''.join('#' if int(v)>>10&3 else '.' for v in r[34:]) for r in d[8:20]))
