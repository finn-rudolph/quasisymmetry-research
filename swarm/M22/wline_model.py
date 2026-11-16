"""M22, route 4 (the dG = 0 alternative): invariant vacuum stage-L model over a fixed second jet (a,h,k,r,t), strain
s = (r+t)/2 arbitrary, WITH the conditions  d_x^j (d_y G)(x,0,0) = 0  (W = 0 along the symmetry line; G = B.grad F,
grad G = (0, g, -a g) on the line, W = 2 k g), j = 0 .. jmax.

On the line (chi odd):  d_y G = 4 chi_xy (B_y chi_xy + B_z chi_xz) + 2 (B_y^2 chi_yyy + 2 B_y B_z chi_yyz + B_z^2 chi_yzz).

Options: --wline all | point | none   (all: every visible x-derivative; point: only W = 0 at the base point)
         --sline      also impose the zero-strain line conditions (then t must be -r)
Tests: 'base' (unit = no such jet over the algebraic closure of F_p), and T*alpha - 1 style tests on request.
Usage: swarm/sw run M22 swarm/M22/wline_model.py --stage 9 --pars 1,1,1,1,1 --prime 32003 --wline all
"""
import argparse, json, sys, time
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from inv_model import InvariantModel                    # noqa: E402
from model import constant_eliminate                    # noqa: E402
from line_model import line_condition, u2_coords, poly_str, write_ms, run_msolve    # noqa: E402


