"""X85 brief, first test, step 1: the level-<=4 pressure system (X28 orders 2, 3; M23's variables; no stellarator
symmetry assumed) restricted to CONSTANT CURVATURE kappa = k0, with T free to vary.

Source: M141's brief reduction (swarm/M141/brief/reduce_p.py, run here unchanged up to its output), which gives
T2expr (Q2 solved for T''), C3hat = S P''' + Cb, Xi-hat (= S Xi on C3hat = 0), KPP = kappa'' from (K).
Constant curvature: k1 = 0 and KPP = 0, i.e. P' = P^2 + C(T), C(T) = nu^2 - nu^2/k0^4 + 2 nu T/k0^2.
Then the state is (P0, T0, T1) with the flow  X: P0' = P0^2 + C(T0), T0' = T1, T1' = T2cc(P0, T0, T1),
and levels <= 4 are the two relations
    R1 := C3hat|cc = S P3cc + Cb|cc,      R2 := Xihat|cc,
which must vanish along the orbit (R2 = S * (Q3-type condition) on R1 = 0, S = (P0^2 + T0^2)/T0).
Writes runs/cc_system.txt (T2cc, R1, R2 as strings in the M141 generators) and prints structure. Exact over Q.
"""
import sys
import time

t_start = time.time()
src = open('swarm/M141/brief/reduce_p.py').read()
cut = src.index("with open('swarm/M141/brief/runs/reduced_p.txt'")
exec(src[:cut])   # defines ctx, g, idx, names, red, D, T2expr, S, Cb, Xh, KPP, CON, ...
print('--- M141 reduction rerun: %.1fs ---' % (time.time() - t_start), flush=True)

L, k0, nu, nui, Ti = g['L'], g['k0'], g['nu'], g['nui'], g['Ti']
P0, T0, T1 = g['P0'], g['T0'], g['T1']
C = red(nu * nu - nu * nu * L ** 4 + 2 * nu * T0 * L * L)


def compose(p, sub):
    args = [sub.get(n, g[n]) for n in names]
    return red(p.compose(*args))


P1cc = red(P0 * P0 + C)
P2cc = red(2 * P0 * P1cc + 2 * nu * L * L * T1)
# consistency: KPP vanishes on constant curvature
assert compose(KPP, {'k1': zero, 'P1': P1cc}).is_zero()
T2cc = compose(T2expr, {'k1': zero, 'P1': P1cc, 'P2': P2cc})
P3cc = red(2 * P1cc * P1cc + 2 * P0 * P2cc + 2 * nu * L * L * T2cc)
sub = {'k1': zero, 'P1': P1cc, 'P2': P2cc, 'P3': P3cc}
R1 = red(compose(S, sub) * P3cc + compose(Cb, sub))
R2 = compose(Xh, sub)
for nm, p in (('T2cc', T2cc), ('R1', R1), ('R2', R2)):
    dg = p.degrees()
    print('%s: %d terms; deg P0 %d, T0 %d, Ti %d, T1 %d, k0 %d, L %d, nu %d, nui %d; constants %s'
          % (nm, len(p), dg[idx['P0']], dg[idx['T0']], dg[idx['Ti']], dg[idx['T1']], dg[idx['k0']], dg[idx['L']],
             dg[idx['nu']], dg[idx['nui']], {c: dg[idx[c]] for c in CON if dg[idx[c]] > 0}), flush=True)
    for v in ('P2', 'P3', 'P4', 'k1', 'T2'):
        assert dg[idx[v]] == 0, (nm, v)

# the derivation X on (P0, T0, T1) (and Ti, constants inert)
dX = {'P0': P1cc, 'T0': T1, 'T1': T2cc, 'Ti': red(-Ti * Ti * T1)}


def X(p):
    out = zero
    dg = p.degrees()
    for nm_, dv in dX.items():
        i = idx[nm_]
        if dg[i] > 0:
            out = out + p.derivative(i) * dv
    return red(out)


with open('swarm/X85/brief/runs/cc_system.txt', 'w') as fh:
    fh.write('# generators: ' + ' '.join(names) + '\n# relations: L*k0=1, nui*nu=1, Ti*T0=1\n')
    fh.write("# constant curvature: k1 = 0, P0' = P0^2 + C, T0' = T1, T1' = T2cc; levels <= 4 iff R1 = R2 = 0 along "
             "the orbit\n")
    for nm, p in (('C', C), ('T2cc', T2cc), ('R1', R1), ('R2', R2)):
        fh.write('%s = %s\n' % (nm, p))
print('saved runs/cc_system.txt; %.1fs' % (time.time() - t_start), flush=True)
