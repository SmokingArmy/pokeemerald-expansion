from kit import *;import pickle
z=pickle.load(open('cave.pkl','rb'));k=z['k'];install(k,'CrystalCavern','crystal_cavern','crystal_cavern_b','LAYOUT_CRYSTAL_CAVERN','InitTilesetAnim_CrystalCavern',[int(k.d[0,0])&1023|1<<10|3<<12]*4);anim('CrystalCavern','data/tilesets/primary/crystal_cavern/anim/twinkle.bin',z['T0'],3,6,10,z['FR'])
