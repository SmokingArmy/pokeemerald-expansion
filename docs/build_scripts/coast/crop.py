from PIL import Image
i=Image.open('/tmp/fr/t.png');i.crop((190,130,790,500)).resize((1800,1110),0).save('/tmp/fr/ct.png');i.crop((440,380,1000,790)).resize((1680,1230),0).save('/tmp/fr/cu.png')
