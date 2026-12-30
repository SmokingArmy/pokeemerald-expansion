exec(open('act2.py').read().split("S='Slate")[0])
go('GalaxyRoute',34,54,0,0,["press LEFT 24 0","wait 300","shot e0"],out=0)
subprocess.run(['python3','m.py','o2.png','e0'])
