"""M22 route 4, parametric: X29's ParametricModel (free low parameters protected) + the conditions W = 0 along the
line, pseudo-elimination with parameter-only pivots (see core_param.py), then msolve on
    core + <T1*s - 1> + <T2*Phi - 1> + guards,     Phi = a h^2 - k (r - h)   (the helical hypersurface),
in X29's strain coordinates r = s + omega, t = s - omega.  A unit ideal means: for all parameter values with
s != 0, Phi != 0 and non-zero pivot factors there is no stage-L jet with W = 0 along the line.
With --onlys the Phi guard is dropped (then the answer must be non-unit, and the elimination ideal should be Phi).

Usage: swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free h,s,omega --prime 32003 --tag w3
"""
import argparse, json, sys, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel            # noqa: E402
from wline_model import dyG_series                      # noqa: E402
from core_param import pseudo_eliminate                 # noqa: E402
from line_model import poly_str, write_ms, run_msolve   # noqa: E402
from line_param import answer                           # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,1')
    ap.add_argument('--free', default='h,s,omega')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--tag', default='w3')
    ap.add_argument('--seconds', type=int, default=600)
    ap.add_argument('--onlys', action='store_true')
    ap.add_argument('--nosolve', action='store_true')
    ap.add_argument('--keep', action='store_true')
    ap.add_argument('--export', default='', help='directory: write the msolve input there and do not solve')
    ap.add_argument('--nopseudo', action='store_true',
                    help='skip the pseudo-elimination: more variables, but no pivot loci are excluded')
    ap.add_argument('--cguard', action='store_true',
                    help='add the guard T3*(4h^2+k^2) - 1 (the complex-only exceptional locus found by scan_wlines.py)')
    args = ap.parse_args()
    pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
    L = args.stage; ts = time.time()
    M = ParametricModel(L, pars, free, args.prime, (), rank=False, relations={})
    M.span = False
    C = M.ctx; names = list(M.names)
    for lev in (1, 2):
        assert not any(M.residual(lev))
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        M.step(lev, last)
        if not last:
            M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
            M.eliminate(lev)
    eqs = [e for e in M.eqs if e]
    par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
    print('BUILT', len(eqs), 'equations', round(time.time() - ts, 1), 's', 'terms', sum(len(e) for e in eqs), flush=True)
    if args.nopseudo:
        pivots = []
    else:
        eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, set())
    facs = {}
    for v, P in pivots:
        for g, k in P.factor()[1]:
            facs[str(g)] = g
    active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
    # physical parameters as polynomials
    low = M.physical_low_map                      # strings in the free symbols
    env = {n: C.gen(names.index(n)) for n in M.free_parameters}
    val = {}
    for key in ('a', 'h', 'k', 'r', 't'):
        expr = low[key]
        import sympy as sp
        e = sp.Poly(sp.sympify(expr), *[sp.Symbol(n) for n in M.free_parameters]) if M.free_parameters else None
        acc = C.constant(0)
        for powers, coeff in e.terms():
            term = C.constant(M.scalar(str(coeff)))
            for n, pw in zip(M.free_parameters, powers):
                if pw:
                    term *= env[n] ** pw
            acc += term
        val[key] = acc
    s2 = val['r'] + val['t']                      # 2 s
    Phi = val['a'] * val['h'] ** 2 - val['k'] * (val['r'] - val['h'])
    info = dict(stage=L, pars=pars, free=free, prime=args.prime, equations=len(eqs),
                active=[names[j] for j in active], degrees=sorted(int(e.total_degree()) for e in eqs),
                terms=sum(len(e) for e in eqs), pivots=[(v, str(P)[:200]) for v, P in pivots],
                pivot_factors=sorted(facs), two_s=str(s2), Phi=str(Phi), seconds=round(time.time() - ts, 1), tests={})
    print('CORE', json.dumps({k: info[k] for k in ('equations', 'active', 'degrees', 'terms', 'pivot_factors',
                                                   'two_s', 'Phi', 'seconds')}), flush=True)
    stem = f'swarm/M22/runs/{args.tag}_p{args.prime}_L{L}'
    Path(stem + '.json').write_text(json.dumps(info, indent=1))
    if args.nosolve:
        return
    p1 = str(args.prime - 1)
    es = [poly_str(e, names) for e in eqs] + [poly_str(C.gen(a) * C.gen(b) - 1, names) for a, b in M.pairs]
    es.append(poly_str(s2, names, prefix='T1') + '+' + p1)
    vs = ['T1']
    if not args.onlys:
        es.append(poly_str(Phi, names, prefix='T2') + '+' + p1); vs.append('T2')
    if args.cguard:
        cg = 4 * val['h'] ** 2 + val['k'] ** 2
        es.append(poly_str(cg, names, prefix='T3') + '+' + p1); vs.append('T3')
    for i, (sname, g) in enumerate(sorted(facs.items())):
        es.append(poly_str(g, names, prefix=f'G{i}') + '+' + p1); vs.append(f'G{i}')
    used = set(active) | set(par_idx)
    vs += [names[j] for j in sorted(used)][::-1]
    if args.export:
        out = f'{args.export}/{args.tag}_p{args.prime}_L{L}.ms'
        write_ms(out, vs, args.prime, es)
        print('EXPORTED', out, 'variables', len(vs), 'equations', len(es), flush=True)
        return
    src = f'{stem}.ms'; write_ms(src, vs, args.prime, es)
    rc, sec, txt = run_msolve(src, f'{stem}.answer.txt', args.seconds)
    a = answer(txt)
    info['tests']['main'] = dict(returncode=rc, seconds=round(sec, 2), unit=(a in ('[1]:', '[1]')), leading=a[:500],
                                 variables=vs, onlys=args.onlys)
    print('TEST', json.dumps(info['tests']['main'])[:800], flush=True)
    if not args.keep:
        Path(src).unlink(missing_ok=True); Path(f'{stem}.answer.txt').unlink(missing_ok=True)
    Path(stem + '.json').write_text(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
