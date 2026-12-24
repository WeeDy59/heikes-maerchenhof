#!/bin/bash
cd /tmp/claude-0/s/238908589760/scratchpad/r3
while pgrep -f "blv/bin/python jobs.py" >/dev/null; do sleep 2; done
# fehlende Einzelbilder nachholen
../blv/bin/python - <<'P' 2>/dev/null | tail -1 > missing.txt
import jobs,os
print('^('+'|'.join(n for n in jobs.J if not os.path.exists(f'raw/{n}.png') and not n.startswith(('zone','karte')))+')$')
P
./run.sh "$(cat missing.txt)"
./run.sh '^zone_|^karte$'
../blv/bin/python menu.py 2560 1200 40 2>&1 | grep -E 'Error|line [0-9]'; ../blv/bin/python sky.py 1 2 3 4 4_alt 5 6; ../blv/bin/python comp.py karte menu
ls raw/*.png | wc -l
