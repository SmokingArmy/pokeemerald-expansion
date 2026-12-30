exec(open('act.py').read().split("S='Slate")[0])
go('SlateportCity',29,16,0,875,["press LEFT 40 60","press SELECT 6 120","shot e0","press DOWN 6 60","shot e1","press A 6 40","press B 6 200","shot e2","press DOWN 20 30","shot e3"],out=0)
bad=0
for k in range(24):
    go('SlateportCity',29,16,k&1,875,["press LEFT 40 %d"%(20+k*5),"press SELECT 6 120","press DOWN 6 60","press A 6 40","press B 6 200","press DOWN 20 30","shot z"],out=0)
    from PIL import Image
    p=Image.open('z.ppm').convert('RGB'); bad+= p.getpixel((235,60))[1]<120 or p.getpixel((235,60))[0]>140
print('select path resets',bad,'/24')
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(4)])
