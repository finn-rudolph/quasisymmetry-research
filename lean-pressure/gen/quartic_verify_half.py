"""Exact internal check of the two half-speed entries and the conic remainder.

Use the operations of HalfDirect without intermediate Laurent reductions
after the verified ar and wi tables. Compare with the literal coefficients
in the Lean files. The lower stages use the same producer as quartic_last.py.
No files written. This is a consistency check, not a Lean proof.
"""
import re
from quartic_last import Curve, fifth, b, mon
from quartic_basis import code


class ReadOnly(Curve):
    def emit(self, name, out, extra=''):
        pass


def literal(module, name):
    path = b.LP / f'QS/Proofs/QuarticRigidityHalf{module}.lean'
    text = path.read_text().split(f'def {name}_0 : CPoly :=')[1].split(f'def {name} : CPoly :=')[0]
    rows = re.findall(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)', text)
    assert len(rows) == text.count('(Int.') > 0
    p = {int(m): (int(n) if op == 'ofNat' else -1-int(n)) for op,n,m in rows}
    assert len(rows) == len(p)
    return p


def remainder():
    p = literal('Raw','pC52')
    q = literal('QuotC52','quotC52')
    jet = literal('JetC52','jetC52')
    face = {2:1, mon(1,1):1, mon(5):-2, mon(6,6):1}
    shift = {code(m): 48*n for m,n in p.items()}
    assert len(shift) == len(p)
    residual = b.padd(b.pmul(face,q), b.padd(shift,b.pmul({20:-1},jet)))
    assert not b.pred(residual)
    print('Conic terms', len(p), 'quotient', len(q), 'jet', len(jet), 'residual zero', flush=True)


def compare(entry, value):
    path = b.LP / f'QS/Proofs/QuarticRigidityHalf{entry.upper()}.lean'
    src = path.read_text().split(f'theorem {entry}_check')[0]
    scale = int(re.search(rf'def {entry}_N : ℕ := nat_lit (\d+)', src)[1])
    assert scale > 0 and value[0] > 0
    assert src.count('List.flatten') == 1
    rows = re.findall(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)', src)
    assert len(rows) == src.count('(Int.') > 0
    target = {int(m): (int(n) if op == 'ofNat' else -1-int(n)) for op,n,m in rows}
    assert len(rows) == len(target)
    raw = value[1][0,0]
    diff = b.padd(b.pscale(raw, scale), b.pscale(target, -value[0]))
    assert not b.pred(diff)
    print(entry, 'raw terms', len(raw), 'target terms', len(target), 'residual zero', flush=True)


def main():
    remainder()
    c = ReadOnly(2)
    x,pu,pv = c.fourth(*c.small())
    I = fifth(2)
    e = b.hcO(5,b.addO(b.shiftUO(pu),b.shiftVO(pv)))
    y = (x[0],x[1],b.subO(x[2],b.mulO(b.B,b.cstO(5,b.const(1)),e)))
    ar,wi = b.XlO(5,I,y),b.WO(5,I,y)
    # The symbolic expressions in HalfDirect use mulO and DO.
    mulR,DR = b.mulR,b.DR
    try:
        b.mulR,b.DR = b.mulO,b.DO
        lon = b.subO(b.dotO(5,wi,ar),b.mulO(5,I.density,I.longitudinal))
        z = (b.addO(y[0],b.mulO(b.B,I.k2i,b.hcO(5,lon))),y[1],y[2])
        jac = b.subO(b.detO(4,b.XuO(z),b.XvO(z),ar),I.density)
        bf = (z[0],b.subO(z[1],b.mulO(b.B,I.k,b.intVO(120,b.hcO(4,jac)))),z[2])
        w = b.WO(5,I,bf)
        compare('pu23',b.coeffO(2,3,b.PuOf(5,I,w,bf)))
        compare('pv32',b.coeffO(3,2,b.PvOf(5,I,w,bf)))
    finally:
        b.mulR,b.DR = mulR,DR
    print('Both comparisons passed')


if __name__ == '__main__':
    main()
