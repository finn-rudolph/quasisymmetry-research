"""M24 cluster generator for the parametric versions of (R*) at stage L (default 9).

Model: X29's ParametricModel (free low parameters protected; exact; no component lost) + the conditions
[x^j] d_y G(x,0,0) = 0 (W = 0 along the symmetry line), as in M22's wline_param.py, with the two level-3 quantities
chi_xxy, chi_xxz tracked through all substitutions (swarm/M24/rpar_build.py).

Tests (each an msolve input over F_p; EXPECTED ANSWER [1] for every one):
  --test phi : core + <T1*2s - 1> + <T2*Phi - 1>                       Phi = a h^2 - k (r - h)
               [1]  <=>  no stage-L jet with W = 0 along the line, s != 0, off the helical hypersurface
  --test xxy : core + <T1*2s - 1> + <T*(k chi_xxy - 2h(h^2+k^2)) - 1>  (with --onphi the equation Phi = 0 is added)
               [1]  <=>  every stage-L jet with W = 0 along the line and s != 0 has the helicoid value of chi_xxy
  --test xxz : the same with chi_xxz - 2(h^2+k^2)
Guards: --cguard adds <T3*(4h^2+k^2) - 1> (the complex-only exceptional locus of M22); pivot guards G_i are added for
the irreducible factors of the pivots of the pseudo-elimination:
  --pseudo none      no pseudo-elimination (no pivot locus excluded; more variables)
  --pseudo monomial  only pivots whose irreducible factors are among the free parameters (and their inverses)
  --pseudo all       M22's pseudo-elimination (all parameter-only pivots)
  --extra "s-3*h"    extra polynomial equations in the free parameters (to restrict to a pivot locus)
Output: <out>/<tag>_p<prime>_L<stage>_<test>.ms, and a line  EXPORTED <file> ...
Run from the repository root (branch swarm):
  swarm/sw run M24 swarm/M24/cluster/gen_rstar.py --free a,h,s,omega --pars 1,1,1,1,1 --prime 32003 --test xxy \
        --onphi --cguard --pseudo monomial --tag Rs_ahsw --out swarm/M24/cluster/in
(without swarm/sw:  PYTHONPATH=src .venv/bin/python swarm/M24/cluster/gen_rstar.py ...)
"""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, 'swarm/M24'); sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from rpar_build import build                      # noqa: E402
from line_model import poly_str, write_ms         # noqa: E402
import sympy as sp                                # noqa: E402


