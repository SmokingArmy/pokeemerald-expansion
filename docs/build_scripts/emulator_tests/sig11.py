exec(open('sig.py').read())
b.flag(0x25,1);b.var(0x40FB,1);b.flag(F_('FLAG_CALL_HARBOR'),1);b.flag(F_('FLAG_CALL_FRIEND'),1);b.var(FS,5);b.var(VS,2);b.flag(F_('FLAG_SIGNAL_BUOY_2'),1)
b.warp('SignalPlatform',34,22,300);b.step(60);cap()
b.warp('SignalPlatform',22,26,300);b.step(60);cap()
b.var(VS,6);b.warp('SignalPlatform',29,20,300);b.step(31);cap()
import json as J
g=Image.open('/tmp/fr/g10.png');gg=Image.open('/tmp/fr/g4.png')
T=[Image.fromarray(q) for q in o]+[g.crop((245,165,485,325)),gg.crop((490,1650,730,1810)),gg.crop((1225,1320,1465,1480))]
W=Image.new('RGB',(3*485+5,2*325+5),(10,10,24))
for i,t in enumerate(T):W.paste(t.resize((480,320),0),(5+i%3*485,5+i//3*325))
W.save('/mnt/user-data/outputs/Signal_Platform.png')
