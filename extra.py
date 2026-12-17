"""Comparisons without a verdict, added after PLAN.md was frozen and before any final score existed. See ADDENDUM.md.
usage: extra.py SCOREFILE...   Same averaging and intervals as tests.py. Standard library only."""
import sys,random,statistics as st,collections
D=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        t=l.split()
        if len(t)==4: D[int(t[0])][t[1],int(t[2])]=float(t[3])
S=sorted(D); have={k for s in S for _,k in D[s]}
def boot(v): r=random.Random(1); b=sorted(st.fmean(r.choices(v,k=len(v))) for _ in range(20000)); return b[500],b[19499]
print(len(S),'lineages. No verdicts.')
for ks,txt in (((0,1),'practised kinds'),((2,3,4),'sealed kinds')):
    if not set(ks)<=have: continue
    v=[100*st.mean(D[s]['A8',k]-D[s]['LONG',k] for k in ks) for s in S]; lo,hi=boot(v)
    print(f'A8 - LONG, improving solvers, {txt}: {st.mean(v):+.2f} [{lo:+.2f}, {hi:+.2f}] | higher in {sum(x>0 for x in v)} of {len(v)}')
