"""
X59 brief writer: the small-W limit system of M126 (Props 7.10, 7.12(a)) in Frenet (weight-0) variables.

Builds E1, E2, E3 and M3 = 2|K|^4 D0(I3) exactly as M126's code does (exec of swarm/M126/lane/code/thin_tube4.py up to
its linearisation), then substitutes, for a curve with curvature k = kappa > 0, torsion t = tau, phase ph = exp(i Theta),
Theta' = tau:
    K = k ph,  Q = Qt ph^2 with Qt = -(k'/k + i t)/2  (this is Q = -K'/(2 conj K)),
    G = K (m + i w/k^2),  m' = 2 w t/k^2,  w = Im(conj(K) G) (a constant),
and checks that E1, E3 have weight 0 and E2 weight 3 (a single power of ph).  Writes the weight-0 polynomials to
limit_system.txt and pickles them for the other scripts.
Run: swarm/sw run X59 swarm/X59/brief/limit_system.py
"""
import io
import os
import sys
import pickle
import contextlib
import time

sys.dont_write_bytecode = True
CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'M126', 'lane', 'code')
CODE = os.path.abspath(CODE)
sys.path.insert(0, CODE)
t0 = time.time()
src = open(os.path.join(CODE, 'thin_tube4.py')).read()
g = {'__name__': 'tt4', '__file__': os.path.join(CODE, 'thin_tube4.py')}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index("# ---------------- linearisation at the circle")], g)
dalg, P, Fr = g['dalg'], g['P'], g['Fr']
E, C30 = g['E'], g['C30']
print("E1, E2, E3, M3 from M126's thin_tube4.py: %d, %d, %d, %d terms   [%.1fs]" % (
    E['E1'].nterms(), E['E2'].nterms(), E['E3'].nterms(), C30.nterms(), time.time() - t0), flush=True)
consts = sorted(set().union(*[E[n].vars() for n in ('E1', 'E2', 'E3')]) - {'I', 'K0', 'Kb0', 'u0', 'ub0', 'G', 'Gb'}
                - {f'Q{j}' for j in range(8)} - {f'Qb{j}' for j in range(8)})
print("constants in E1, E2, E3:", consts)

c = lambda x: P.const(Fr(x))
V = P.var
I = V('I')
NJ = 8
k, ki, ph, phb, m, w = V('k'), V('ki'), V('ph'), V('phb'), V('m'), V('w')
kj = [k] + [V(f'k{j}') for j in range(1, NJ + 2)]
tj = [V(f't{j}') for j in range(NJ + 2)]
dalg.INV_PAIRS[:] = [('k', 'ki'), ('ph', 'phb')]


def rule_f(v):
    if v == 'k':
        return V('k1')
    if v[0] == 'k' and v[1:].isdigit():
        return V('k%d' % (int(v[1:]) + 1))
    if v[0] == 't' and v[1:].isdigit():
        return V('t%d' % (int(v[1:]) + 1))
    if v == 'ki':
        return c(-1) * V('k1') * ki * ki
    if v == 'ph':
        return I * tj[0] * ph
    if v == 'phb':
        return c(-1) * I * tj[0] * phb
    if v == 'm':
        return c(2) * w * tj[0] * ki * ki
    return P()


dalg.set_derivation(rule_f)
Qt = c(Fr(-1, 2)) * (kj[1] * ki + I * tj[0])
Qtb = c(Fr(-1, 2)) * (kj[1] * ki - I * tj[0])
Qs, Qbs = [Qt * ph * ph], [Qtb * phb * phb]
for j in range(1, 6):
    Qs.append(Qs[-1].D())
    Qbs.append(Qbs[-1].D())
fsub = {'K0': k * ph, 'Kb0': k * phb, 'u0': ki * phb, 'ub0': ki * ph,
        'G': k * ph * (m + I * w * ki * ki), 'Gb': k * phb * (m - I * w * ki * ki)}
for j in range(6):
    fsub[f'Q{j}'] = Qs[j]
    fsub[f'Qb{j}'] = Qbs[j]
# sanity: K' = -2 conj(K) Q and G' = -2 conj(G) Q hold for the substituted expressions
assert ((k * ph).D() + c(2) * k * phb * Qs[0]).is_zero()
assert (fsub['G'].D() + c(2) * fsub['Gb'] * Qs[0]).is_zero()


def weight_split(p):
    """p = ph^a * (ph-free) ; returns a, ph-free part"""
    pw = set()
    for mono in p.d:
        dd = dict(mono)
        pw.add(dd.get('ph', 0) - dd.get('phb', 0))
    assert len(pw) == 1, pw
    a = pw.pop()
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        dd.pop('ph', None)
        dd.pop('phb', None)
        out[tuple(sorted(dd.items()))] = cf
    return a, P(out)


F = {}
for nm, p in (('E1', E['E1']), ('E2', E['E2']), ('E3', E['E3']), ('M3', C30)):
    q = p.subs(fsub)
    a, q0 = weight_split(q)
    F[nm] = q0
    print("%s: weight %d, Frenet form %d terms (real part %d, imaginary part %d)   [%.1fs]" % (
        nm, a, q0.nterms(), q0.coeff('I', 0).nterms(), q0.coeff('I', 1).nterms(), time.time() - t0), flush=True)
assert F['E3'].coeff('I', 1).is_zero() and F['M3'].coeff('I', 1).is_zero()

# I3 in Frenet form (Proposition 7.10(d)), checked against the definition with Q, G
aF, aG = V('aF'), V('aG')
I3_def = (c(4) * (Qs[1] * Qbs[0] + Qs[0] * Qbs[1]) * ki * ki - (k * k * phb * phb * Qs[0] + k * k * ph * ph * Qbs[0]) * c(Fr(1, 2)) * ki * ki
          - aF * (fsub['G'] * ki * phb + fsub['Gb'] * ki * ph) * c(Fr(1, 2)) - aG * c(Fr(1, 2)) * fsub['G'] * fsub['Gb'] * ki * ki)
I3_fr = ((kj[1] ** 2 * ki ** 2 + tj[0] ** 2).D() * ki * ki + kj[1] * ki * c(Fr(1, 2)) - aF * m
         - aG * c(Fr(1, 2)) * (m * m + w * w * ki ** 4))
assert (I3_def - I3_fr).is_zero()
print("I3 = (k'^2/k^2 + t^2)'/k^2 + k'/(2k) - aF m - (aG/2)(m^2 + w^2/k^4): OK")
# M3 = 2 |K|^4 D0(I3)
assert (F['M3'] - c(2) * k ** 4 * I3_fr.D()).is_zero()
print("M3 = 2 k^4 (I3)': OK")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'limit_system.txt')
with open(out, 'w') as f:
    f.write("# Weight-0 Frenet forms. Variables: k = kappa, ki = 1/kappa, kj = kappa^(j), tj = tau^(j), m, w = omega-hat;\n")
    f.write("# I = sqrt(-1). E1, E3 are the weight-0 polynomials; E2 here is phase^(-3) * E2.\n")
    for nm in ('E1', 'E2', 'E3'):
        f.write("%s = %s\n" % (nm, F[nm]))
pickle.dump({nm: F[nm].d for nm in F}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'limit_system.pkl'), 'wb'))
print("wrote", out)
print("DONE   [%.1fs]" % (time.time() - t0))
