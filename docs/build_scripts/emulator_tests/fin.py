exec(open('story1.py').read().split("for g in(0,1):")[0])
o=[];b.flag(0x860,1);b.flag(fl('FLAG_NEXUS_DEVICE'),1);b.var(v('VAR_EVERMERE_RIFT_STATE'),1);b.flag(0x500+858,1);b.flag(0x500+859,1);cmd(0xBEE3);cmd(0xBEE1,1590,100);[b.flag(0x868+q,1) for q in range(7)]
pr=S.get('sLightingPreviewHour') or S.get('sLightingPreview');print('preview',pr)
for h in(8,13,19,22):
    if pr:b.wr(pr,bytes([h]))
    b.warp('DrescoCity',32,37,200);b.step(60);cap()
if pr:b.wr(pr,bytes([22]))
b.warp('OldaleTown',23,29,200);b.step(60);cap();b.warp('NeonCity',32,40,200);cap()
b.warp('DrescoCity_Gym',8,7,150);b.step(8,('UP',));b.step(12)
for i in range(400):
    if not b.ow and F(0) in ACT:break
    b.tap('A',4,16) if b.ow else b.step(10)
    if i%40==39:b.tap('B',2,2)
b.step(20);cap()
W=Image.new('RGB',(4*480,2*320))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/fin.png')
