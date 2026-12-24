#!/bin/bash
# run.sh <regex...> : rendert parallel in 3 Prozessen
cd /tmp/claude-0/s/238908589760/scratchpad/r3; P=3
for i in $(seq 0 $((P-1))); do PART=$i PARTS=$P OMP_NUM_THREADS=2 ../blv/bin/python jobs.py "$@" > log$i.txt 2>&1 & done; wait
grep -hE "Error|error:|Traceback|line [0-9]+, in" log*.txt | grep -v CUEW | head -20
