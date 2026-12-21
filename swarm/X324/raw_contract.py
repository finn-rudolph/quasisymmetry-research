"""Generate the raw tests and the K^-10 support check from shape d 4 only.
swarm/sw run X324 -u swarm/X324/raw_contract.py

All products are in the orthonormal frame. Do not retain a fifth shape.
"""
from collections import defaultdict, Counter
from math import lcm,prod
import traceback
import sys

import adjoint as ad
from brief import lean_rows as r
from brief.lean_rows import A, b, k, ki, om, g, ZERO, ONE, IX, normal, Q
from emit_values import raw_lean,pack
from factors import collect,replace_input,UPPER,Data

TO_LEAN = {g0:(h,c) for h,(g0,c) in ad.CONVERSION.items()}


def forward_bounds(a,keys):
    """Propagate a lower bound in k for every input and internal component.
    No cancellation used, including within a derivative. Empty means zero.
    """
    bounds = defaultdict(dict)
    for h,i,j,e in keys:
        h0 = TO_LEAN[h][0]
        bounds[h0][i] = min(bounds[h0].get(i,2*j),2*j)
    for h in reversed(ad.LEVELS):
        for i in range(ad.DIM[h]+1):
            lows = [bounds[g0][j]+p-2*int(der)
                    for g0,j,fac,der in ad.edges(a,h,i) if j in bounds[g0]
                    for p,e,c in fac]
            if lows:
                bounds[h][i] = min(lows)
                assert bounds[h][i]%2==(h in 'uvNL')
    return bounds


def tails(a,keys,verbose):
    bounds = forward_bounds(a,keys)
    if verbose:
        print('  lower k bounds on raw products (no cancellations)')
        for h in ad.NAMES+ad.LEVELS[::-1]:
            print('   ',h,*(bounds[h].get(i,'-') for i in range(ad.DIM[h]+1)))
    checks = {}
    for h,i in [('Q',0),('c',2),('c',3)]:
        for j in range(bounds[h][i]//2,-10):
            for e in range(2):
                out = (h,i,j,e)
                w = ad.as_metric(ad.pull(a,[(*out,ONE if h=='Q' else ONE/6)]))
                kin = keys & w.keys()
                if kin:
                    checks[out] = {key:w[key] for key in kin}
                if verbose:
                    print('   tail',out,'inputs',len(kin))
    return checks


def totals(items, selected, verbose=True):
    """Retain the complete sum of signed products at each selected slot."""
    coeffs = {}
    stats = Counter()
    facs = {}
    weighted = set()
    for key in sorted(selected):
        if key not in items:
            continue
        z = ZERO
        for c,xs in items[key]:
            q = c
            for n,x in xs:
                facs[n] = x
                q *= x
            z += q
            stats['term products'] += prod(len(x) for n,x in xs)
            stats['summands'] += 1
        val = normal(z)
        if val:
            coeffs[key] = val
    stats['slots'] = len(selected & items.keys())
    stats['nonzero slots'] = len(coeffs)
    stats['slot terms'] = sum(map(len,coeffs.values()))
    stats['factors'] = len(facs)
    stats['factor terms'] = sum(map(len,facs.values()))
    if verbose:
        print('  '+', '.join(f'{v} {s}' for s,v in stats.items()))
    return coeffs


def data(a):
    p = r.Lean(a,c03=False)
    X = p.leading()
    for i in range(2,5):
        X = p.advance(i,X)
    return p,X


def inputs(p,X):
    return collect(p,X,None,metric=False,pruned=False)


def weight_data(a):
    return {name:ad.as_metric(ad.weights(name)) for name in ('HL' if a==1 else 'B')}


def audit(a,expected):
    p,X = data(a)
    items,counts = inputs(p,X)
    w = weight_data(a)
    print('Type',a,'lower product supports',len(items),counts)
    tails0 = tails(a,items.keys(),True)
    targets = w|tails0
    selected = set().union(*(t.keys() for t in targets.values()))
    print('  needed slots (incl. tail)',len(selected))
    vals = totals(items,selected)
    for name,wt in targets.items():
        z = ad.contract(wt,vals)
        assert z == expected.get(name,ZERO), name
        print(' ',name,'terms',len(z),'live input slots',len(vals.keys()&wt.keys()))
    # Check upper-input erasure before projection and identify any changes
    # to weighted slots. Recompute the slots after removing those inputs.
    sol = {n:ZERO for n in UPPER}
    replace_input(p,sol)
    items0,counts0 = inputs(p,X)
    assert items0.keys() <= items.keys()
    vals0 = totals(items0,selected,False)
    for name,wt in targets.items():
        z = ad.contract(wt,vals0)
        assert z==expected.get(name,ZERO)
        deltas = {key:vals.get(key,ZERO)-vals0.get(key,ZERO) for key in wt}
        deltas = {k:v for k,v in deltas.items() if v}
        if deltas:
            print(' ',name,'upper inputs cancel between slots:',sorted(deltas))
    source = {key:[(c,xs) for c,xs in rows if len(xs)==1 and xs[0][0].split('[')[0] in
                   ('qSB3','SG5','S4','RSB4','SJ4')] for key,rows in items0.items()}
    y = totals(source,selected,False)
    for name,wt in w.items():
        z = ad.contract(wt,y)
        print(' ',name,'pure source terms',len(z),z if len(z)<3 else '')
        if name=='B':
            assert z==-4*om**2*g['V']/5


if __name__ == '__main__':
    try:
        if not __debug__: raise RuntimeError('Assertions required')
        expected=raw_lean()
        for a in (1,2): audit(a,expected)
        print('PASS. Shape d 4 suffices for K^-10 and all three raw polynomials.')
    except Exception:
        traceback.print_exc()
        sys.exit(3)
