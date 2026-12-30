from bot import *
b=Bot('bot.gba')
b.step(300);b.tap('START',6,150);S=[]
print({hex(k):v[1] for k,v in b.mm.items()},b.fmt)
for i in range(120):
    b.tap('A',6,60)
    if i%6==0:S.append(b.img())
    try:
        if b.ow and b.map!='?' and b.sb and 'House_2F' in b.map:break
    except Exception as e:pass
    if i>25 and i%7==0:b.tap('START',6,30)
b.step(120);S.append(b.img());print(i,b.map,b.pos,b.ow,b.lock,b.party)
W=Image.new('RGB',(8*240,(len(S)+7)//8*160))
for i,m in enumerate(S):W.paste(m,(i%8*240,i//8*160))
W.save('o.png')
