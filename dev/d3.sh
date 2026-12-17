#!/bin/bash
# development round 3: 1,500 episodes per upgrade, 8 generations, 4 capacity streams, a 200-world acceptance check. Seeds 4401-4406.
cd "$(dirname "$0")"
for s in $(seq 4401 4406); do
 grep -qs DONE d3_$s.txt || { cain-heavy ../study/lineage3 $s 500 1500 8 4 200 > d3_$s.part && mv d3_$s.part d3_$s.txt; sleep 2; }
 [ -s d3_$s.score ] || { { grep -v ^raw d3_$s.txt > d3_$s.final; } && cain-heavy ../study/score d3_$s.final 500 100 4400 0 1 > d3_$s.spart && mv d3_$s.spart d3_$s.score; sleep 2; }
done; echo D3 FINISHED
