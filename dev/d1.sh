#!/bin/bash
# development round 1: six lineages, waits for the inheritance run, one short turn at a time
cd "$(dirname "$0")"; P=/root/cain-work/cie1-inherit-20261216/repo/results/raw/progress.log
until grep -q "ALL DONE" $P; do sleep 30; done
for s in $(seq 4201 4206); do
 grep -q DONE d1_$s.txt 2>/dev/null || { cain-heavy ../study/lineage $s 500 1500 > d1_$s.part && mv d1_$s.part d1_$s.txt; sleep 5; }
 [ -s d1_$s.score ] || { cain-heavy ../study/score d1_$s.txt 500 80 4300 0 1 > d1_$s.spart && mv d1_$s.spart d1_$s.score; sleep 5; }
done; echo D1 FINISHED
