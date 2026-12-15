"""Proofs transporting the pressure jets to X151's Laurent basis.
Run swarm/sw run X209 lean-pressure/gen/quartic_basis.py.
"""
from quartic_conic import Curve, mon, b, define
from quartic_pivots import Rows, mul, add, minus, scale


def code(m):
    ds = [b.digit(m,i) for i in range(13)]
    assert not any(ds[9:])
    return (m - m%256**13 + 2*ds[5] + ds[6] + ds[1]*256**2 + ds[4]*256**3 +
            ds[0]*256**5 + ds[6]*256**6 + ds[7]*256**7 + ds[8]*256**8 +
            ds[3]*256**9 + ds[2]*256**12)


def certificate(p,j,L):
    face = {2:1,mon(1,1):1,mon(5):-2,mon(6,6):1}
    diff = b.pred(minus(mul({20:1},j),scale({code(m):v for m,v in p.items()},L)))
    q = {}
    while diff:
        step = {m-mon(6,6):v for m,v in diff.items() if b.digit(m,6)>=2}
        assert step, (len(diff),list(diff.items())[:3])
        diff = b.pred(minus(diff,mul(step,face)))
        q = add(q,step)
    return q


def basis(c,r,names):
    out = []
    for name in names:
        L,j = c.jets[name]
        p = r.polys[name]
        q = certificate(p,j,L)
        print(c.ns,name,L,len(j),len(p),len(q))
        out.append(define('quot'+name,q))
        out.append(f'''theorem transfer{name} : transfer Raw{c.ns}.p{name} jet{name} quot{name} {L} = true := by
  decide +kernel
''')
    c.emit('Basis',out,f'''public import QS.Proofs.QuarticRigidityRecode
public import QS.Proofs.QuarticRigidity{c.ns}Raw''')


if __name__ == '__main__':
    for a in (1,2):
        c = Curve(a)
        c.fourth(*c.small())
        r = Rows(a)
        r.prepare()
        basis(c,r,c.jets)
