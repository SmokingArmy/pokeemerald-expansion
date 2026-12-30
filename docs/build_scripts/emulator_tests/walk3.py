exec(open('act.py').read().split("S='Slate")[0])
M='EvermereLakeside'
go(M,29,15,0,0,["press UP 120 30","shot e0"],out=0)
go(M,29,9,0,0,["press DOWN 120 30","shot e1"],out=0)
go(M,20,31,0,0,["press UP 200 30","shot e2"],out=0)
go(M,20,18,0,0,["press DOWN 200 30","shot e3"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(4)])
