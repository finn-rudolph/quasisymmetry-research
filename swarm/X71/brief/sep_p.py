"""X71 brief, first test: shape of X28's pressure hierarchy (particular beta branch) per order.

Uses M23's engine_p.py (X28 Theorem B, g = eta = 1, quadrupole variables P, T) unchanged.
For each condition of orders 2, 3 (M126 levels 3, 4) and, if requested, order 4 (level 5):
  - its jet orders in (P, T),
  - its separants (derivatives in the top P- and T-jets) and whether they involve the pressure constants,
  - whether the separants equal their vacuum values,
  - which profile/strength constants occur.
Usage: sep_p.py [maxorder=3] [pmax=7]
"""
import sys
import time

sys.path.insert(0, 'swarm/M23')
from engine_p import EngineP  # noqa: E402

maxorder = int(sys.argv[1]) if len(sys.argv) > 1 else 3
pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 7
PRESS = ['I2', 'pp', 'I4', 'pp2']
VAC = {k: 0 for k in PRESS}

t0 = time.time()
E = EngineP(pmax=pmax)
E.setB()
E.first_order()
r2 = E.terminal(2)
print('first-order terminal R2 is zero:', r2.is_zero(), flush=True)


def consts(p):
    dg = p.degrees()
    return [c for c in E.cnames if dg[E.idx[c]] > 0]


def report(name, p):
    po, to = E.orders(p)
    print('%s: terms %d, orders (P,T) = (%d,%d), constants %s' % (name, len(p), po, to, consts(p)), flush=True)
    for lab, top in (('P', po), ('T', to)):
        if top < 0:
            continue
        s = p.derivative(E.idx['%s%d' % (lab, top)])
        sv = E.subs(s, VAC)
        press_in_sep = [c for c in PRESS if s.degrees()[E.idx[c]] > 0]
        same = (s - sv).is_zero()
        txt = str(s) if len(s) < 12 else '(%d terms)' % len(s)
        print('   separant d/d%s%d = %s ; pressure constants in it: %s ; equals vacuum separant: %s'
              % (lab, top, txt, press_in_sep, same), flush=True)
        if not same:
            try:
                print('     factor:', s.factor(), flush=True)
            except Exception as ex:  # noqa: BLE001
                print('     factor failed', ex)
    # pressure part of the condition
    pv = E.subs(p, VAC)
    d = p - pv
    if not d.is_zero():
        po2, to2 = E.orders(d)
        print('   pressure part: terms %d, orders (P,T) = (%d,%d)' % (len(d), po2, to2), flush=True)


for n in range(2, maxorder + 1):
    try:
        c, ode = E.level(n)
    except RuntimeError as ex:
        print('order %d: stopped (%s); rerun with larger pmax' % (n, ex))
        sys.exit(3)
    print('=== X28 order %d (M126 level %d): %d conditions c_2..c_%d plus the ODE; %.1fs'
          % (n, n + 1, n - 1, n - 1, time.time() - t0), flush=True)
    for k in range(2, n):
        report('c%d (order %d)' % (k, n), c[k])
    report('ODE (order %d)' % n, ode)
    report('f%d (algebraic free function, MHS analogue of Lemma 4.2)' % n, E.f[n])
print('done %.1fs' % (time.time() - t0))
