import json,struct,subprocess,sys
R='/home/claude/repo/';g=json.load(open(R+'data/maps/map_groups.json'))
idx={}
for gi,n in enumerate(g['group_order']):
    for mi,m in enumerate(g[n]): idx[m]=(gi,mi)
rom=bytearray(open('/home/claude/w/testbase.gba','rb').read());o=0x087ddeb8-0x8000000
stops=[l.split(':') for l in sys.argv[1:]]
for k,(m,x,y) in enumerate(stops):
    b=bytearray(rom);b[o:o+8]=struct.pack('<4H',*idx[m],int(x),int(y));open('t.gba','wb').write(b)
    open('s2.txt','w').write("wait 300\n"+"press START 6 90\npress A 6 200\n"*1+"press A 6 200\npress A 6 200\nwait 300\nshot %s\n"%('q%d'%k))
    subprocess.run(['./fe','t.gba','u.sav','s2.txt'],stdout=subprocess.DEVNULL)
subprocess.run(['python3','m.py','o.png']+['q%d'%k for k in range(len(stops))])
