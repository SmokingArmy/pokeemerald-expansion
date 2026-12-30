exec(open('new.py').read())
b.h.retro_reset();b.step(190)
for i in range(48):b.step(48);b.img().convert('RGB').save(f'/tmp/ps/op_{i:02d}.png')
