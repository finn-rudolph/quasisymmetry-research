"""Replay GermCellII certificates against the frozen field. Run from any directory via swarm/sw."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

import sympy as sp
from flint import fmpq_mpoly, fmpq_mpoly_ctx

import affine as af
from field_faces import ROOT, b, q, X, L, P, PARAM, cleared, groups

HERE = Path(__file__).resolve().parent
SYMS = (b,q,X,L,P,*PARAM.values())
CTX = fmpq_mpoly_ctx.get(tuple(str(s) for s in SYMS))
TARGET = ROOT / 'lean/QS/Statements/GermCellII.lean'


def poly(s):
    """Parse a Q-polynomial without evaluating Python expressions in the certificate."""
    flint_poly = fmpq_mpoly(s.replace('**','^'),CTX)
    terms = {tuple(map(int,e)):sp.Rational(str(c)) for e,c in flint_poly.to_dict().items()}
    return sp.Poly.from_dict(terms,SYMS,domain=sp.QQ).as_expr()


def equal(x,y):
    return (x-y).expand() == 0


def check_nonzero(value, record, chart, cell):
    result = sp.Rational(record['scalar'])
    assert result != 0
    for item in record['factors']:
        factor = poly(item['factor'])
        if factor == P:
            if chart == 'Z':
                af.verify(cell,af.Q,item['positive_q'],True)
        elif factor != L and factor != PARAM['dl']:
            af.verify(cell,af.vector(factor),item['positive'],True)
        power = item['power']
        assert type(power) is int and power > 0
        result *= factor**power
    assert equal(result,value)


def check_face(row,part,cell,count):
    top = [tuple(k) for k in part['top']]
    assert top and set(top) <= row.keys() and len(set(top)) == len(top)
    for k,comparisons in zip(sorted(row),part['comparisons'],strict=True):
        diff = af.sub(top[0],k)
        if k in top:
            both,opposite = comparisons
            af.verify(cell,diff,both,False)
            af.verify(cell,af.neg(diff),opposite,False)
        else:
            strict, = comparisons
            af.verify(cell,diff,strict,True)
        count['group comparisons'] += 1
    face = sum(row[k] for k in top).subs(af.hull(cell),simultaneous=True)
    saved = poly(part['on_hull'])
    assert equal(face,saved)
    return saved


def verify_leaf(node,cell,chart,rows,count):
    assert node['cell'] == [[list(v),r] for v,r in cell]
    faces = {r:check_face(rows[r],part,cell,count) for r,part in node['faces'].items()}
    assert faces.keys() == node['cofactors'].keys()
    lhs = sum(poly(node['cofactors'][r])*face for r,face in faces.items())
    guard,target = poly(node['guard']),poly(node['target'])
    assert equal(lhs,guard*target)
    check_nonzero(guard,node['guard_nonzero'],chart,cell)
    kind = node['kind']
    hull = af.hull(cell)
    if kind == 'exclude':
        check_nonzero(target,node['target_nonzero'],chart,cell)
    elif kind == 'conclude':
        assert chart == 'Z' and hull[b] == 1 and hull[q] == 0 and equal(target,L**2+1)
    elif kind == 'transfer':
        # The exact chart identities give a smaller c or d when P=+L or -L.
        assert chart == 'Z' and hull[b] == hull[q] and equal(target,L**2-P**2)
    else:
        raise ValueError(f'unknown action {kind}')
    count[kind] += 1
    print(f"  {node['leaf']:27} {kind:9} {sp.factor(target)}")


def walk(node,cell,chart,rows,count):
    if 'empty' in node:
        af.verify(cell,af.ZERO,node['empty'],True)
        count['empty'] += 1
    elif 'split' in node:
        f = tuple(node['split'])
        assert len(f) == 3 and all(type(k) is int for k in f)
        for sign,child in zip((-1,0,1),node['children'],strict=True):
            walk(child,cell+[af.branch(f,sign)],chart,rows,count)
    else:
        verify_leaf(node,cell,chart,rows,count)


def verify_chart(data,chart,rows):
    cell = af.domain(chart)
    assert data['chart'] == chart and data['domain'] == [[list(f),r] for f,r in cell]
    assert data['rows'].keys() == rows.keys()
    for r,row in rows.items():
        for (k,cf), key in zip(data['rows'][r],sorted(row),strict=True):
            assert tuple(k) == key and equal(poly(cf),row[key])
    count = Counter()
    walk(data['tree'],cell,chart,rows,count)
    return count


def main():
    if not __debug__:
        raise RuntimeError('verification requires assertions enabled')
    assert sha256(TARGET.read_bytes()).hexdigest() == 'df932668822deb2830b6aca4207a700c78a570abe43a0e5f4554a0afb0e9065a'
    src = cleared()
    den = {r:d for r,(_,d) in src[1].items()}
    assert den == {'F':{'t':1,'c0':1,'d0':1},'G':{'t':2,'c0':2,'d0':2}}
    print('Frozen GermCellII hash and all seven field components agree. Clearing factors t*c*d and (t*c*d)^2.')
    total = Counter()
    # C and D must both close before a transfer from Z can be used.
    for ch in 'CDZ':
        rows = groups(src,ch)
        data = json.loads((HERE / ('certificate_'+ch+'.json')).read_text())
        print(ch, 'affine groups', {r:len(row) for r,row in rows.items()})
        count = verify_chart(data,ch,rows)
        if ch in 'CD':
            assert count['conclude'] == 0 and count['transfer'] == 0
        total.update(count)
    print('PASS',dict(sorted(total.items())))


if __name__ == '__main__':
    main()
