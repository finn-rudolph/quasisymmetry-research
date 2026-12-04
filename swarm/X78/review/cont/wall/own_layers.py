"""Continuation referee: transverse layers of the stationary square-root wall, corrected extraction.

Replaces the modes exc/generic/second of own_transverse.py, which took the first coefficient that is nonzero AT THE
STATIONARY VALUES as the row's face. Where a face vanishes at the equilibrium (W11, W30, W31, ...) that shifts the
window by one and adds the next layer with truncated (zeroed) higher jets: spurious equations.

Here the face index of each polarized row is the first T-layer that is nonzero as a polynomial in exact x, l-jets,
Z-jets and profiles (own_engine.make_face, generic jets). The Taylor ansatz (own_engine.make_taylor) is then read at
the layers face .. face+order, which involve only jets of order <= order; lower layers are asserted to vanish.

Modes:
  faces                 : face index of all 13 rows in both engines
  exc                   : first layer at (B,L)=(1,2),(4,2),(4,4/3), all rows and the six rows; guard b*y=1
  generic               : first layer at L=2, symbolic A: elimination ideal in Q[A] (A(A^2-1)(A^2-4) inverted)
  strata                : first layer at L=2 on 9B^2-40B-32, B=2, quintic (minimal polynomial adjoined)
  second B2|quintic     : orders 0,1,2 with one log at T^2, minimal polynomial adjoined, guard b*y=1
"""
import sys, time, argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, __import__('os').environ.get('WT', '.') + '')
from flint import fmpq
from own_engine import load_raw, polarized, make_taylor, make_face, evaluate
from qslib import singular

ROWS = ('C3', 'L4_W11', 'W30', 'W31', 'H30', 'H31', 'H32', 'H33', 'H40', 'H41', 'H42', 'H43', 'H44')
SIX = ('C3', 'L4_W11', 'W30', 'W31', 'H30', 'H40')
QUINTIC = '80*A^10+217*A^8-3096*A^6-16976*A^4+66560*A^2+1536'
t0 = time.time()
raw = load_raw()
pol = polarized(raw)
_faces = {}


def faces():
    if not _faces:
        ctx = make_face(N=6)
        for key in ROWS:
            s = evaluate(ctx, raw, pol[key])
            k = next(i for i, c in enumerate(s.c) if c)
            _faces[key] = (s.m, k)
    return _faces


def equations(L, A, order, logs, N, rows=ROWS):
    F = faces()
    ctx = make_taylor(L, A, N, order=order, logs=logs)
    R = ctx["R"]
    iv = R.names().index("v")
    eqs = {}
    info = {}
    for key in rows:
        s = evaluate(ctx, raw, pol[key])
        m, k = F[key]
        assert s.m == m, (key, s.m, m)
        assert all(not c for c in s.c[:k]), key
        assert k + order <= N, (key, k)
        kt = next(i for i, c in enumerate(s.c) if c)
        info[key] = (m, k, kt)
        for j in range(order + 1):
            c = s.c[k + j]
            if not c:
                continue
            for dv in range(c.degrees()[iv] + 1):
                part = R.from_dict({ex[:iv] + (0,) + ex[iv + 1:]: q for ex, q in c.to_dict().items() if ex[iv] == dv})
                if part:
                    eqs[key, j, dv] = part
    sl = ctx["slope"]
    for j in range(1, order + 1):
        c = sl.c[j - sl.m]
        if not c:
            continue
        for dv in range(c.degrees()[iv] + 1):
            part = R.from_dict({ex[:iv] + (0,) + ex[iv + 1:]: q for ex, q in c.to_dict().items() if ex[iv] == dv})
            if part:
                eqs['slope', j, dv] = part
    # sanity: slope at T^0 vanishes identically (stationary centre, h_F = 1)
    assert not sl.c[0 - sl.m], sl.c[0 - sl.m]
    return ctx, eqs, info


def used_vars(R, polys):
    names = R.names()
    return [names[i] for i in range(len(names)) if any(p.degrees()[i] > 0 for p in polys)]


def sing_std(R, polys, extra, tag, timeout=600, extra_vars=()):
    vs = used_vars(R, polys)
    for v in extra_vars:
        if v not in vs:
            vs.append(v)
    vs.append('y')
    body = singular.ring(0, vs) + '\n'
    body += 'ideal I=' + ','.join(str(p) for p in polys) + ',' + ','.join(extra) + ';\n'
    body += 'option(redSB); ideal G=std(I);\n'
    body += singular.emit('dim', 'dim(G)') + '\n' + singular.emit('size', 'size(G)') + '\n'
    body += 'if(reduce(1,G)==0){ideal one=1; matrix Lf=lift(I,one); matrix pr=matrix(I)*Lf;' + singular.emit('unitlift', 'pr[1,1]==1') + '}\n'
    body += 'short=0; int i; for(i=1;i<=size(G) && i<=8;i++){print("BASIS "+string(G[i]));}\n'
    out = singular.run(body, timeout=timeout, max_rss_gb=1.8)
    print(tag, out.summary(), out.values, flush=True)
    if not out.ok:
        print(out.error_lines[:6])
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('BASIS'):
            print(tag, line[:400], flush=True)
    return out


def mode_faces():
    F = faces()
    print('face engine (nominal m, face layer):', F, flush=True)
    for (L, Aval, tag) in ((2, 1, 'B=1 L=2'), (2, 2, 'B=4 L=2'), (fmpq(4, 3), 2, 'B=4 L=4/3'), (2, None, 'L=2 A free')):
        _, eqs, info = equations(L, Aval, 1, False, 6)
        print(tag, '(m, face, first nonzero at stationary values):', info, flush=True)


