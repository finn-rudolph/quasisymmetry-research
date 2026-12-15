"""X226. Weighted leading parts, using two-component dot and area products.
Run with PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X226 swarm/X226/face.py
or append --check. The Lean proof of the identities is independent of this program.
"""
from hashlib import sha256
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import sys
from correct import identities
from reduce import jet

dest = Path('lean-pressure/QS/Proofs/TransverseAlgSignedRows.lean')
r,rows,_=identities()

def wt(n):
    if n=='X': return 1
    if n[0] in 'pt' and n[1:].isdigit(): return 1+int(n[1:])
    if n[0] in 'AB' and len(n)==3 and n[1:].isdigit(): return int(n[1])+int(n[2])
    return 0

def collect(row,d):
    # Quadratic generators of the two isotropic lines. Reduce only
    # monomials of ordinary weight at least d. Each pairing saves two.
    out=Counter()
    def add(m,c):
        if c==0:return
        if sum(map(wt,m))<d:
            out[tuple(sorted(m))]+=c
            return
        t=sorted(n for n in m if n[0]=='t' and wt(n))
        p=sorted(n for n in m if n[0]=='p' and wt(n))
        if len(t)>=2:
            a,b=t[:2]
            m=list(m);m.remove(a);m.remove(b)
            add(m+['A'+a[1:]+b[1:]],c)
            add(m+['p'+a[1:],'p'+b[1:]],-c)
        elif t and p and p[0][1:]<t[0][1:]:
            a,b=p[0],t[0]
            m=list(m);m.remove(a);m.remove(b)
            add(m+['B'+a[1:]+b[1:]],c)
            add(m+['t'+a[1:],'p'+b[1:]],c)
        else:out[tuple(sorted(m))]+=c
    for m,c in row.terms():
        add([n for n,e in zip(r.names,m) for _ in range(e)],Q(int(c.p),int(c.q)))
    for m,c in out.items():assert not c or sum(map(wt,m))<=d,(m,c)
    return [(m,c) for m,c in out.items() if c]

tables={k:collect(rows[k],d) for k,d in zip('QCMN',range(2,6))}
letters=sorted({n for mm in tables.values() for m,c in mm for n in m})
if '--show' in sys.argv:
    print('letters',letters)
    for k,d in zip('QCMN',range(2,6)):
        print(k,len(rows[k]),len(tables[k]),sum(sum(map(wt,m))==d for m,c in tables[k]))
    sys.exit(0)

from disk import Ring
from flint import fmpq
import re
import textwrap

def pair(n):
    return n[0] in 'AB' and len(n)==3 and n[1:].isdigit()

def jetletter(n):
    return n[0] in 'pt' and n[1:].isdigit()

def profile(n):
    return not pair(n) and not jetletter(n) and n not in ('K','X','r')

R=Ring('s k g x y Z d '+ ' '.join(c+str(i) for c in 'uv' for i in range(1,6))+' '+
    ' '.join(n for n in letters if profile(n) or n=='r'))
s,k,g,x,y,Z,d=R.get('s k g x y Z d')
def uv(c,i):
    return (R.one if c=='u' else R.one/2) if i=='0' else R.g[c+i]

def sample(n):
    if pair(n):
        _,i,j=n
        a,b=uv('v',i)*uv('u',j),uv('u',i)*uv('v',j)
        return k*g*(a+b if n[0]=='A' else s*(a-b))
    if jetletter(n):
        return y*uv('u',n[1])*(s if n[0]=='t' else 1)
    if n=='K':return k
    if n=='X':return x
    return R.g[n]

def leading(mm,degree):
    t=R.zero
    for m,c in mm:
        if sum(map(wt,m))<degree:continue
        term=R.const(fmpq(c.numerator,c.denominator))
        for n in m:term*=sample(n)
        t+=term
    return t

def face(mm,degree):
    t=leading(mm,degree)
    a,b=divmod(t,s*s+1)
    # Write the surviving coefficients over Z=(I²+s j)/k.
    q=divmod(b*s,s*s+1)[1] if degree==3 else b
    I,j,e=R.get('I j e')
    q=R.sub(q,e=2-d)
    if degree==4: q=divmod(k*q,k*R.g["r"]-1)[1]
    c=R.coeff(q,I=2)
    f=(q-c*(I**2+s*j))//k + c*Z
    assert f*k==(q-c*(I**2+s*j))+c*k*Z, (degree,q-c*(I**2+s*j)-k*(f-c*Z))
    assert all(n in ('g','x','y','Z','d') or n[0] in 'uv'
        for n,e in zip(R.names,f.degrees()) if e>0),(degree,f)
    if degree==4: t=divmod(k*t,k*R.g["r"]-1)[1]
    t=t-(-s if degree==3 else 1)*(k*R.sub(f,Z=0,d=2-e)+R.sub(c,d=2-e)*(I**2+s*j))
    a,b=divmod(t,s*s+1)
    assert not b,b
    return f,a

laws={n:face(tables[n],i) for i,n in enumerate('QCMN',2)}
if '--laws' in sys.argv:
    for n,(f,a) in laws.items():print(n,len(f),len(a),f if n in 'QC' else '')
    sys.exit(0)
