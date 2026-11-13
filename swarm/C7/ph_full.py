"""Perfectly harmonic functions in R^3: the complete compatibility analysis on the generic branch.

Generic branch: k != 0, beta = (b1, b2) != 0, coefP = (b1^2+b2^2) r + b1 b2 k != 0.  There (ph_elim.py)
p and q are explicit rational functions of z = (k, b1, b2, r), so all frame derivatives e_a(z) are explicit
rational functions of z.  The structure equations then hold iff the following rational functions of z vanish:
  E_p3, E_q3 : e3(p(z)), e3(q(z)) agree with the flatness table,
  E_div      : e1(p) + e2(q) = 0,
  E_gauss    : e2(p) - e1(q) = p^2 + q^2 - k^2,
  comm(f)    : [e_a, e_b] f = c_ab^c e_c f  for f = k, b1, b2, r.
The script factors all numerators and intersects them.

Run: swarm/sw run C7 swarm/C7/ph_full.py
"""
import pickle
import sympy as sp

k, b1, b2, r = sp.symbols("k b1 b2 r")
Z = (k, b1, b2, r)
el = pickle.load(open("swarm/C7/ph_elim.pkl", "rb"))
loc = dict(k=k, b1=b1, b2=b2, r=r)
Pz, Qz = sp.sympify(el["P"], locals=loc), sp.sympify(el["Q"], locals=loc)
N = b1**2 + b2**2
p = sp.together((b1 * Pz - b2 * Qz) / N)
q = sp.together((b2 * Pz + b1 * Qz) / N)
s = (b1**2 - b2**2) / 4
r1 = -(-3*b1**2*b2 + 4*b1**2*p - 8*b1*b2*q - 24*b1*k*r + 3*b2**3 - 4*b2**2*p + 20*b2*k**2 - 32*k**2*p)/(16*k)
r2 = -(3*b1**3 + 4*b1**2*q - 3*b1*b2**2 + 8*b1*b2*p + 20*b1*k**2 - 4*b2**2*q - 24*b2*k*r + 32*k**2*q)/(16*k)
r3 = -(b1**2*r + 2*b1*k*p - b2**2*r + 2*b2*k*q)/(2*k)
D = {k: [-2 * k * q, 2 * k * p, s],
     b1: [s + k**2 + b1**2 + b2 * p, 2 * k * r + b1 * b2 + b2 * q, r * b2 - k * b1],
     b2: [2 * k * r + b1 * b2 - b1 * p, -s + k**2 + b2**2 - b1 * q, k * b2 - r * b1],
     r: [r1, r2, r3]}


def d(expr, i):
    return sum(sp.diff(expr, zz) * D[zz][i] for zz in Z)


def comm(f1, f2, f3):
    return [d(f3, 1) - d(f2, 2) - (r * f1 - k * f2 + b2 * f3),
            d(f1, 2) - d(f3, 0) - (-k * f1 + r * f2 - b1 * f3),
            d(f2, 0) - d(f1, 1) - (-p * f1 - q * f2)]


def numfac(e):
    n = sp.numer(sp.cancel(sp.together(e)))
    return sp.factor_list(n)[1]


if __name__ == "__main__":
    conds = {"E_p3": d(p, 2) - (r1 - p * k + q * r - r * b1 + k * b2),
             "E_q3": d(q, 2) - (r2 - p * r + q * k - r * b2 + k * b1),
             "E_div": d(p, 0) + d(q, 1),
             "E_gauss": d(p, 1) - d(q, 0) - (p**2 + q**2 - k**2)}
    for f in Z:
        for j, e in enumerate(comm(*D[f])):
            conds[f"comm_{f}_{j}"] = e
    out = {}
    for name, e in conds.items():
        fl = numfac(e)
        out[name] = [(str(f), m) for f, m in fl]
        print(name, ":", "0" if not fl and sp.cancel(sp.together(e)) == 0 else
              [(sp.Poly(f, *Z).total_degree(), len(sp.Poly(f, *Z).terms()), m) if sp.Poly(f, *Z).total_degree() > 2
               else (str(f), m) for f, m in fl], flush=True)
    pickle.dump(out, open("swarm/C7/ph_full.pkl", "wb"))
