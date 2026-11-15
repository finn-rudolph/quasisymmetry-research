"""ADM-type split of the normal-form Ricci equations.
   Find: evolution equations for p_cc, m_cc; Codazzi (linear in chi-derivs); Gauss; tau1 (no chi-derivative)."""
import sympy as sp, pickle
from dp import *
d = pickle.load(open('swarm/M20/runs/nf_eqs.pkl', 'rb'))
Ric, ginv, g, Gup = d['Ric'], d['ginv'], d['g'], d['Gup']
p, m, F = P(0,0,0), M(0,0,0), FF(0,0)
pc, mc = P(0,1,0), M(0,1,0)
pcc, mcc = P(0,2,0), M(0,2,0)
num = lambda e: sp.expand(sp.fraction(sp.together(e))[0])
# evolution: solve Ric_tt = 0 and Ric_pt = 0 for p_cc, m_cc
Rtt, Rpt, Rpp = num(Ric[2,2]), num(Ric[0,2]), num(Ric[0,0])
sol = sp.solve([Rtt, Rpt], [pcc, mcc], dict=True)[0]
pcc_s = sp.factor(sol[pcc]); mcc_s = sp.factor(sol[mcc])
print('p_cc: numerator terms', len(sp.Add.make_args(sp.expand(sp.fraction(pcc_s)[0]))), 'den', sp.fraction(pcc_s)[1])
print('m_cc: numerator terms', len(sp.Add.make_args(sp.expand(sp.fraction(mcc_s)[0]))), 'den', sp.fraction(mcc_s)[1])
# third spatial equation after substitution: should contain no second chi-derivatives
Rpp_r = sp.factor(sp.together(Rpp.subs({pcc: sol[pcc], mcc: sol[mcc]})))
Gcc, Gcp, Gct = [num(Gup[1,1]), num(Gup[1,0]), num(Gup[1,2])]
# degree in first chi-derivatives (treat p_c, m_c and their slice derivatives as "strain" variables)
strain = lambda e: sorted([str(s) for s in e.free_symbols if idx(s)[0] in 'pm' and idx(s)[1][1] >= 1])
print('Rpp reduced: strain vars', strain(Rpp_r))
print('Gcc strain vars', strain(Gcc)); print('Gcp strain vars', strain(Gcp)); print('Gct strain vars', strain(Gct))
# tau1: combination of Rpp_r and Gcc (Gauss) free of p_c, m_c ?
A = sp.Poly(num(Rpp_r), pc, mc); Bq = sp.Poly(Gcc, pc, mc)
print('Rpp_r as poly in (p_c, m_c): monomials', A.monoms()); print('Gcc monomials', Bq.monoms())
pickle.dump({'pcc': pcc_s, 'mcc': mcc_s, 'Rpp_r': Rpp_r, 'Gcc': Gcc, 'Gcp': Gcp, 'Gct': Gct}, open('swarm/M20/runs/nf_split.pkl', 'wb'))
