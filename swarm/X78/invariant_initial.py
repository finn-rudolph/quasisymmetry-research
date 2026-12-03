"""Exact torus initial factors that prevent two proposed global dimension tests."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import sys
from unittest.mock import patch

from flint import nmod_mpoly_ctx
from sympy import sqrt_mod

from qslib import msolve
from fibre_ideal import orbit_ring, recovery, sample
from fibre_laurent import Laurent, LaurentRing

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'X64' / 'lane'))
import r4_mod


def initial(poly, weight):
    least = None
    terms = {}
    for powers, coeff in poly.terms():
        order = sum(a*b for a,b in zip(powers, weight))
        if least is None or order < least:
            least = order
            terms = {}
        if order == least:
            terms[powers] = int(coeff)
    assert least is not None
    return least, poly.context().from_dict(terms)


def torus_gcd(rows):
    result = rows[0]
    for row in rows[1:]:
        result = result.gcd(row)
    units = tuple(map(min,zip(*result.to_dict())))
    result = result // result.context().term(exp_vec=units)
    return result


def positive_derivatives(ring, rows, p, lower):
    i = int(sqrt_mod(-1,p))
    assigned = i, dict(zip(r4_mod.PARAM,lower)), 1
    with patch.object(r4_mod, 'settings', return_value=assigned):
        model = r4_mod.Model(p, delta=1)
    # X64 uses (t,a,c,d,u,v,j) and here e=ij.
    perm = (1,4,5,6,0,2,3)
    def transport(f):
        return ring.from_dict({tuple(e[k] for k in perm): int(v)*pow(i,-e[6],p)%p
                               for e,v in f.terms()})
    dx, _ = model.prolong(model.num0,model.den0)
    first = transport(dx)
    common = first.gcd(rows[0])
    assert len(first//common) == len(rows[0]//common) == 1
    field = [transport(model.field[k])*(i if k==6 else 1) for k in perm]
    derivatives = [sum((f.derivative(k)*v for k,v in enumerate(field)),ring.constant(0)) for f in rows]
    return derivatives,field


def upper_pairs(p, lower):
    ring = LaurentRing(p,'tcd')
    positions = tuple(ring.gens()[4:])
    _, ts, i = orbit_ring(ring,p,int(sqrt_mod(-1,p)),positions,lower,2,6,Laurent.unit_inverse)
    data = recovery(ring,ts,i,positions,lower)
    recovered = {'Xi':(data['Xi'],ring.constant(1)), **data['m'], 'L':data['h4']}
    out = {}
    for name,(num,den) in recovered.items():
        n,d = num.normalized(),den.normalized()
        shift = tuple(map(min,zip(n.shift,d.shift)))
        out[name] = tuple(f.f*ring.mon(tuple(a-b for a,b in zip(f.shift,shift))) for f in (n,d))
    return out


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    lines = raw.decode().splitlines()
    names = lines[0].split(',')
    p = int(lines[1])
    digest = sha256(raw).hexdigest()
    ring = nmod_mpoly_ctx.get(tuple(names[1:]),p)
    rows = []
    for line in lines[2:-1]:
        terms = msolve.parse_polynomial(line.rstrip(','),names)
        assert all(e[0] == 0 for e in terms)
        rows.append(ring.from_dict({e[1:]:v for e,v in terms.items()}))
    assert len(rows)==5
    labels = ['DXi','W12','W21','H22','Psi']
    print('input',digest,'prime',p,'variables',names[1:],flush=True)
    if names[1:] == ['a','u','v','e']:
        assert p==65537 and digest=='7dd6e35f3e6752b259bb3e42f52e8559df6d5c4f4477c6955fd7c2c819ac34d3'
        weight = (-1,-2,-2,-4)
        initials = [initial(row,weight)[1] for row in rows]
    else:
        assert names[1:]==['a','u','v','e','t','c','d'] and p==65521
        assert digest=='7a71bdafe21e7a3d928fc8df4814bd33bbecd3c7acddf036b3c1abcb0ba013bd'
        lower,_=sample(781337)
        weight = (0,-29,-113,-149,7,29,113)
        more,field = positive_derivatives(ring,rows,p,lower)
        rows += more
        labels += ['D'+s for s in labels]
        initials = [initial(row,weight)[1] for row in rows]
        for name,(num,den) in upper_pairs(p,lower).items():
            m,f = initial(num,weight)
            n,_ = initial(den,weight)
            print('upper',name,'orders',m,n,flush=True)
            assert m<n
            initials.append(f)
            labels.append(name)
            if name=='Xi':
                xin=f
                xid=initial(den,weight)[1]
    print('weight',weight,flush=True)
    print('initial terms',list(zip(labels,map(len,initials))),flush=True)
    factor = torus_gcd(initials)
    assert all(not row%factor for row in initials) and len(factor)>1
    assert len({e[:4] for e in factor.to_dict()})>1
    print('common torus factor',factor,flush=True)
    if len(weight)==7:
        principal=[initial(f,weight) for f in field]
        shifts=[v-w for (v,_),w in zip(principal,weight)]
        lowest=min(shifts)
        active={j:f for j,((_,f),q) in enumerate(zip(principal,shifts)) if q==lowest}
        def deriv(f):
            return sum((f.derivative(j)*v for j,v in active.items()),ring.constant(0))
        print('cleared field increments',shifts,'active',list(active),flush=True)
        for j,f in active.items():print('initial field',names[j+1],f,flush=True)
        rate,rem=divmod(deriv(factor),factor)
        print('factor differential quotient',rate,'remainder',rem,flush=True)
        print('Xi numerator quotient',xin//factor,'derivative',deriv(xin//factor),flush=True)
        print('Xi denominator',xid,'derivative',deriv(xid),'rate derivative',deriv(rate),flush=True)
        assert set(active)=={1,3} and not rem and rate and not deriv(rate)
        for v in active.values():
            quotient,remainder=divmod(v,factor)
            assert not remainder and all(e[1]==e[3]==0 for e in quotient.to_dict())
        assert not deriv(xin//factor) and not deriv(xid)
        assert len(factor.derivative(3))==1 and all(e[1]==e[3]==0 for e in factor.derivative(3).to_dict())
        assert max(max(e[1]+e[3] for e in f.to_dict()) for f in initials)<p


if __name__=='__main__':
    main()
