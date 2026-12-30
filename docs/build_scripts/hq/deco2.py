P(s,chart(),390,6);P(s,screenw(1),297,10) if 0 else None
# right wall: server rack
P(s,RM.srvA,384,118);s.over((380,112,432,144))
# energy cells beside the reactor
for q,c in enumerate((((16,72,104,255),(24,136,168,255),CY),((96,24,72,255),(168,40,104,255),(240,120,176,255)),((16,72,104,255),(24,136,168,255),CY))):
    y=210+q*24;P(s,cell(c),160,y);s.over((160,y,176,224)) if q==0 else None
# restoring pod
P(s,pod(),272,222);s.over((270,220,304,224))
# crates and a scanner cart by the specimen bank
P(s,RM.crateA,2,104);s.over((0,100,32,112));P(s,RM.crateB,2,-99) if 0 else None
# lounge: plants, papers, lamp-lit desk screen
P(s,RM.PLANT,274,176) if 0 else None
P(s,RM.PLANT,274,183);s.over((272,176,288,192))
P(s,cut(ne,92,90,104,103),0,0) if 0 else None
P(s,cut(ne,92,170,104,182),402,259)
P(s,cut(ne,79,184,91,195),412,254) if 0 else None
