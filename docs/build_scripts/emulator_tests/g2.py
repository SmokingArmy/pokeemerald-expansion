from nbt import *
G=json.load(open('gr.json'));import nbt
r(base(7)+["press UP 60 0","wait 330","press DOWN 20 4","press UP 60 0","wait 330","shot e0"])
P={k:tuple(v) for k,v in J['P'].items()}
r(base(7)+walk((10,56),P['a'])+["wait 300","press LEFT 20 10","press RIGHT 20 0","wait 300","shot e1"])
r(base(7)+walk((10,56),P['c'])+["wait 300","press DOWN 70 0","wait 10","shot e2"])
r(base(7)+["press A 6 60"]+walk((10,56),(40,40))+["wait 20","shot e3"])
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(4)])
