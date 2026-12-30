exec(open('new.py').read())
cmd(0xBEE3)
sb=b.u32(SYM['gSaveBlock1Ptr'])
import re
def dump(l):
    print(l,b.u32(SYM['gSaveBlock1Ptr']))
dump('x')
