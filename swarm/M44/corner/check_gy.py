"""M44 corner: consistency of the two forms of the order-5 relation at random rational points:
R (ord5.pkl; variables f-jets, A1, C1, ...) and Rt (gy.pkl; variables g, g1, g2, y, mu, kappa, ...).
Expected: R = c * Rt / (g^7 g2^2) with one rational constant c (hand derivation: R = Rt_full / (g^3 g2^2))."""
import sympy as sp, pickle, random
random.seed(5)
d5 = pickle.load(open('ord5.pkl', 'rb')); d3 = pickle.load(open('ord3.pkl', 'rb')); dg = pickle.load(open('gy.pkl', 'rb'))
Rn, Rd, V2 = sp.sympify(d5['Rn']), sp.sympify(d5['Rd']), sp.sympify(d3['V2'])
Rt = sp.sympify(dg['Rt'])
S = lambda e: {str(x): x for x in e.free_symbols}
s5, s3, sg = S(Rn) | S(Rd), S(V2), S(Rt)
rq = lambda: sp.Rational(random.randint(1, 9), random.randint(1, 9)) * random.choice([1, -1])
ratios = []
for trial in range(3):
    f0, f1, f2, f3 = abs(rq()), rq(), rq(), rq()
    a1, c1, P1, a2, c2, P2 = [rq() for _ in range(6)]
    s2 = sp.sqrt(2)
    val5 = {'f': f0, 'f_1': f1, 'f_2': f2, 'f_3': f3, 'A1': a1 / s2, 'C1': c1 / s2, 'P1': P1, 'A2': a2 / s2, 'C2': c2 / s2, 'P2': P2}
    R = sp.nsimplify(sp.simplify((Rn / Rd).subs({s5[k]: v for k, v in val5.items() if k in s5})))
    v2 = sp.nsimplify(sp.simplify(V2.subs({s3[k]: v for k, v in val5.items() if k in s3})))
    g = 1 / f0; g1 = -f1 / f0 ** 2; g2 = -f2 / f0 ** 2 + 2 * f1 ** 2 / f0 ** 3
    y = v2 * g
    kap = a1 / 8 + sp.Rational(3, 16) * c1; mu = (2 * a1 + 2 * kap) / 3
    valg = {'g': g, 'g1': g1, 'g2': g2, 'y': y, 'P1': P1, 'mu': mu, 'kappa': kap, 'a2': a2, 'c2': c2, 'P2': P2}
    Rtv = Rt.subs({sg[k]: v for k, v in valg.items() if k in sg})
    ratios.append(sp.nsimplify(R * g ** 7 * g2 ** 2 / Rtv))
    print('trial', trial, ': R =', R, '  R g^7 g2^2 / Rt =', ratios[-1])
print('constant ratio:', len(set(ratios)) == 1)
