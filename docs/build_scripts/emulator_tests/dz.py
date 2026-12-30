from story import *
import sys
b=Bot('bot.gba','u.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);b.var(0x4083,5);b.var(0x4092,7);A=[]
D=[('LittlerootTown_BrendansHouse_1F',8,9),('LittlerootTown_MaysHouse_1F',8,9),('Route102_OldMansHouse',3,7),('OldaleTown_House1',3,8),('OldaleTown_House2',3,7),('OldaleTown_PokemonCenter_1F',7,8),('OldaleTown_Mart',3,7),('DrescoCity_RedDoor_1F',5,6)]
if len(sys.argv)>1:D=[D[int(k)] for k in sys.argv[1:]]
for m,x,y in D:
    j=json.load(open(R+f'data/maps/{m}/map.json'))['warp_events'][0];x,y=j['x'],j['y']
    b.warp(m,x,y,200);b.settle();b.step(12,('DOWN',));S=[]
    for i in range(170):
        b.step(1);im=b.img().crop((88,40,152,104))
        if b.map!=m and (not S or S[-1].tobytes()!=im.tobytes()):S.append(im)
    b.settle();S.append(b.img().crop((88,40,152,104)))
    S=[s for s in S if sum(s.resize((1,1)).getpixel((0,0)))>200];k=max(1,len(S)/16);A+=([S[int(i*k)] for i in range(16) if int(i*k)<len(S)-1]+[S[-1]]*16)[:16]
W=Image.new('RGB',(8*260,len(A)//8*260))
for i,s in enumerate(A):W.paste(s.resize((256,256),0),(i%8*260,i//8*260))
W.save('c1.png')
