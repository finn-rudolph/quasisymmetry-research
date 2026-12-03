"""Cylindrical strain Taylor matrix for polynomial magnetic data.

Run from the repository root under swarm/sw run X79. Ordinary coefficients,
x=R-Rc, y=z-zc, w=phi, in the order (A,Z,eta) with v_phi=R eta.
All field coefficients here are exact polynomials in the shape parameter.
"""
from collections import defaultdict
from flint import fmpq_poly as QP

T = QP([0, 1])


def poly(terms):
    return {m: QP(v) for m, v in terms.items() if v}


def times(a, b):
    out = defaultdict(QP)
    for (i, j), v in a.items():
        for (k, l), u in b.items():
            out[i+k, j+l] += v * u
    return dict(out)


def plus(a, b):
    out = defaultdict(QP, a)
    for m, v in b.items():
        out[m] += v
    return dict(out)


def scale(a, factor):
    return {m: factor * v for m, v in a.items()}


def solovev(rc=1, zc=0, toroidal=1):
    R = poly({(0, 0):rc, (1, 0):1})
    z = poly({(0, 0):zc, (0, 1):1})
    R2, z2 = times(R, R), times(z, z)
    R2m = plus(R2, poly({(0, 0):-1}))
    # q=psi_R, r=psi_z.  No division by the pressure derivative.
    q = times(R, plus(scale(R2m, 4), scale(z2, 2*T)))
    r = scale(times(R2, z), 2*T)
    return R, r, q, poly({(0, 0):toroidal})


def mons(degree):
    return [(i,j,n-i-j) for n in range(degree+1)
            for i in range(n+1) for j in range(n-i+1)]


def matrix(data, n=8):
    R, r, q, I = data
    R2 = times(R, R)
    Rq, Rr, R2I = times(R,q), times(R,r), times(R2,I)
    one = poly({(0,0):1})
    # (field, derivative direction or None, multiplier).
    A, Z, eta = 0, 1, 2
    x, y, w = 0, 1, 2
    equations = [
        [(A,x,R), (A,None,one), (eta,w,R), (Z,y,R)],
        [(A,x,scale(Rr,2)), (eta,x,R2I), (A,w,I),
         (A,y,scale(Rq,-1)), (Z,x,scale(Rq,-1))],
        [(eta,x,times(r,R2)), (A,w,r), (A,None,scale(I,2)),
         (eta,w,scale(times(I,R),2)), (eta,y,scale(times(q,R2),-1)),
         (Z,w,scale(q,-1))],
        [(A,y,Rr), (Z,x,Rr), (eta,y,R2I), (Z,w,I), (Z,y,scale(Rq,-2))]]
    cols, targets = mons(n), mons(n-1)
    rid = {m:i for i,m in enumerate(targets)}
    rows = [defaultdict(QP) for _ in range(4*len(targets))]
    for eq, terms in enumerate(equations):
        for field, derivative, coeff in terms:
            for j, m in enumerate(cols):
                source = list(m)
                factor = 1
                if derivative is not None:
                    factor = source[derivative]
                    if not factor:
                        continue
                    source[derivative] -= 1
                for (a,b), v in coeff.items():
                    k = rid.get((source[0]+a,source[1]+b,source[2]))
                    if k is not None and v:
                        rows[eq*len(targets)+k][field*len(cols)+j] += factor*v
    return [{j:v for j,v in row.items() if v} for row in rows], 3*len(cols)
