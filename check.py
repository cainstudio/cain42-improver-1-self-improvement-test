"""Structure of every lineage record: all 43 improvers present, right editor, right start, gate rule obeyed, kept version follows from the proposal. usage: check.py FILES"""
import sys,re
K,J=8,4; e=0
def rd(f):
    R={}; done=False
    for l in open(f):
        if l.startswith('DONE'): done=l.split()[1]; continue
        m=re.match(r'(\S+) (\d+) by=(\S+) from=(\S+) accepted=(\d) gate=(-?[\d.]+) cpu=[\d.]+ genome=([^ ]+),? # ',l)
        assert m,('unreadable',f,l[:60]); R[m[1]]=(m[2],m[3],m[4],int(m[5]),float(m[6]),m[7])
    return R,done
want={f'A{k}':(f'A{k-1}',f'A{k-1}') for k in range(1,K+1)}
want.update({f'F{k}':('I0',f'F{k-1}') for k in range(2,K+1)})
for j in range(J):
    want.update({f'CAP{k}.{j}':(f'A{k}','I0') for k in (0,K//2,K)}); want.update({f'CAPF.{j}':(f'F{K}','I0'),f'CAPH.{j}':('HAND','I0'),f'CAPR.{j}':('RANDOM','I0')})
want['LONG']=('I0','I0'); g0=None
for f in sys.argv[1:]:
    try:
        R,done=rd(f); s=re.search(r'(\d+)\.txt$',f)[1]; assert done==s,'unfinished or wrong seed'
        assert set(R)==set(want)|{'raw'+n for n in want}|{'I0','HAND'},'missing or extra improvers'
        G={n:r[5] for n,r in R.items()}; G['A0']=G['I0']; G['F1']=G['A1']; g0=g0 or (G['I0'],G['HAND']); assert (G['I0'],G['HAND'])==g0,'different starting improvers'
        for n,(by,fr) in want.items():
            r,w=R[n],R['raw'+n]; assert r[0]==s and r[1]==by and r[2]==fr and w[1:5]==r[1:5],(n,'editor or start')
            assert r[5]==(w[5] if r[3] else G[fr]),(n,'kept version does not follow from the decision'); assert not(r[3] and r[4]<0) and not(not r[3] and r[4]>0),(n,'check rule broken')
    except AssertionError as x: print('PROBLEM',f,x); e=1
print(len(sys.argv)-1,'lineage records checked'); sys.exit(e)
