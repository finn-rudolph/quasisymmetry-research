"""fork C, own second engine for the p >= 2 faces of outer_faces.md (no lane code imported).

Rows: review/eng.py (referee raw rows, all Laurent terms kept).  Chart: review/c2/own_conic.build (REVIEW_2's fixed
valuation chart: t = q^N, x = X q^-M, D = q^-K E, units c, d, V, X, omF = 4 + w4 for 'general').
Own sequence: W31 normal graph z = Z(q, P); rows H30 (o != 4), W30, H41, H42, H40, the z tangency
Tz = E Z - (field of z); their first E derivatives and E^2 H30.  Then P = q^wP w (w a residue parameter) and the first
nonzero q-coefficient of each is printed, with its order.  Optionally the next coefficient (nextorder=1).
Output: a pickle of the leading coefficients (strings) for the comparison/GB step (C_face_cmp.py).
Usage: C_face.py N M K wP order profile [reflect] [tag]
"""
import pickle
import sys
import time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'c2'))
import own_conic
from own_lib import ROWNAMES


def main():
    N, M, K, wP, order = (int(x) for x in sys.argv[1:6])
    profile = sys.argv[6]
    reflect = 'reflect' in sys.argv[7:]
    tag = sys.argv[-1] if len(sys.argv) > 7 and sys.argv[-1] != 'reflect' else ''
    t0 = time.time()
    r, ch, lam = own_conic.build(N, M, K, order, wP, 2 * wP, profile, reflect)
    g = r.g
    q, P, z = g['q'], g['P'], g['z']
    W31 = ch.row('W31')
    piv = r.part(r.subs(W31.derivative('z'), {'q': r.zero, 'P': r.zero, 'z': r.zero}), 0)
    ipiv = r.inv_monomial(piv)
    Z = r.zero
    for _ in range(order + 2):
        res = r.subs(W31, {'z': Z})
        if res == 0:
            break
        Z = r.red(Z - r.low(res)[1] * ipiv)
    assert r.subs(W31, {'z': Z}) == 0
    print('W31 pivot', piv, flush=True)
    field = {k: r.subs(v, {'z': Z}) for k, v in ch.field.items() if k != 'z'}

    def E(f):
        out = r.zero
        for k, v in field.items():
            if v != 0:
                df = f.derivative(k)
                if df != 0:
                    out += r.red(df * v)
        return r.red(out)
    names = (['H30'] if profile != 'omF4' else []) + ['W30', 'H41', 'H42', 'H40']
    base = {k: r.subs(ch.row(k), {'z': Z}) for k in names}
    base['Tz'] = r.red(E(Z) - r.subs(ch.field['z'], {'z': Z}))
    allr = dict(base)
    for k, v in base.items():
        allr['D' + k] = E(v)
    if 'H30' in base:
        allr['DDH30'] = E(allr['DH30'])
    # d-weighted derivatives (E(d R) = V R + d E R: their order-k parts cancel, the next order carries new data)
    for k in ('H41', 'H42', 'H40'):
        allr['Dd' + k] = E(r.red(g['d'] * base[k]))
    allr['DiTz'] = E(r.red(g['id'] * base['Tz']))
    Psub = {'P': r.red(q**wP * g['w'])}
    out = {}
    for k, v in allr.items():
        vv = r.subs(v, Psub)
        first = next((i for i in range(order + 1) if r.coeff(vv, 'q', i) != 0), None)
        if first is None:
            print(k, 'zero through', order, flush=True)
            continue
        lead = r.coeff(vv, 'q', first)
        nxt = r.coeff(vv, 'q', first + 1) if first + 1 <= order else None
        out[k] = (first, str(lead), None if nxt is None else str(nxt))
        print(k, 'first q-order', first, 'terms', len(lead), lead.factor() if len(lead) < 60 else '', flush=True)
    pickle.dump({'N': N, 'M': M, 'K': K, 'wP': wP, 'order': order, 'profile': profile, 'reflect': reflect,
                 'names': r.names, 'rows': out}, open(HERE / f'C_face_{N}_{M}_{K}_{profile}{"_r" if reflect else ""}{tag}.pkl', 'wb'))
    print('time', round(time.time() - t0, 1), 'complete', flush=True)


if __name__ == '__main__':
    main()
