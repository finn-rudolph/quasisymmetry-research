"""Perfectly harmonic functions in R^3: common zeros of the compatibility conditions of ph_full.py (generic branch).
k = 1 by homogeneity.  E_p3 = b1 F4 G9 and E_q3 = b2 F4 G9, so F4 G9 = 0:
  case A: F4 = 0;   case B: G9 = 0 (then also G11 = 0 from E_gauss if F4 != 0).
Remaining conditions: (b1^2-b2^2) G13, G15a, G15b, (b1^2-b2^2) G14.
Run: swarm/sw run C7 swarm/C7/ph_cases.py
"""
import pickle
import sympy as sp

k, b1, b2, r, b = sp.symbols("k b1 b2 r b")
loc = dict(k=k, b1=b1, b2=b2, r=r)
full = pickle.load(open("swarm/C7/ph_full.pkl", "rb"))


def big(name, deg):
    for fs, m in full[name]:
        f = sp.sympify(fs, locals=loc)
        if sp.Poly(f, k, b1, b2, r).total_degree() == deg:
            return f.subs(k, 1)
    raise KeyError((name, deg))


F4 = big("E_p3", 4)
G9 = big("E_p3", 9)
G11 = big("E_gauss", 11)
G13 = big("E_div", 13)
G15a = big("comm_r_0", 15)
G15b = big("comm_r_1", 15)
G14 = big("comm_r_2", 14)
coefP = (b1**2 + b2**2) * r + b1 * b2


def show(tag, e, vars_):
    fl = sp.factor_list(e, *vars_)
    print(tag, ":", fl[0], [(str(f) if len(str(f)) < 120 else f"<deg {sp.Poly(f, *vars_).total_degree()}>", m) for f, m in fl[1]],
          flush=True)


if __name__ == "__main__":
    print("F4 =", F4)
    for sg in (1, -1):
        print(f"=== sub-case b1 = {sg:+d} * b2 = b")
        sub = {b1: b, b2: sg * b}
        for nm, g in (("F4", F4), ("G9", G9), ("G11", G11), ("G15a", G15a), ("G15b", G15b), ("coefP", coefP)):
            show("  " + nm, g.subs(sub), (b, r))
    print("=== case A, b1^2 != b2^2: F4 = G13 = G14 = G15a = G15b = 0")
    RA = [sp.resultant(F4, g, r) for g in (G13, G14, G15a, G15b)]
    for nm, e in zip(("Res_r(F4,G13)", "Res_r(F4,G14)", "Res_r(F4,G15a)", "Res_r(F4,G15b)"), RA):
        show("  " + nm, e, (b1, b2))
    pickle.dump([str(e) for e in RA], open("swarm/C7/ph_caseA.pkl", "wb"))
    print("=== case B, b1^2 != b2^2: G9 = G11 = G13 = G14 = G15a = G15b = 0")
    RB = [sp.resultant(G9, g, r) for g in (G11, G13)]
    for nm, e in zip(("Res_r(G9,G11)", "Res_r(G9,G13)"), RB):
        show("  " + nm, e, (b1, b2))
    pickle.dump([str(e) for e in RB], open("swarm/C7/ph_caseB.pkl", "wb"))
