#!/bin/bash
# development round 2: more practice per upgrade, 4 generations, 2 capacity streams, a 300-world acceptance check. Seeds 4301-4306.
cd "$(dirname "$0")"
for s in $(seq 4301 4306); do
 grep -qs DONE d2_$s.txt || { cain-heavy ../study/lineage2 $s 500 5000 4 2 300 > d2_$s.part && mv d2_$s.part d2_$s.txt; sleep 2; }
 [ -s d2_$s.score ] || { cain-heavy ../study/score d2_$s.txt 500 120 4400 0 1 > d2_$s.spart && mv d2_$s.spart d2_$s.score; sleep 2; }
done; echo D2 FINISHED
