exec(open('sig.py').read())
b.flag(badge,1);b.var(FS,4)
# the harbor calls while walking around in Bellin
b.warp('OldaleTown',24,20,300)
for i in range(60):
    b.tap('LEFT' if i%2 else 'RIGHT',16,4)
    if b.lock:break
st('steps %d'%i);say();st('after call')
print('call flag',b.flag(F_('FLAG_CALL_HARBOR')))
b.warp('Tidehaven_HarborOffice',10,8,240);b.tap('UP',4,20);b.tap('A',4,40);say();st('engineer');print('board',b.flag(0x25))
sheet('/tmp/fr/g1.png',c=5)
