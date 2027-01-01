exec(open('/home/claude/w/col/a5.py').read().split("FREE={};LEFT")[0])
for m in names:
    if 'Kanto' in m:continue
    try:RC[m]=reach(m)
    except Exception:continue
    M=load(m);w=M['w'];O=[o for o in M['j'].get('object_events',[])]
    occ={(o['x'],o['y']) for o in O}
    for o in O:
        p=(o['x'],o['y'])
        if p not in RC[m]:continue
        full=RC[m];RC[m]=full-{p}
        N=[(p[0]+a,p[1]+b) for a,b in DV.values() if (p[0]+a,p[1]+b) in RC[m]]
        cut=[n for n in N if not near(m,N[0],n,24)]
        # is the cut-off side more than a corner
        if cut:
            def size(s):
                st=[s];S={s}
                for q in st:
                    for a,b in DV.values():
                        n=(q[0]+a,q[1]+b)
                        if n in RC[m] and n not in S and len(S)<60:S.add(n);st.append(n)
                return len(S)
            z=sorted([size(N[0])]+[size(c) for c in cut])
            if z[-2]>=3:print(m,p,o.get('graphics_id','')[10:40],o['movement_type'][14:],o['flag'],o['script'][-40:],z)
        RC[m]=full
