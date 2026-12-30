"""Fails if two variables or two flags share one slot. Run after adding any."""
import re,sys,collections
bad=0
for f,p in(('include/constants/vars.h','VAR_'),('include/constants/flags.h','FLAG_')):
    d=collections.defaultdict(list)
    for l in open(f):
        m=re.match(r'#define\s+('+p+r'\w+)\s+\(?(0x[0-9A-Fa-f]+)\)?\s*(//.*)?$',l.strip())
        if m:d[int(m[2],16)].append(m[1])
    for k,v in d.items():
        if len(v)>1:print(f,hex(k),v);bad=1
sys.exit(bad)
