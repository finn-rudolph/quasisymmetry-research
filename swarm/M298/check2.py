"""M298 check 2 (exact). Reuses the rows of rows_r.py (imported: it re-derives them).

  D1  m_W (the weight-zero U-row of the scaled W transport) has no h entry, and every U entry
      vanishes at A = 0 (it is A times a smooth row): at zero pairing the slow (W,R) system is
      dW = R + O(A) + O(1/Lambda), dR = O(A).
  D2  The leading 6x6 matrix of rows C_0..C_5 on (y,d,u,e,s,w) (h, rh moved to the right as
      sources) has determinant  -/+ det(F) * J^2 I' G,  F = rows L_f M_f^i (i=1..4) on (y,d,u,e),
      G = (T F_* + A m F_*^2)/I'.  Checked as an identity of rational functions at random rational
      points (exact arithmetic), for general A and at A = 0. Also det F = +/- B0 q(L_f) q(L_f N2)
      (E1b Steps 3-4), q(r) = J r_d^2 - B0 beta r_u^2.
  D3  The same 6x6 with the h column instead of the w column has determinant -/+ det(F) J^2 I'
      (E1b: the s and h pivots); the ratio of D2 to D3 is G (E1b Step 11).
Run: swarm/sw run M298 swarm/M298/check2.py
"""
import random
import sys
import os
import time
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rows_r as R  # noqa: E402  (runs C1-C6 first)

T0 = time.time()
y, d, u, e, s, h, w, rh = R.y, R.d, R.u, R.e, R.s, R.h, R.w, R.rh
A, M0, M1 = R.A, R.M0, R.M1

# D1
mW = M0[w]
assert sp.expand(mW.coeff(h)) == 0, "m_W has an h entry"
for var in (y, d, u, e, s):
    cf = sp.expand(mW.coeff(var))
    assert sp.cancel(cf.subs(A, 0)) == 0, ("m_W entry not O(A)", var, cf.subs(A, 0))
print("ok D1: m_W has no h entry; its U entries vanish at A = 0")

# D2, D3
lead, row1 = R.lead, R.row1
rows = [lead, row1]
for _ in range(4):
    rows.append(sp.expand(rows[-1].xreplace(M1)))
fastv = [y, d, u, e]
mat_w = sp.Matrix([[sp.expand(r).coeff(v) for v in fastv+[s, w]] for r in rows])
mat_h = sp.Matrix([[sp.expand(r).coeff(v) for v in fastv+[s, h]] for r in rows])
Fm = sp.Matrix([[sp.expand(r).coeff(v) for v in fastv] for r in rows[2:]])
syms = sorted(set().union(*[x.free_symbols for x in list(mat_w)+list(mat_h)])
              | R.G.free_symbols, key=lambda z: z.name)
print("free symbols:", len(syms))
J, Ip, G, H, B0, beta = R.J, R.Ip, R.G, R.H, R.B0, R.beta
Lf = [sp.expand(row1).coeff(d), sp.expand(row1).coeff(u)]   # L_f restricted to (d, u)
N2 = sp.Matrix([[A*R.chi*B0, J], [B0*beta, A*R.chi*B0]])


def q(rd, ru):
    return J*rd**2-B0*beta*ru**2


rnd = random.Random(298)
for trial in range(6):
    vals = {z: sp.Rational(rnd.randint(1, 97), rnd.randint(1, 31)) for z in syms}
    if trial >= 3:
        vals[A] = sp.Integer(0)
    sub = lambda ex: sp.nsimplify(ex.xreplace(vals)) if False else ex.xreplace(vals)
    dw = mat_w.xreplace(vals).det()
    dh = mat_h.xreplace(vals).det()
    dF = Fm.xreplace(vals).det()
    Gv, Jv, Ipv = sub(G), sub(J), sub(Ip)
    target_h = dF*Jv**2*Ipv
    assert dF != 0
    assert sp.simplify(dh-target_h) == 0 or sp.simplify(dh+target_h) == 0, ("D3", dh, target_h)
    assert sp.simplify(dw-dh*Gv) == 0, ("D2 ratio", dw, dh*Gv)
    lfd, lfu = sub(Lf[0]), sub(Lf[1])
    rp = sp.Matrix([[lfd, lfu]])*N2.xreplace(vals)
    qq = sub(B0)*q(lfd, lfu).xreplace(vals)*q(rp[0], rp[1]).xreplace(vals)
    assert sp.simplify(dF-qq) == 0 or sp.simplify(dF+qq) == 0, ("det F", dF, qq)
    print(f"ok D2/D3/detF at random point {trial} (A={'0' if trial>=3 else 'random'})"
          f" ({time.time()-T0:.0f}s)")
print(f"ALL CHECK2 PASSED ({time.time()-T0:.0f}s)")
