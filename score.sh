#!/bin/bash
# Scores every improver of every finished lineage on new worlds. usage: ./score.sh RAWDIR OUTDIR
cd "$(dirname "$0")"; . ./settings.sh; mkdir -p "$2"; [ -x ./score ] || g++ -O3 -std=c++17 -o score score.cpp || exit 1
for f in "$1"/*.txt; do s=$(basename $f .txt); [ -s "$2/$s.score" ] && continue
 $RUNNER ./score $f $TRIALS $WORLDS $BASE $KINDS > "$2/$s.part" && mv "$2/$s.part" "$2/$s.score" || exit 1; sleep 2
done
