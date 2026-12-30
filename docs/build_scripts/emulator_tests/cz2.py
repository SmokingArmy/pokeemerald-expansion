import sys
src=open('cz.py').read().replace("q=sys.argv[1]","q='wl'").replace("wl=(851,1579,1573,16,30)","wl=(851,%s,1573,16,64)"%sys.argv[1]).replace("until(ACT)\n    a=","until(ACT)\n    b.wr(SYM['gBattleMons']+OFF['size']*0+0,b'')\n    a=").replace("save(q)","save('w%s',8)"%sys.argv[1])
exec(src)
