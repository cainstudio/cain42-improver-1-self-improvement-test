"""Final verdicts from both scorings. A test is supported only if BOTH support it (PLAN.md).
usage: verdicts.py OUR_TESTS.txt INDEPENDENT_TESTS.txt   Both files are tests.py output. Prints a Markdown table."""
import re,sys
R=re.compile(r'^(\w\d) (NOT SUPPORTED|SUPPORTED)\s+([+-][\d.]+) \[([^\]]+)\] pass mark ([\d.]+) \| corrected p ([\d.]+) \| higher in (\d+), equal in (\d+) of (\d+) \|.*?\| (\w+) - (\w+): (.*)$')
def read(f):
    L=open(f).read().splitlines(); d={}
    for l in L:
        m=R.match(l)
        if m: assert m[1] not in d,m[1]; d[m[1]]=m.groups()[1:]
    return L[0],d
(h1,a),(h2,b)=read(sys.argv[1]),read(sys.argv[2])
assert h1==h2,(h1,h2); assert a and list(a)==list(b),'the two files hold different tests'
assert all(a[k][3]==b[k][3] and a[k][8:10]==b[k][8:10] for k in a),'pass marks or comparisons differ'
print(f'{h1}. Points are percentage points; brackets hold 95% intervals.\n\n| Test | Comparison | Pass mark | Our scoring | Independent scoring | Verdict |\n|---|---|---:|---|---|---|')
for k in a:
    x,y=a[k],b[k]; s=(x[0]=='SUPPORTED')+(y[0]=='SUPPORTED')
    c=lambda z:f'{z[1]} [{z[2]}], p {z[4]}'
    print(f"| **{k}** {x[10][0].upper()+x[10][1:]} | {x[8]} - {x[9]} | {x[3]} | {c(x)} | {c(y)} | {'**Supported**' if s==2 else 'Not supported (the two scorings disagree)' if s else 'Not supported'} |")
