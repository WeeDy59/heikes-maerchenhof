#!/bin/bash
cd /tmp/claude-0/s/238908589760/scratchpad/r3
while pgrep -f "final.sh|blv/bin/python (jobs|menu).py" >/dev/null; do sleep 3; done
for i in 0 1 2; do OMP_NUM_THREADS=2 ../blv/bin/python portraits.py $i 3 > lp$i.txt 2>&1 & done; wait
../blv/bin/python - <<'P' 2>/dev/null | tail -1 > missing.txt
import jobs,os
print('^('+'|'.join(n for n in jobs.J if not os.path.exists(f'raw/{n}.png'))+')$')
P
./run.sh "$(cat missing.txt)"; echo FERTIG; ls raw/*.png | wc -l
