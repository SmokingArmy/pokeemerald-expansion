exec(open('sig.py').read())
# the whole mission from the buoys to the recording
b.flag(0x25,1);b.flag(badge,1);b.var(FS,5);b.var(VS,2);b.flag(F_('FLAG_CALL_HARBOR'),1);b.flag(F_('FLAG_MISSION_PLATFORM_ACTIVE'),1)
for n,(x,y,k) in enumerate(((12,18,'LEFT'),(34,24,'LEFT'),(20,40,'UP'))):
    b.warp('SignalPlatform',x,y,300);cap();b.tap(k,6,20);b.tap('A',6,30);say(every=3);st('buoy %d'%n);cap()
b.warp('SignalPlatform',20,26,300);b.step(60);cap();
