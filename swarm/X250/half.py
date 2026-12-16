"""Half speed in companion 23. A projection check on existing literal tables.

Run with swarm/sw run X250 swarm/X250/half.py from the root.
No evaluation of the shape recurrence. See result.md for the missing step.
"""
from collections import Counter,defaultdict
from fractions import Fraction
from math import comb
import re,sys,traceback
sys.path.insert(0,'lean-pressure/gen')
from quartic_verify_half import b,mon,literal,code


def part(name):
    src=(b.LP / f'QS/Proofs/QuarticRigidityHalf{name.upper()}.lean').read_text()
    src=src.split(f'theorem {name}_check')[0]
    scale=int(re.search(rf'def {name}_N : ℕ := nat_lit (\d+)',src)[1])
    rows=re.findall(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)',src)
    assert len(rows)==src.count('(Int.')>0
    p={int(m):Fraction(int(n) if op=='ofNat' else -1-int(n),scale) for op,n,m in rows}
    assert len(rows)==len(p)
    return p


def project(p,shift=0,floor=4,verbose=True):
    # slot 6 is s=-Dk/omega. K and K^-1 in the code here mean k and k^-1.
    # s^2=2A-k^2-k^-2. The retained degree of k^i s^j is i+j.
    sums=defaultdict(Fraction)
    used=0
    for m,c in p.items():
        m=b.red_code(m)
        k=b.digit(m,0)-b.digit(m,1)
        h=b.digit(m,6)
        if k+h-shift<floor:
            continue
        used+=1
        mu=m-abs(k)*mon(0 if k>0 else 1)-h*mon(6)
        for i in range(h//2+1):
            for j in range(h//2+1-i):
                l=h//2-i-j
                wt=k+2*i-2*j+(h%2)-shift
                if wt>=floor:
                    sums[wt,h%2,mu+l*mon(5)]+=c*(-1)**(i+j)*2**l*comb(h//2,i)*comb(h//2-i,j)
    out={m:x for m,x in sums.items() if x}
    if verbose: print('input',len(p),'retained',used,'support',dict(Counter(m[:2] for m in out)))
    return out


def verify():
    u,v=project(part('pu23')),project(part('pv32'))
    both={m:51840*(v.get(m,0)-u.get(m,0)) for m in set(u)|set(v) if v.get(m,0)!=u.get(m,0)}
    jet=project(literal('JetC52','jetC52'))
    raw=literal('Raw','pC52')
    target={code(m):48*c for m,c in raw.items()}
    assert len(target)==len(raw)
    assert both==jet==project(target,20)
    assert Counter(m[:2] for m in both)=={(4,0):90,(4,1):40,(6,0):6,(6,1):3}
    small=defaultdict(Fraction)
    for (w,h,m),c in both.items():
        if b.digit(m,27):
            continue
        # b11 = 0, b02 = b20
        small[w,h,m+b.digit(m,22)*(mon(32)-mon(22))]+=c
    assert all(w==4 for (w,h,m),c in small.items() if c)
    print('Projected curl matches jet and raw. With b11=0 and b02=b20, degree at most 4.')


if __name__=='__main__':
    try:
        verify()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
