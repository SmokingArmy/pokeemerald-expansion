exec(open('act2.py').read().split("S='Slate")[0])
for i,(x,y,k) in enumerate(((43,32,"press LEFT 4 30"),(7,30,"press UP 4 30"),(22,21,"press UP 4 30"),(2,9,"press UP 4 30"),(20,55,"press DOWN 4 30"),(29,9,"press UP 4 30"))):go('DrescoCity',x,y,0,0,[k,"shot e%d"%i],out=0)
