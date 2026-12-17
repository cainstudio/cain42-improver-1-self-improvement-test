"""How often each arm's upgrade was kept, and its CPU seconds. The cpu field is a running total, so an arm's cost is the step from the line before. usage: cost.py RAW..."""
import sys,re,collections,statistics as st
A=collections.defaultdict(list)
for f in sys.argv[1:]:
    last=0
    for l in open(f):
        m=re.match(r'(\S+) (\d+) by=(\S+) .*?accepted=(\d) .*?cpu=([\d.]+)',l)
        if not m or m[1].startswith('raw') or m[3]=='-': continue
        c=float(m[5]); A[re.sub(r'\..*','',m[1])].append((int(m[4]),c-last)); last=c
print('arm      upgrades  kept   share  CPU s each')
for k,v in A.items(): print(f'{k:8s} {len(v):7d} {sum(a for a,_ in v):6d} {sum(a for a,_ in v)/len(v):7.0%} {st.mean(c for _,c in v):10.1f}')
