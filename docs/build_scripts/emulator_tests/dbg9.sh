pkill -x mgba; SDL_AUDIODRIVER=dummy xvfb-run -a timeout 100 /usr/games/mgba -g -t p9 d.gba > mg.log 2>&1 & sleep 4
timeout 90 gdb-multiarch -batch -x g9.gdb /home/claude/repo/pokeemerald.elf 2>&1 | grep -v DWARF; pkill -x mgba
