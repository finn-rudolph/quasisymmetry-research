# Last updated 2026-11-26 22:42 by X45
"""Check all raw W11ALL equations on the h-face against the native plane before core reduction."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from audit import LANE, P

whole=LANE.parent/'M88/scratch/gen3/raw_L11_sss.json'
face=LANE/'scratch/raw_L11_0ss.json'
def read(path, cut):
    dat=json.loads(path.read_text())
    vs=dat['names']
    out={}
    powers=[]
    for stage,lab,poly in dat['conds']:
        terms={}
        for m,c in poly.items():
            mm=list(map(int,m.split(',')))
            if cut and mm[vs.index('h0')]: continue
            c=Fraction(c)
            val=c.numerator*pow(c.denominator,-1,P)%P
            if val:
                key=tuple(sorted((n,i) for n,i in zip(vs,mm) if i and n!='g0'))
                terms[key,mm[vs.index('g0')]]=val
        if terms:
            power=min(i for _,i in terms)
            scale=pow(terms[min(terms)],-1,P)
            out[stage,str(lab)]={(t,i-power):val*scale%P for (t,i),val in terms.items()}
            powers.append(power)
    return out, Counter(powers)
a,pa=read(whole,True)
b,pb=read(face,False)
print('input sha256',*[hashlib.sha256(p.read_bytes()).hexdigest() for p in (whole,face)])
print('nonzero labels',len(a),len(b),'g contents',pa,pb)
assert all(k in a and a[k]==r for k,r in b.items())
for k in a.keys()-b.keys():
    twins=[l for l,r in b.items() if r==a[k]]
    print('additional label',k,'duplicate of',twins)
    assert twins
print('All 85 native stage/label polynomials agree after multiplication by units in F_65521[g0,1/g0]; the additional specialized row duplicates a native row.')
