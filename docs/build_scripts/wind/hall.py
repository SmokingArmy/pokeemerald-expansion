# the hall in the mirror world: its building already stood in Meridian, so it gets one of its own
zm=pickle.load(open('/home/claude/w/mirror/station.pkl','rb'));picmap.write(zm,'MirrorStation','mirror_station','LAYOUT_MIRROR_STATION','InitTilesetAnim_MirrorStation')
s=rd('src/data/mirror_border.h');s=re.sub(r'sMirrorBorder_Station\[32\] = \{.*?\};','sMirrorBorder_Station[32] = {%s};'%', '.join('0x%X'%v for v in zm['SK']),s);s=re.sub(r'MIRROR_PALETTE_STATION \d+','MIRROR_PALETTE_STATION %d'%zm['SKYP'],s);wr('src/data/mirror_border.h',s)
f='data/maps/MirrorStation/scripts.inc';s=rd(f);fx=''.join(f'	setmetatile {x}, {y}, {int(v)&1023}, {"TRUE" if int(v)>>10&3 else "FALSE"}\n' for (x,y),v in sorted(zm['fix'].items(),key=lambda q:(q[0][1],q[0][0])))
s,c=re.subn(r'(MStat_Mended:\n)(?:\tsetmetatile .*\n)+',lambda m:m[1]+fx,s);assert c==1;wr(f,s)
f='data/maps/MirrorStation/map.json';j=json.load(open(R+f));j['bg_events']=[b for b in j['bg_events'] if b['script'] not in('MStat_Hall','MStat_Door')]+[S(x,16,'MStat_Hall') for x in(17,18,21,22)]+[S(x,16,'MStat_Door') for x in(19,20)]
for b in j['bg_events']:
    if not int(zm['g'][b['y'],b['x']])>>10&3:print('SIGN ON FREE GROUND',b['script'],b['x'],b['y'])
json.dump(j,open(R+f,'w'),indent=2,ensure_ascii=False)
