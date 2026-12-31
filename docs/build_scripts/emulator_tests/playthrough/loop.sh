#!/bin/bash
# loop.sh in.st name : keep playing, fresh eyes after every dead end
cd /home/claude/emu; export ROMX=${ROMX:-keep.gba} SYMX=${SYMX:-keep.sym}; [ "$1" != "$2.st" ] && cp $1 $2.st; : > /tmp/pl_$2.log
for i in $(seq 12); do TZ=XXX0 timeout 2000 python3 play.py $2.st $2 1900 >> /tmp/pl_$2.log 2>&1; echo "== restart $i" >> /tmp/pl_$2.log; done; touch /tmp/$2.done
