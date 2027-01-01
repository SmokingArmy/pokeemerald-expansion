exec(open('/home/claude/w/col/ov.py').read().split("if __name__")[0])
fr,RC=pickle.load(open('/tmp/fr.pkl','rb'));S=pickle.load(open('/tmp/S.pkl','rb'))
Q={m:[s for s in S[m] if s[2]>=.88] for m in S}
def groups(L,g=3):
    L=[s[:2] for s in L];out=[]
    while L:
        st=[L.pop()];c=list(st)
        while st:
            x,y=st.pop()
            for p in L[:]:
                if max(abs(p[0]-x),abs(p[1]-y))<=g:L.remove(p);st.append(p);c.append(p)
        out.append(c)
    return out
pickle.dump(Q,open('/tmp/Q.pkl','wb'));t=0
for m in sorted(Q,key=lambda m:-len(Q[m])):
    if Q[m]:print(m,len(Q[m]),len(groups(Q[m])),end=' | ');t+=len(Q[m])
print(t)
