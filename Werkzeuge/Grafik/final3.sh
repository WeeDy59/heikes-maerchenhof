#!/bin/bash
cd /tmp/claude-0/s/238908589760/scratchpad/r3
export ZP=80 ZS=12
miss(){ ../blv/bin/python - <<'P' 2>/dev/null | tail -1
import jobs,os
print('^('+'|'.join(n for n in jobs.J if not os.path.exists(f'raw/{n}.png') and not n.startswith(('zone','karte')))+')$')
P
}
./run.sh "$(miss)"; echo "einzelbilder fertig $(date +%T)"
for i in 0 1 2; do OMP_NUM_THREADS=2 ../blv/bin/python portraits.py $i 3 > lp$i.txt 2>&1 & done; wait; echo "portraits fertig $(date +%T)"
./run.sh '^zone_|^karte$'; echo "zonen fertig $(date +%T)"
../blv/bin/python menu.py 1920 900 20 2>&1 | grep -E 'Error|line [0-9]'; ../blv/bin/python sky.py 1 2 3 4 4_alt 5 6; ../blv/bin/python comp.py karte menu
echo "ALLES FERTIG $(date +%T)"
