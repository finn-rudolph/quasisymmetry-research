# Last updated 2026-11-27 14:57 by X51
"""Probe the transverse Jacobian and quadratic term of the integral A pole chart."""
import argparse
from flint import fmpz_mod_ctx, nmod_mat
from a_residue import DROP, Laurent, CORE, P, footprints

NORMAL = ("e3_2", "e3_3", "e4_4", "Z")


def face():
    qr, raw, (p0, p1, amp, kap, *ec9) = footprints()
    q = Laurent((*CORE, "Z"))
    Z = q.v["Z"]

    def trans(f):
        return q.ctx.from_dict({e+(0,):c for e,c in f.to_dict().items()})

    eqs = {label: trans(c0)+Z*trans(c11-u*p1)
           for label,c0,c10,c11,u,rem in raw if label != "H"}
    p = eqs.pop(DROP)/12
    h, s = q.v["ph"], q.v["ps"]
    eqs["F4"] += (24*h+240*s)*p
    cH1 = next(c10 for label,c0,c10,*tail in raw if label == "H")
    eqs["gT-UP5"] = Z*trans(cH1) + (2240*3600*h*s/900)*trans(kap)*p
    eqs["P5"] = trans(p0)
    eqs["amp"] = trans(amp)-Z
    eqs.update({f"EC9_{i}":trans(f) for i,f in enumerate(ec9)})
    return q, {k:q.norm(f) for k,f in eqs.items() if f}


def probe(q, rows, h, s, b, e42):
    k = fmpz_mod_ctx(P)
    args = (h,s,pow(h,-1,P),pow(s,-1,P),b,(-h*h*s)%P,0,e42,h**3*s%P,0)
    names = list(rows)
    idx = [q.names.index(n) for n in NORMAL]

    def modeval(f):
        total = k(0)
        for e, c in f.to_dict().items():
            term = k(int(c.p))/k(int(c.q))
            for a,d in zip(args,e):
                if d:
                    term *= k(a)**d
            total += term
        return int(total)

    assert all(not modeval(f) for f in rows.values())
    D = [[modeval(f.derivative(j)) for j in idx] for f in rows.values()]
    J = nmod_mat(D,P)
    rank = J.rank()
    print("point", (h,s,b,e42), "relative rank", rank, "normals", NORMAL)
    if rank != len(idx)-1:
        return
    K, dim = J.nullspace()
    assert dim == 1
    u = [int(K[i,0]) for i in range(len(idx))]
    t = []
    for f in rows.values():
        d2 = sum(u[i]*u[j]*modeval(f.derivative(a).derivative(b))
                 for i,a in enumerate(idx) for j,b in enumerate(idx))
        t.append(d2*pow(2,-1,P)%P)
    rank2 = nmod_mat([d+[a] for d,a in zip(D,t)],P).rank()
    print("tangent", u, "augmented quadratic rank", rank2)
    print("nonzero quadratic entries", [n for n,a in zip(names,t) if a])


if __name__ == "__main__":
    q, rows = face()
    for point in [(3,7,11,17),(1,2,3,4),(17,11,1,23)]:
        probe(q, rows, *point)
