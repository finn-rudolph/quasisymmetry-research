"""Structured form of the normal-form equations: Einstein constraints (no d_chi^2) and evolution equations."""
import sympy as sp, pickle
from dp import *
d = pickle.load(open('swarm/M20/runs/nf_ricci.pkl', 'rb'))
Ric = d['Ric'].applyfunc(tojet); ginv = d['ginv'].applyfunc(tojet); g = d['g'].applyfunc(tojet)
p, m, F = P(0,0,0), M(0,0,0), FF(0,0)
R = sp.together(sum(ginv[i, j]*Ric[i, j] for i in range(3) for j in range(3)))
Gup = (ginv*Ric*ginv - R*ginv/2).applyfunc(lambda e: sp.factor(sp.together(e)))   # Einstein tensor, upper indices
sec = [P(0,2,0), M(0,2,0)]
out = {}
for name, e in [('Gcc', Gup[1,1]), ('Gcp', Gup[1,0]), ('Gct', Gup[1,2])]:
    num, den = sp.fraction(sp.together(e))
    num = sp.expand(num)
    print(name, 'terms', len(sp.Add.make_args(num)), 'den', sp.factor(den), 'has chi-chi:', [s for s in sec if num.has(s)],
          'max chi order', max(idx(s)[1][1] for s in num.free_symbols if idx(s)[0] != 'F'))
    out[name] = sp.factor(num)
# evolution: Ric_psipsi, Ric_psit, Ric_tt (lower, slice components)
for name, e in [('Rpp', Ric[0,0]), ('Rpt', Ric[0,2]), ('Rtt', Ric[2,2])]:
    num, den = sp.fraction(sp.together(e))
    num = sp.expand(num)
    co = [sp.factor(num.coeff(s)) for s in sec]
    print(name, 'terms', len(sp.Add.make_args(num)), 'den', sp.factor(den), 'coeffs of p_cc, m_cc:', co)
    out[name] = num
pickle.dump({'Ric': Ric, 'ginv': ginv, 'g': g, 'Gup': Gup, 'eqs': out}, open('swarm/M20/runs/nf_eqs.pkl', 'wb'))
print('Gcc =', out['Gcc'])
print('Gcp =', out['Gcp'])
print('Gct =', out['Gct'])
