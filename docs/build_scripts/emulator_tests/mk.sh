cd /home/claude/repo; python3 /tmp/tb.py on; make -j4 2>&1 | grep -iE ' error|undefined|Error:'; cp pokeemerald.gba ../emu/bot.gba; arm-none-eabi-nm pokeemerald.elf > ../emu/bot.sym; python3 /tmp/tb.py off
cd /home/claude/emu; python3 mkroom.py
