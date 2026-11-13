"""Perfectly harmonic functions in R^3, case A of ph_cases.py: F4 = 0 with b1^2 != b2^2.
A solution with F4(z) = 0 on an open set also has e_a(F4) = 0.  Intersect F4 = 0 with G13, G14, G15a, G15b and
the numerators of e_a(F4) via resultants in r (k = 1 by homogeneity).
Run: swarm/sw run C7 swarm/C7/ph_caseA.py
"""
import pickle
import sympy as sp
import ph_full as pf
from ph_full import k, b1, b2, r, Z, d

loc = dict(k=k, b1=b1, b2=b2, r=r)
full = pickle.load(open("swarm/C7/ph_full.pkl", "rb"))


def big(name, deg):
    for fs, m in full[name]:
        f = sp.sympify(fs, locals=loc)
        if sp.Poly(f, *Z).total_degree() == deg:
            return f
    raise KeyError((name, deg))


if __name__ == "__main__":
    F4 = big("E_p3", 4)
    G = dict(G13=big("E_div", 13), G14=big("comm_r_2", 14), G15a=big("comm_r_0", 15), G15b=big("comm_r_1", 15))
    for a in range(3):
        e = sp.numer(sp.cancel(sp.together(d(F4, a))))
        fl = sp.factor_list(e)[1]
        print(f"e{a + 1}(F4) numerator factors:", [(str(f) if len(str(f)) < 60 else f"<deg {sp.Poly(f, *Z).total_degree()}>", m)
                                                 for f, m in fl], flush=True)
        # keep only the large factors (b1^2-b2^2, r, k, b1, b2 are handled by hand)
        for f, m in fl:
            if sp.Poly(f, *Z).total_degree() > 2:
                G[f"e{a + 1}F4_deg{sp.Poly(f, *Z).total_degree()}"] = f
    F41 = F4.subs(k, 1)
    res = {}
    for nm, g in G.items():
        R = sp.resultant(F41, g.subs(k, 1), r)
        fl = sp.factor_list(R, b1, b2)[1]
        res[nm] = fl
        print(f"Res_r(F4, {nm}):", [(str(f) if len(str(f)) < 100 else f"<deg {sp.Poly(f, b1, b2).total_degree()}, "
                                    f"{len(sp.Poly(f, b1, b2).terms())} terms>", m) for f, m in fl], flush=True)
    common = None
    for nm, fl in res.items():
        sset = {f for f, m in fl}
        common = sset if common is None else common & sset
    print("factors common to all resultants:")
    for f in common:
        print("   ", f)
    pickle.dump({nm: [(str(f), m) for f, m in fl] for nm, fl in res.items()}, open("swarm/C7/ph_caseA.pkl", "wb"))
