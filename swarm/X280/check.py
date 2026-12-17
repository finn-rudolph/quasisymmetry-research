"""Initial integer comparison for 13. Run from the repository root with
swarm/sw run X280 swarm/X280/check.py

This test reads the Lean source. The Lean proof checks the full polynomials
on its own, including the two additional inputs to NRow.full. Those two can
be omitted here since k^4 terms of nLeading have degree at most six and
Lift.total_degree bounds the remainder by six at zero inverse exponent.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import re
import sys

SRC = Path('lean-pressure/QS')
SLOTS = ['k', 'ki', 'nu', 'ni', 'X', *[s+str(i) for s in 'pt' for i in range(7)],
         'J', *['pad'+str(i) for i in range(20,25)], 'e', 'j', 'I', 'H22', 'H13',
         'P', 'P₁', 'A₁', 'H04', 'H05', 'H14', 'H23', 'H40']
WT = [1,0,0,0,1] + list(range(1,8))*2


def degree(v):
    return sum(i*j for i,j in zip(WT,v))


def add(a,m,c):
    a[m] = a.get(m,0)+c
    if not a[m]:
        del a[m]


def corrected():
    a = {}
    s = (SRC/'Proofs/TransverseInvN.lean').read_text()
    for block in re.findall(r'def Jet.Ng\d+_\d+ [^\n]+\n(.*?)\n\n',s,re.S):
        for x,t in [('p','p'),('T','t')]:
            z = 'z.'+x
            for i in reversed(range(7)):
                block = block.replace('z.D ('*i+z+')'*i,t+str(i))
        block = re.sub(r'algebraMap ℝ F \(z.c.([^)]+)\)',
                       lambda g:g[1].replace('higher ','H').replace(' ',''),block)
        block = block.replace('z.K','k').replace('z.r','ki').replace('z.X','X')
        for term in block.replace('(','').replace(')','').split('+'):
            t = [x.strip() for x in term.split('*')]
            c = Q(t.pop(0)) if t[0][0] in '-0123456789' else Q(1)
            m = [0]*len(SLOTS)
            for x in t:
                z,_,n = x.partition(' ^ ')
                m[SLOTS.index(z)] += int(n or 1)*(2 if z in ['k','ki'] else 1)
            add(a,tuple(m),c)
    return a


def pilot():
    a = {}
    s = (SRC/'Data/RowLiftJetN.lean').read_text()
    for sign,x,m in re.findall(r'Int.(\w+) \(nat_lit (\d+)\), nat_lit (\d+)',s):
        v = list(int(m).to_bytes(39,'little'))
        if any(v[i] for i in range(39) if i not in {*range(19),25,28,29}):
            continue
        assert sign in ('ofNat','negSucc')
        c = Q(int(x) if sign=='ofNat' else -1-int(x),360*4**v[25]*3**v[28])
        v[2] = v[3] = 0
        assert v[29] <= 1
        add(a,tuple(v[:len(SLOTS)]),c)
        if v[29]:
            v[29] = 0
            v[25] += 1
            v[26] += 1
            add(a,tuple(v[:len(SLOTS)]),-c/4)
    return a


def check_source(a):
    """Match the parsed V polynomial with X204, then isolate both corrections
    in the X157 row before its profile specialization."""
    sys.path.insert(0,str(Path('swarm/X204').resolve()))
    from correct import identities, make, extract, source
    from flint import fmpq
    r,rows,_ = identities()
    names = {'k':'K', 'ki':'r', 'P₁':'P1', 'A₁':'A1'}
    terms = {}
    for m,c in a.items():
        v = [0]*len(r.names)
        for i,n in enumerate(m):
            if n:
                var = SLOTS[i]
                if i < 2:
                    assert n%2 == 0
                    n //= 2
                v[r.idx[names.get(var,var)]] = n
        terms[tuple(v)] = fmpq(c.numerator,c.denominator)
    assert r.ctx.from_dict(terms) == rows['N']
    base = make(4)
    u,_,f = base
    _,out = source(4,True,base)
    g = u.g
    ep = g['pp']*(3-2*g['b20'])/4
    first = -12*u.k**4*g['x']*g['j4']/5
    second = -2*u.k**2*(g['x']+2*g['P0'])*ep/5
    assert out['N'] == extract(u,f['N'],7)+first+second


def paired(a,sign):
    """Substitute p=R+Q and T=±J(Q−R) in both exceptional bands, J²=−1."""
    out = {}
    for m,c in a.items():
        if m[0] or degree(m) <= 5:
            continue
        v = list(m)
        factors = [i for i in range(5,19) for _ in range(m[i])]
        v[5:19] = [0]*14
        spin = sum(m[12:19])
        v[19] = spin%2
        for plus in product((False,True),repeat=len(factors)):
            w = v.copy()
            k = spin//2
            for i,left in zip(factors,plus):
                w[(i-5)%7+(5 if left else 12)] += 1
                k += left and i>=12
            add(out,tuple(w),c*sign**spin*(-1)**k)
    assert all(sum(m[5:12]) and sum(m[12:19]) for m in out)
    return out


def top(a):
    return {m:c for m,c in a.items() if not m[1] and degree(m)==7}


def test():
    a,b = corrected(),pilot()
    check_source(a)
    assert max(map(degree,a)) == 7
    assert top(a) == top(b) and top(a)
    print('V terms',len(a),'top terms',len(top(a)))
    print('Top by exponent of K',sorted(Counter(m[0]//2 for m in top(a)).items()))
    print('Top profiles',sorted({SLOTS[i] for m in top(a) for i in range(25,len(m)) if m[i]}))
    for sign in (-1,1):
        p,q = paired(a,sign),paired(b,sign)
        assert top(p) == top(q) and top(p)
        print('Sign',sign,'paired V terms',len(p),'top terms',len(top(p)))
    print('PASS')


if __name__ == '__main__':
    test()
