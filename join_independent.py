"""Turns the independent scorer's per-world rows (name seed kind world score) into this study's score format: the mean per improver and kind. usage: join_independent.py OUTDIR FILE.tsv..."""
import sys,collections,os
for f in sys.argv[2:]:
    d=collections.OrderedDict()
    for l in open(f): n,s,k,w,x=l.split(); d.setdefault((s,n,k),[]).append(float(x))
    c={len(v) for v in d.values()}; assert len(c)==1,(f,c)
    open(os.path.join(sys.argv[1],os.path.basename(f).replace('.tsv','.score')),'w').writelines(f'{s} {n} {k} {sum(v)/len(v):.8f}\n' for (s,n,k),v in d.items())
