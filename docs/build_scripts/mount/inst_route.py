from kit import *;import pickle
z=pickle.load(open('route.pkl','rb'));k=z['k'];B_=[int(v)&1023|1<<10|3<<12 for v in [max(set((k.d[20:32,46:70]&1023).ravel().tolist()),key=(k.d[20:32,46:70]&1023).ravel().tolist().count)]*4];print([v&1023 for v in B_])
install(k,'MountainRoad','mountain_road','mountain_road_b','LAYOUT_MOUNTAIN_ROAD','InitTilesetAnim_MountainRoad',B_);anim('MountainRoad','data/tilesets/primary/mountain_road/anim/steam.bin',z['ST0'],8,6,9,z['FR'])
