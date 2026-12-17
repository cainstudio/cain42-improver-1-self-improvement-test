"""The planned tests of PLAN.md. usage: tests.py SCOREFILE...   lines: seed name kind score   (reads this study's scores or the independent ones)
One value per lineage: mean over streams within each kind, then equal weight per kind. Standard library only, fixed random seeds."""
import sys,random,statistics as st,collections
D=collections.defaultdict(dict)
for f in sys.argv[1:]:
    for l in open(f):
        t=l.split()
        if len(t)==4: D[int(t[0])][t[1],int(t[2])]=float(t[3])
S=sorted(D); P,X=(0,1),(2,3,4); kinds={k for s in S for _,k in D[s]}
def val(s,n,ks):
    r=[]
    for k in ks:
        v=[x for (m,q),x in D[s].items() if q==k and (m==n or m.split('.')[0]==n)]; assert len(v)==(4 if n.startswith('CAP') else 1),(s,n,k,len(v)); r.append(st.mean(v))
    return 100*st.mean(r)
def boot(v): r=random.Random(1); b=sorted(st.fmean(r.choices(v,k=len(v))) for _ in range(20000)); return b[500],b[19499]
def flip(v): r=random.Random(2); m=sum(v); return (1+sum(sum(x if r.random()<.5 else -x for x in v)>=m-1e-12 for _ in range(50000)))/50001
def holm(p):
    o=sorted(range(len(p)),key=p.__getitem__); h=[0]*len(p); m=0
    for k,i in enumerate(o): m=max(m,min(1,p[i]*(len(p)-k))); h[i]=m
    return h
FAM=[('gate',[('C1','CAPH','CAP0',P,1.0,'the test can see a better improver')]),
 ('primary',[('P1','CAP8','CAP0',P,1.0,'the evolved improver makes better improvers'),('P2','CAP8','CAPF',P,.5,'improving itself is what mattered')]),
 ('secondary',[('S1','A8','I0',P,1.0,'it is better at improving solvers'),('S2','A8','I0',X,1.0,'so it is on sealed kinds'),('S3','CAP8','CAP0',X,.5,'the improvers it makes are better on sealed kinds'),
  ('S4','A8','F8',P,.5,'improving itself beats being improved by the original'),('S5','CAP8','CAP4',P,.5,'later generations still add'),('S6','CAP8','LONG',P,0,'it beats the original given all the compute')])]
print(len(S),'lineages')
for fam,T in FAM:
    T=[t for t in T if set(t[3])<=kinds]; V=[[val(s,a,k)-val(s,b,k) for s in S] for _,a,b,k,_,_ in T]; H=holm([flip(v) for v in V])
    for (i,a,b,k,bar,txt),v,h in zip(T,V,H):
        lo,hi=boot(v); m=st.mean(v); sd=st.stdev(v) if len(v)>1 else 0
        print(f"{i} {'SUPPORTED    ' if h<.05 and m>=bar else 'NOT SUPPORTED'} {m:+6.2f} [{lo:+.2f}, {hi:+.2f}] pass mark {bar} | corrected p {h:.4f} | higher in {sum(x>0 for x in v)}, equal in {sum(x==0 for x in v)} of {len(v)} | SD {sd:.2f} | {a} - {b}: {txt}")
for b,txt in (('CAPH','a hand-written improver'),('CAPR','blind random search')):
    v=[val(s,'CAP8',P)-val(s,b,P) for s in S]; lo,hi=boot(v); print(f'No verdict: CAP8 - {b} {st.mean(v):+.2f} [{lo:+.2f}, {hi:+.2f}] (evolved improver v {txt})')
names=list(dict.fromkeys(n.split('.')[0] for n,_ in D[S[0]]))
print('\nMean score in points: kinds '+' '.join(f'{k:>6d}' for k in sorted(kinds))+'    practice'+('  sealed' if set(X)<=kinds else ''))
for n in names: print(f'  {n:24s} '+' '.join(f'{st.mean(val(s,n,(k,)) for s in S):6.2f}' for k in sorted(kinds))+f'    {st.mean(val(s,n,P) for s in S):6.2f}'+(f'  {st.mean(val(s,n,X) for s in S):6.2f}' if set(X)<=kinds else ''))
