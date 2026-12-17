#!/bin/bash
# Runs the lineages: one file per seed. Finished files are kept and skipped, so it can be stopped and started again.
# usage: ./run.sh FIRST_SEED LAST_SEED OUTDIR    (RUNNER="cain-heavy" makes each run wait its turn on a shared machine)
cd "$(dirname "$0")"; . ./settings.sh; mkdir -p "$3"; [ -x ./lineage ] || g++ -O3 -std=c++17 -o lineage lineage.cpp || exit 1
for s in $(seq $1 $2); do [ -s $3/$s.txt ] && continue
 $RUNNER ./lineage $s $TRIALS $EPISODES $GENERATIONS $STREAMS $CHECKWORLDS > $3/$s.part && mv $3/$s.part $3/$s.txt && echo "$(date -u +%FT%TZ) $s" >> $3/../progress.log || { echo "FAILED $s" >> $3/../progress.log; exit 1; }
 sleep 2
done; echo "ALL DONE $1-$2" >> $3/../progress.log
