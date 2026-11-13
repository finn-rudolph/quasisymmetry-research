"""Build the jet-polynomial form of the six Ricci numerators (lam = 0, w_t = b_psi + pp) and their
linearisation with respect to the jets of E and F.  Output: linop.pkl with
  'num'  : list of 6 sympy polynomials in jet symbols (order: pp, ps, pt, ss, st, tt)
  'lin'  : dict (eq index, jet symbol name) -> sympy expression  d num / d jet
  'syms' : names of all jet symbols
Jet symbol names: E, E_p, E_s, E_t, E_pp, E_ps, E_pt, E_ss, E_st, E_tt (same for F); b, b_p, b_t, b_pp,
b_pt, b_tt; w, w_p; C, C_p, C_pp; P (= p'), P_p.
"""
import pickle
import sympy as sp

psi, s, t = sp.symbols('psi s t')
with open('swarm/P1/ricci_kk.pkl', 'rb') as fh:
    Ric = pickle.load(fh)['Ric']
E = sp.Function('E')(psi, s, t)
F = sp.Function('F')(psi, s, t)
b = sp.Function('b')(psi, t)
w = sp.Function('w')(psi, t)
C = sp.Function('C')(psi)
lam = sp.Function('lam')(psi)
pp = sp.Function('pp')(psi)
short = {psi: 'p', s: 's', t: 't'}


def jetsym(f, name, vars_, maxord=2):
    rep = {}
    import itertools
    for order in range(maxord, 0, -1):
        for combo in itertools.combinations_with_replacement(vars_, order):
            rep[sp.Derivative(f, *combo)] = sp.Symbol(name + '_' + ''.join(short[v] for v in combo))
    rep[f] = sp.Symbol(name)
    return rep


rep = {}
rep.update(jetsym(E, 'E', (psi, s, t)))
rep.update(jetsym(F, 'F', (psi, s, t)))
rep.update(jetsym(b, 'b', (psi, t)))
rep.update(jetsym(w, 'w', (psi, t)))
rep.update(jetsym(C, 'C', (psi,)))
rep.update(jetsym(pp, 'P', (psi,), maxord=1))

idx = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
nums = []
for (i, j) in idx:
    num, den = sp.fraction(Ric[i, j])
    num = num.subs(lam, 0).doit()
    wt = sp.Derivative(b, psi) + pp
    num = num.subs(sp.Derivative(w, (t, 2)), sp.diff(wt, t)).subs(sp.Derivative(w, psi, t), sp.diff(wt, psi))
    num = num.subs(sp.Derivative(w, t), wt).doit()
    num = sp.expand(num)
    # replace derivatives by symbols (highest order first)
    num = num.xreplace(rep)
    left = num.atoms(sp.Derivative) | num.atoms(sp.Function)
    assert not left, left
    nums.append(num)
    print((i, j), 'terms', len(sp.Add.make_args(num)), 'den', sp.factor(den.subs(lam, 0)))

jetnames = [n + sfx for n in ('E', 'F') for sfx in ('', '_p', '_s', '_t', '_pp', '_ps', '_pt', '_ss', '_st', '_tt')]
lin = {}
for m, num in enumerate(nums):
    for jn in jetnames:
        d = sp.diff(num, sp.Symbol(jn))
        if d != 0:
            lin[(m, jn)] = d
print('nonzero linearisation coefficients:', len(lin))
allsyms = sorted({str(x) for num in nums for x in num.free_symbols})
print('symbols:', allsyms)
with open('swarm/P1/linop.pkl', 'wb') as fh:
    pickle.dump({'num': nums, 'lin': lin, 'syms': allsyms, 'jetnames': jetnames}, fh)
print('saved')