def chi_coeffs(M, maxdeg):
    """monomial coefficients of chi (exponent tuple -> polynomial in the model variables), degree <= maxdeg"""
    S = M.S; R = S.R; free = R.harmonic_basis()[2]; C = M.ctx
    chi = {}
    for j, col in enumerate(S.cols):
        if col[0] != 'chi' or col[1] > maxdeg or not M.X[j]:
            continue
        a, b, c = free[col[2]]
        for i in range(a // 2 + 1):
            for k in range(b // 2 + 1):
                m = (a - 2 * i, b - 2 * k, c + 2 * (i + k))
                fac = Fraction((-1) ** (i + k) * comb(i + k, i) * factorial(a) * factorial(b) * factorial(c),
                               factorial(m[0]) * factorial(m[1]) * factorial(m[2]))
                chi[m] = chi.get(m, C.constant(0)) + M.scalar(fac) * M.X[j]
    return chi


def series(chi, j, k, n, C):
    """d_y^j d_z^k chi (x,0,0) as a list of coefficients of x^0..x^n"""
    f = factorial(j) * factorial(k)
    return [f * chi.get((i, j, k), C.constant(0)) for i in range(n + 1)]


def smul(a, b, n, C):
    out = [C.constant(0) for _ in range(n + 1)]
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if i + j > n:
                break
            if bj:
                out[i + j] += ai * bj
    return out


def sder(a, n, C):
    return [(i + 1) * a[i + 1] for i in range(len(a) - 1)] + [C.constant(0)]


def dyG_series(M, n):
    """coefficients of x^0..x^n of (d_y G)(x,0,0); needs chi up to degree n+3 (level n+3)"""
    C = M.ctx
    chi = chi_coeffs(M, n + 3)
    By = series(chi, 1, 0, n + 1, C); Bz = series(chi, 0, 1, n + 1, C)
    cxy = sder(By, n + 1, C); cxz = sder(Bz, n + 1, C)
    yyy = series(chi, 3, 0, n, C); yyz = series(chi, 2, 1, n, C); yzz = series(chi, 1, 2, n, C)
    add = lambda u, v: [x + y for x, y in zip(u, v)]
    t1 = smul(cxy, add(smul(By, cxy, n, C), smul(Bz, cxz, n, C)), n, C)
    t2 = add(add(smul(smul(By, By, n, C), yyy, n, C), [2 * v for v in smul(smul(By, Bz, n, C), yyz, n, C)]),
             smul(smul(Bz, Bz, n, C), yzz, n, C))
    return [4 * u + 2 * v for u, v in zip(t1, t2)]


def build(L, pars, prime, wline='all', sline=False, verbose=True):
    M = InvariantModel(L, pars, prime=prime)
    for lev in (1, 2):
        assert not any(M.residual(lev))
    if sline:
        assert not line_condition(M, 2), 'zero strain required with --sline'
    C = M.ctx
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        M.step(lev, last)
        if last:
            break
        new = []
        if sline:
            new.append(line_condition(M, lev))
        if wline == 'all' or (wline == 'point' and lev == 3):
            new.append(dyG_series(M, lev - 3)[lev - 3])
        if new:
            M.eqs.extend(new)
            protected = M.invert + [j for ab in M.pairs for j in ab]
            M.eqs, M.X, nsub = constant_eliminate(M.eqs, M.X, C, protected, M.invert, M.pairs)
            if verbose:
                active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
                print(json.dumps(dict(level=lev, after_conditions=True, equations=len(M.eqs), active=len(active),
                                      substitutions=nsub, terms=sum(len(e) for e in M.eqs))), flush=True)
    return M


def answer(txt):
    return ''.join(l for l in txt.splitlines() if not l.startswith('#')).replace(' ', '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,1')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--wline', default='all')
    ap.add_argument('--sline', action='store_true')
    ap.add_argument('--tag', default='w')
    ap.add_argument('--seconds', type=int, default=200)
    ap.add_argument('--tests', default='base')
    args = ap.parse_args()
    pars = args.pars.split(',')
    ts = time.time()
    M = build(args.stage, pars, args.prime, args.wline, args.sline, verbose=False)
    names = list(M.names); u2 = u2_coords(M); W = M.ranktwo()
    eqs = [e for e in M.eqs if e]
    const = [e for e in eqs if e.is_constant()]
    active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
    info = dict(stage=args.stage, pars=pars, prime=args.prime, wline=args.wline, sline=args.sline,
                equations=len(eqs), active=[names[j] for j in active], W=str(W),
                degrees=sorted(int(e.total_degree()) for e in eqs), build_seconds=round(time.time() - ts, 1),
                constant_equation=bool(const), tests={})
    print('BUILT', json.dumps({k: info[k] for k in ('pars', 'wline', 'sline', 'equations', 'active', 'W', 'degrees',
                                                    'build_seconds', 'constant_equation')}), flush=True)
    stem = f'swarm/M22/runs/{args.tag}_p{args.prime}_L{args.stage}'
    base = [poly_str(e, names) for e in eqs]
    for k in [t for t in args.tests.split(',') if t]:
        if const:
            info['tests'][k] = dict(unit=True, note='a non-zero constant equation: unit ideal without solver'); 
            print('TEST', k, info['tests'][k]); continue
        g = None if k == 'base' else (W if k == 'W' else u2[k])
        if g is not None and (not g or g.is_constant()):
            info['tests'][k] = dict(skipped='constant ' + str(g)); print('TEST', k, info['tests'][k]); continue
        es = list(base); used = set(active)
        if g is not None:
            es.append(poly_str(g, names, prefix='T') + '+' + str(args.prime - 1))
            used |= {j for j, d in enumerate(g.degrees()) if d > 0}
        vs = (['T'] if g is not None else []) + [names[j] for j in sorted(used)][::-1]
        if not vs:
            vs = ['dummy']
        src = f'{stem}_{k}.ms'; write_ms(src, vs, args.prime, es)
        rc, sec, txt = run_msolve(src, f'{stem}_{k}.answer.txt', args.seconds)
        a = answer(txt)
        info['tests'][k] = dict(returncode=rc, seconds=round(sec, 2), unit=(a in ('[1]:', '[1]')), leading=a[:300])
        print('TEST', k, json.dumps(info['tests'][k])[:500], flush=True)
        Path(src).unlink(missing_ok=True); Path(f'{stem}_{k}.answer.txt').unlink(missing_ok=True)
    Path(stem + '.json').write_text(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
