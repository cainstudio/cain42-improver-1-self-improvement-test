#!/bin/bash
# Offline check. Needs g++ (C++17) and python3 only; no network.
# usage: ./verify.sh            hashes, record structure, tests, and a full rescore of one lineage (about 5 minutes)
#        ./verify.sh all        the same, rescoring every lineage (about 2 hours)
#        ./verify.sh rerun SEED also repeats that whole lineage from nothing (about 10 minutes more)
cd "$(dirname "$0")"; . ./settings.sh; e=0; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
bad(){ echo "PROBLEM: $1"; e=1; }
[ -f SHA256SUMS ] && { sha256sum --quiet -c SHA256SUMS && echo "file hashes: match" || bad "file hashes"; }
python3 -I check.py results/raw/*.txt || bad "record structure"
if ls results/scores/*.score >/dev/null 2>&1; then
 python3 tests.py results/scores/*.score > "$T/t"; cmp -s "$T/t" results/TESTS.txt && echo "planned tests: reproduced exactly" || bad "planned tests differ"
 g++ -O3 -std=c++17 -o "$T/score" score.cpp || exit 1
 if [ "$1" = all ]; then L=$(ls results/raw/*.txt); else L=results/raw/${2:-$(ls results/raw | grep txt | head -1 | cut -d. -f1)}.txt; fi; n=0
 for f in $L; do s=$(basename $f .txt); "$T/score" $f $TRIALS $WORLDS $BASE $KINDS > "$T/s"; cmp -s "$T/s" results/scores/$s.score || bad "scores of lineage $s differ"; n=$((n+1)); done; echo "$n lineage(s) rescored from the recorded improvers"
fi
if [ "$1" = rerun ]; then g++ -O3 -std=c++17 -o "$T/lineage" lineage.cpp || exit 1
 "$T/lineage" $2 $TRIALS $EPISODES $GENERATIONS $STREAMS $CHECKWORLDS | sed -E 's/cpu=[0-9.]+ //' > "$T/l"; cmp -s "$T/l" <(sed -E 's/cpu=[0-9.]+ //' results/raw/$2.txt) && echo "lineage $2: repeated exactly" || bad "lineage $2 not repeated"; fi
[ $e = 0 ] && echo PASS || echo FAIL; exit $e
