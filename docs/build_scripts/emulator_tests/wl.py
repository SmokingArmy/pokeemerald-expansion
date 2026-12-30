exec(open('act2.py').read().split("S='Slate")[0])
k=[]
for i in range(14):k+=["press LEFT 34 0","press RIGHT 34 0"]
go('GalaxyRoute',33,59,0,0,k+["wait 500","shot e0","press A 4 200","shot e1"],out=1)
subprocess.run(['python3','m.py','o2.png','e0','e1'])
