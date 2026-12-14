"""M191: numerical example, separate from the proof. Compare the closed form of the first factor
(QS.AngularDet.firstFactor_firstRow) with X155's own computation `fast` in swarm/X155/check_det.py,
at the six exact local jets of that script (rational arithmetic, python-flint).

`fast` = det [L M_f^3; ...; L M_f^6] with L the first nonzero flux Taylor coefficient of the row (18).
Closed form: -256 B^6 Delta^5 (beta B f^2 S0^2 - J m0^2)^2, where (S0, m0) are the Taylor coefficients of
(Shat, m) at the order where the row first becomes nonzero (homogeneity, firstFactor_firstRow_homog).

usage: swarm/sw run <ID> swarm/M191/gen/crosscheck_det.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "X155"))
import check_det as X  # noqa: E402  (module import runs no test)
from flint import fmpq_mat  # noqa: E402

def fast_and_closed(a, b, l, rho, A, fast_order=0):
    T = lambda f: f.dt()/a
    c = -l; B = -1/(rho*rho); Ip = l/rho; L = A/b; omega = A*Ip
    k = -a.dx()/(a*l); t = T(rho)/rho; z = rho.dx()/(rho*l); q = T(l)/l; g = T(b)/b
    eta = L*omega; St = q - t + eta*q/(1 + eta); m = omega.dx() - l*k*omega
    f = c*(1 + eta); beta = k - eta*z; chi = (eta*t - g)/b; J0 = beta*f/c
    ld = -4*(f*B*St*beta + m*A*chi*B); lu = -4*(f*B*St*A*chi + m*J0)
    Lrow = fmpq_mat([[0, ld.scalar(fast_order)[0], lu.scalar(fast_order)[0], 0]])
    Mf = fmpq_mat([[0, beta.at0(), (A*chi).at0(), 0], [0, 0, 0, 1],
                   [B.at0(), 0, 0, 0], [0, (A*chi*B).at0(), J0.at0(), 0]])
    fast = fmpq_mat([(Lrow*Mf**i).tolist()[0] for i in (3, 4, 5, 6)]).det()
    b0, a0, B0, J00, f0 = beta.at0(), (A*chi).at0(), B.at0(), J0.at0(), f.at0()
    S0, m0 = St.scalar(fast_order)[0], m.scalar(fast_order)[0]
    Delta = b0*J00 - a0**2*B0
    closed = -256*B0**6*Delta**5*(b0*B0*f0**2*S0**2 - J00*m0**2)**2
    return fast, closed, (b0*J00 > 0, B0 < 0, f0 != 0, Delta > 0)

ok = True
for case in [("ordinary", 0, 0, 0, -1), ("ordinary", 0, 3, 2, -1), ("ordinary", 0, 0, -1, -3),
             ("ordinary", 1, -2, 1, 0), ("shear", 0, 0, 0, -1), ("ratio", 0, 1, 0, 2)]:
    jets = X.geometry(*case)
    i = int(case[0] == "shear")
    fast, closed, signs = fast_and_closed(*jets, fast_order=i)
    print(case, "flux order", i, "fast", fast, "closed form equal:", fast == closed,
          "beta J>0, B<0, f!=0, Delta>0:", signs)
    ok &= fast == closed and fast != 0
print("all closed-form cross-checks passed" if ok else "MISMATCH")
sys.exit(0 if ok else 1)
