#!/bin/bash
# Shows that verify.sh notices changes, even when the hash list is rebuilt to hide them. Works on copies. (about 5 minutes per case that reaches the rescore)
cd "$(dirname "$0")"; e=0; f1=$(ls results/raw | grep txt | head -1 | cut -d. -f1)
try(){ T=$(mktemp -d); cp -r *.sh *.py *.cpp *.h results "$T/"; ( cd "$T"; eval "$2"; ./verify.sh > out 2>&1 ) && { echo "MISSED  $1"; e=1; } || { echo "caught  $1"; }; rm -rf "$T"; }
try "a score raised" "sed -i '0,/ CAP8.0 0 /s// CAP8.0 0 1/' results/scores/$f1.score"
try "a score raised and the tests recomputed" "sed -i -E '0,/ CAP8.0 0 0/s// CAP8.0 0 1/' results/scores/$f1.score; python3 tests.py results/scores/*.score > results/TESTS.txt"
try "an improver swapped for another" "python3 - <<'P'
import re; p='results/raw/$f1.txt'; s=open(p).read(); h=re.search(r'^HAND .*genome=(\S+)',s,re.M)[1]; s=re.sub(r'^(CAP8\.0 .*genome=)\S+',lambda m:m[1]+h,s,flags=re.M); open(p,'w').write(s)
P"
try "a refused upgrade marked as kept" "sed -i '0,/accepted=0/s//accepted=1/' results/raw/$f1.txt"
try "a lineage removed" "rm results/scores/$f1.score results/raw/$f1.txt"
[ $e = 0 ] && echo "ALL CAUGHT" || echo PROBLEM; exit $e
