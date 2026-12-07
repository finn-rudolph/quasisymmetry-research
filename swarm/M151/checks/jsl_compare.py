"""M151 check (group 4): compare the first-principles second-order system of jsl_derive.py with the printed equations
of Jorge, Sengupta, Landreman, NF 60 076021 (2020), arXiv:2003.06388 (parsed by jsl_parse.py):
(sandra1) psi31s,  (sandra2, sandra3) phi33c,s,  (qseqs2fin) Psi3' = M3 Psi3 + M4 with M4 from appendix (bb1-bb4).
Normalization: JSL psi = pi * (psi of jsl_derive.py), F0 = nu/(2 pi), B0 = etabar = 1; sigma' replaced by the Riccati
equation.  Comparisons are made on the constraint surface psi31s = (sandra1) where JSL used it to eliminate psi31s.
Also reports whether (sandra1) depends on the m = 1 part of phi3 (JSL eq. phi23qs vs the Laplace equation)."""
import sys
import sympy as sp
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M151/checks')
SRC = open('/home/d92/Code/mhd/swarm/M151/checks/jsl_derive.py').read()
SRC = SRC[:SRC.index("from jsl_derive_data import DATA")]


def derived(printed_phi31):
    sys.argv = ['x'] + (['--printed'] if printed_phi31 else [])
    ns = {}
    exec(compile(SRC, 'jsl_derive', 'exec'), ns)
    return ns


D = derived(False)
EQS, U, DU, K, T, SG, nu = D['EQS'], D['U'], D['DU'], D['K'], D['T'], D['SG'], D['nu']
import jsl_parse as J
out, M3, M4 = J.load()
ric = -nu * (1 + SG[0]**2 + 1 / K[0]**4) - 2 * T[0] / K[0]**2
ric1 = sp.diff(ric, K[0]) * K[1] + sp.diff(ric, SG[0]) * ric + sp.diff(ric, T[0]) * T[1]
mp = {J.NAMES['k']: K[0], J.NAMES['kp']: K[1], J.NAMES['kpp']: K[2], J.NAMES['kppp']: K[3], J.NAMES['sg']: SG[0],
      J.NAMES['sp']: ric, J.NAMES['spp']: ric1, J.NAMES['ta']: T[0], J.NAMES['tp']: T[1], J.NAMES['tpp']: T[2],
      J.NAMES['eb']: 1, J.NAMES['B0']: 1, J.NAMES['F0']: nu / (2 * sp.pi)}
psimap = {sp.Symbol('psi31c'): sp.pi * U[2], sp.Symbol('psi31s'): sp.pi * U[3], sp.Symbol('psi33c'): sp.pi * U[4],
          sp.Symbol('psi33s'): sp.pi * U[5]}
names = ['QS m0', 'QS m2 c', 'QS m2 s', 'QS m4 c', 'QS m4 s', 'Bgradpsi m1 c', 'Bgradpsi m1 s', 'Bgradpsi m3 c', 'Bgradpsi m3 s']
print('unknowns in each derived equation (u0,u1 = phi33c,s; u2..u5 = psi31c, psi31s, psi33c, psi33s; du = derivative):')
for nm, e in zip(names, EQS):
    print('  %-14s' % nm, sorted(str(x) for x in e.free_symbols if str(x)[0] in 'ud'), '' if e != 0 else '(identically 0)')
l, r = out['sandra1']
u3val = sp.simplify((r / (l / J.NAMES['psi31s'])).subs(mp)) / sp.pi
u3der = sp.solve(EQS[0], U[3])[0]
print('(sandra1) printed - derived:', sp.simplify(u3der - u3val))
Dp = derived(True)
print('(sandra1) derived with the printed phi31 instead - derived:', sp.simplify(sp.solve(Dp['EQS'][0], U[3])[0] - u3der) == 0
      and 'no dependence' or 'differs')
s0 = sp.solve(EQS[1], U[0])[0]; s1 = sp.solve(EQS[2], U[1])[0]
for L, v, sv in (('sandra2', 'phi33c', s0), ('sandra3', 'phi33s', s1)):
    l, r = out[L]
    pr = (r / (l / sp.Symbol(v))).subs(mp).subs(psimap)
    print('(%s) printed - derived, on psi31s = (sandra1):' % L, sp.simplify(sp.expand((sv - pr).subs(U[3], u3val))))
rows = [sp.solve(e.subs({U[0]: s0, U[1]: s1}), du)[0] for e, du in zip(EQS[5:9], DU[2:6])]
pr = (M3.subs(mp) * (sp.pi * sp.Matrix(U[2:6])) + M4.subs(mp)) / sp.pi
for i in range(4):
    d = sp.expand(rows[i] - pr[i])
    coeffs = [sp.factor(sp.simplify(d.coeff(U[j]))) for j in range(2, 6)]
    on = sp.simplify(d.subs(U[3], u3val))
    print('ODE row %d (psi%s\'): derived - printed, on psi31s = (sandra1):' % (i + 1, ['31c', '31s', '33c', '33s'][i]),
          0 if on == 0 else on)
    if on != 0:
        diff_sigma = sp.simplify(coeffs[2] - sp.Rational(3, 2) * K[0]**2 * (ric - SG[0]))
        print('    coefficient of psi33c differs by', coeffs[2], '; equals (3/2) kappa^2 (sigma\' - sigma):', diff_sigma == 0,
              '-> printed M3[4,3] = 3 kappa^2 sigma/(2 etabar^2) should read 3 kappa^2 sigma\'/(2 etabar^2)')