def pseudo_eliminate(eqs, C, names, par_idx, keep_idx, mode, maxterms=6000000, verbose=True):
    """eliminate kernel variables that occur linearly with a parameter-only coefficient P (x = -R/P, the other
    equations multiplied by powers of P); valid on {P != 0}.  mode 'monomial': only P = c * (monomial in the parameters)."""
    pivots = []; factors = []; npar = set(par_idx)
    while True:
        eqs = [e for e in eqs if e]
        best = None
        for ei, e in enumerate(eqs):
            degs = e.degrees(); d = None
            for j, dj in enumerate(degs):
                if dj != 1 or j in npar or j in keep_idx:
                    continue
                if d is None:
                    d = e.to_dict()
                coef = {}; ok = True
                for m, c in d.items():
                    if m[j] == 1:
                        mm = list(m); mm[j] = 0
                        if any(v and (i not in npar) for i, v in enumerate(mm)):
                            ok = False; break
                        coef[tuple(mm)] = c
                if not ok or not coef:
                    continue
                if mode == 'monomial' and len(coef) != 1:
                    continue
                key = (len(coef), len(d), -j)
                if best is None or key < best[0]:
                    best = (key, ei, j, coef)
        if best is None:
            break
        _, ei, j, coef = best
        e = eqs.pop(ei)
        P = C.from_dict(coef); R = e - P * C.gen(j)
        new = []
        for f in eqs:
            dj = f.degrees()[j]
            if dj == 0:
                new.append(f); continue
            parts = {}
            for m, c in f.to_dict().items():
                mm = list(m); i = mm[j]; mm[j] = 0
                parts.setdefault(i, {})[tuple(mm)] = c
            g = C.constant(0)
            for i, dct in parts.items():
                g += C.from_dict(dct) * (-R) ** i * P ** (dj - i)
            new.append(g)
        pivots.append((names[j], P))
        for g, _k in P.factor()[1]:
            if not any(g == g0 for g0 in factors):
                factors.append(g)
        stripped = []
        for f in new:
            if not f:
                continue
            for g in factors:
                while True:
                    q, r = divmod(f, g)
                    if r:
                        break
                    f = q
            stripped.append(f)
        eqs = stripped
        tot = sum(len(f) for f in eqs)
        if verbose:
            print(json.dumps(dict(eliminated=names[j], pivot=str(P)[:100], equations=len(eqs), terms=tot)), flush=True)
        if tot > maxterms:
            raise RuntimeError('term cap in pseudo-elimination (no conclusion)')
    return eqs, pivots, factors


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,1')
    ap.add_argument('--free', default='h,s,omega')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--test', default='xxy', choices=['phi', 'xxy', 'xxz', 'base'])
    ap.add_argument('--onphi', action='store_true', help='add the equation Phi = 0 (restrict to the helical hypersurface)')
    ap.add_argument('--cguard', action='store_true')
    ap.add_argument('--pseudo', default='monomial', choices=['none', 'monomial', 'all'])
    ap.add_argument('--extra', default='', help='extra polynomial equations in the free parameters, separated by ;, e.g. "s-3*h" (a pivot locus)')
    ap.add_argument('--tag', default='Rs')
    ap.add_argument('--out', default='swarm/M24/cluster/in')
    args = ap.parse_args()
    pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
    ts = time.time()
    M = build(args.stage, pars, free, args.prime, {}, verbose=False)
    C = M.ctx; names = list(M.names)
    eqs = [e for e in M.eqs if e]
    par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
    env = {n: C.gen(names.index(n)) for n in M.free_parameters}
    val = {}
    for key in ('a', 'h', 'k', 'r', 't'):
        e = sp.Poly(sp.sympify(M.physical_low_map[key]), *[sp.Symbol(n) for n in M.free_parameters])
        acc = C.constant(0)
        for powers, coeff in e.terms():
            term = C.constant(M.scalar(str(coeff)))
            for n, pw in zip(M.free_parameters, powers):
                if pw:
                    term *= env[n] ** pw
            acc += term
        val[key] = acc
    a, h, k, r, t = (val[x] for x in ('a', 'h', 'k', 'r', 't'))
    s2 = r + t; Phi = a * h * h - k * (r - h)
    targets = dict(xxy=k * M.chi_xxy - 2 * h * (h * h + k * k), xxz=M.chi_xxz - 2 * (h * h + k * k))
    keep_idx = set()
    if args.test in targets:
        keep_idx = {j for j, d in enumerate(targets[args.test].degrees()) if d > 0 and j not in par_idx}
    print('BUILT', len(eqs), 'equations', sum(len(e) for e in eqs), 'terms', round(time.time() - ts, 1), 's;',
          'target xxy =', str(targets['xxy'])[:200], '; target xxz =', str(targets['xxz'])[:200], flush=True)
    pivots, factors = [], []
    if args.pseudo != 'none':
        eqs, pivots, factors = pseudo_eliminate(eqs, C, names, par_idx, keep_idx, args.pseudo)
    active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
    p1 = str(args.prime - 1)
    es = [poly_str(e, names) for e in eqs] + [poly_str(C.gen(i) * C.gen(j) - 1, names) for i, j in M.pairs]
    vs = []
    es.append(poly_str(s2, names, prefix='T1') + '+' + p1); vs.append('T1')
    used = set(active) | set(par_idx)
    if args.test == 'phi':
        es.append(poly_str(Phi, names, prefix='T2') + '+' + p1); vs.append('T2')
    elif args.test in targets:
        g = targets[args.test]
        if not g:
            print('target identically zero: the statement holds trivially; nothing exported'); return
        es.append(poly_str(g, names, prefix='T') + '+' + p1); vs.append('T')
        used |= {j for j, d in enumerate(g.degrees()) if d > 0}
    if args.onphi:
        es.append(poly_str(Phi, names))
    for item in [v for v in args.extra.split(';') if v]:
        e = sp.Poly(sp.sympify(item), *[sp.Symbol(n) for n in M.free_parameters])
        acc = C.constant(0)
        for powers, coeff in e.terms():
            term = C.constant(M.scalar(str(coeff)))
            for n, pw in zip(M.free_parameters, powers):
                if pw:
                    term *= env[n] ** pw
            acc += term
        es.append(poly_str(acc, names))
    if args.cguard:
        es.append(poly_str(4 * h * h + k * k, names, prefix='T3') + '+' + p1); vs.append('T3')
    gl = []
    for i, g in enumerate(factors):
        if any(g == C.gen(j) for pair in M.pairs for j in pair):
            continue                                  # already a unit (a * ia = 1)
        es.append(poly_str(g, names, prefix=f'G{i}') + '+' + p1); vs.append(f'G{i}'); gl.append(str(g))
    vs += [names[j] for j in sorted(used)][::-1]
    Path(args.out).mkdir(parents=True, exist_ok=True)
    out = f'{args.out}/{args.tag}_p{args.prime}_L{args.stage}_{args.test}.ms'
    write_ms(out, vs, args.prime, es)
    print('EXPORTED', out, 'variables', len(vs), 'equations', len(es), 'terms', sum(len(e) for e in eqs),
          'pivot_guards', gl, 'seconds', round(time.time() - ts, 1), flush=True)


if __name__ == '__main__':
    main()
