"""M43: in the raw M31 export (L = 10, (h0,g0,s0) symbolic), where do the stage-10 unknowns a7v, ni7, nr7, s5v occur:
stage of each raw condition containing them, degree, and whether their coefficients are parameter-only."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
import qexp
t0 = time.time()
E = qexp.QEng(10, 'sym', 'sym', 'sym', verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
names, ix = E.names, E.ix
PARS = ('h0', 'g0', 's0')
print('unknowns:', [n for n in names if n not in PARS], '%.1fs' % (time.time() - t0))
def par_only(c):
    return all(names[i] in PARS for i, dg in enumerate(c.degrees()) if dg)
for v in ('s5v', 'nr7', 'a7v', 'ni7'):
    iv = ix[v]
    for st, lab, f in E.conditions:
        d = f.degrees()[iv]
        if d:
            cf = f.derivative(iv)
            print(v, 'in', lab, 'stage', st, 'deg', d, 'coef par-only:', par_only(cf),
                  (str(cf) if par_only(cf) and len(cf) < 6 else '%d terms' % len(cf)), 'row terms', len(f))
print('conditions per stage:', {s: sum(1 for st, l, f in E.conditions if st == s) for s in range(5, 11)})
