#!/bin/bash
cd /tmp/claude-0/s/238908589760/scratchpad/r3
export ZP=80 ZS=12
for i in 0 1; do OMP_NUM_THREADS=2 ../blv/bin/python portraits.py $i 2 > lp$i.txt 2>&1 & done; wait; echo "portraits $(date +%T)"
./run.sh '^heike_|^npc_'; echo "figuren $(date +%T)"
../blv/bin/python menu.py 1920 900 20 2>&1 | grep -E 'Error|line [0-9]'; ../blv/bin/python comp.py menu; echo "FERTIG4 $(date +%T)"