def mode_exc():
    for (L, Aval, tag) in ((2, 1, 'B=1 L=2'), (2, 2, 'B=4 L=2'), (fmpq(4, 3), 2, 'B=4 L=4/3')):
        ctx, eqs, info = equations(L, Aval, 1, False, 6)
        R = ctx["R"]
        print(tag, 'equations', len(eqs), 'vars', used_vars(R, list(eqs.values())), flush=True)
        sing_std(R, list(eqs.values()), ['b*y-1'], tag + ' all rows')
        six = [f for k, f in eqs.items() if k[0] in ('slope',) + SIX]
        sing_std(R, six, ['b*y-1'], tag + ' six rows')
        # without the H40 row: the lane says H40 gives the contradiction
        five = [f for k, f in eqs.items() if k[0] in ('slope', 'C3', 'L4_W11', 'W30', 'W31', 'H30')]
        sing_std(R, five, ['b*y-1'], tag + ' six rows without H40')


def mode_generic():
    ctx, eqs, info = equations(2, None, 1, False, 6)
    R = ctx["R"]
    polys = list(eqs.values())
    vs = [v for v in used_vars(R, polys) if v != 'A']
    print('generic equations', len(polys), 'vars', vs, flush=True)
    body = singular.ring(0, vs + ['y', 'w', 'A']) + '\n'
    body += 'ideal I=' + ','.join(str(p) for p in polys) + ',b*y-1,w*A*(A^2-1)*(A^2-4)-1;\n'
    body += 'ideal E=eliminate(I,' + '*'.join(vs + ['y', 'w']) + ');\n'
    body += 'short=0; int i; for(i=1;i<=size(E);i++){print("ELIM "+string(factorize(E[i])));}\n'
    out = singular.run(body, timeout=1500, max_rss_gb=1.8)
    print('generic', out.summary(), flush=True)
    if not out.ok:
        print(out.error_lines[:6])
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('ELIM'):
            print(line[:3000], flush=True)


def mode_strata():
    ctx, eqs, info = equations(2, None, 1, False, 6)
    R = ctx["R"]
    polys = list(eqs.values())
    for mp, tag in (('9*A^4-40*A^2-32', '9B^2-40B-32'), ('A^2-2', 'B=2'), (QUINTIC, 'quintic')):
        sing_std(R, polys, ['b*y-1', mp], 'first layer on ' + tag, timeout=900, extra_vars=('A',))


def sing_std_field(R, polys, minpoly, extra, tag, timeout=600):
    """std over the number field Q(A)/(minpoly) (Singular parameter ring; minpoly must be irreducible)."""
    vs = [v for v in used_vars(R, polys) if v != 'A'] + ['y']
    body = 'ring S=(0,A),(' + ','.join(vs) + '),dp; minpoly=' + minpoly + '; short=0;\n'
    body += 'ideal I=' + ','.join(str(p) for p in polys) + ',' + ','.join(extra) + ';\n'
    body += 'option(redSB); ideal G=std(I);\n'
    body += singular.emit('dim', 'dim(G)') + '\n' + singular.emit('size', 'size(G)') + '\n'
    body += 'if(reduce(1,G)==0){ideal one=1; matrix Lf=lift(I,one); matrix pr=matrix(I)*Lf;' + singular.emit('unitlift', 'pr[1,1]==1') + '}\n'
    body += 'int i; for(i=1;i<=size(G) && i<=8;i++){print("BASIS "+string(G[i]));}\n'
    out = singular.run(body, timeout=timeout, max_rss_gb=1.8)
    print(tag, out.summary(), out.values, flush=True)
    if not out.ok:
        print(out.error_lines[:6])
        raise SystemExit(3)
    for line in out.output.splitlines():
        if line.startswith('BASIS'):
            print(tag, line[:400], flush=True)
    return out


def mode_second(which, field=False):
    mp = {'B2': 'A^2-2', 'quintic': QUINTIC}[which]
    ctx, eqs, info = equations(2, None, 2, True, 7)
    R = ctx["R"]
    polys = list(eqs.values())
    print(which, 'equations', len(polys), 'vars', used_vars(R, polys), flush=True)
    print(which, 'keys:', sorted(str(k) for k in eqs), flush=True)
    if field:
        sing_std_field(R, polys, mp, ['b*y-1'], 'second order over Q(A) ' + which, timeout=2400)
    else:
        sing_std(R, polys, ['b*y-1', mp], 'second order ' + which, timeout=2400, extra_vars=('A',))


def mode_strata_field():
    ctx, eqs, info = equations(2, None, 1, False, 6)
    R = ctx["R"]
    polys = list(eqs.values())
    sing_std_field(R, polys, QUINTIC, ['b*y-1'], 'first layer over Q(A), quintic', timeout=900)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=['faces', 'exc', 'generic', 'strata', 'strata_field', 'second'])
    ap.add_argument('which', nargs='?')
    ap.add_argument('--field', action='store_true', help='number field Q(A)/(minpoly) instead of A as a variable')
    a = ap.parse_args()
    {'faces': mode_faces, 'exc': mode_exc, 'generic': mode_generic, 'strata': mode_strata,
     'strata_field': mode_strata_field}.get(a.mode, lambda: mode_second(a.which, a.field))()
    print('time %.1f s' % (time.time() - t0))
    print('EXIT 0')
