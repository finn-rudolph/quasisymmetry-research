"""M22: parametric base case.  Build X29's ParametricModel (free low parameters protected) with the zero-strain line
conditions, then eliminate kernel variables that occur linearly with a coefficient P in F_p[parameters] by
PSEUDO-substitution (x = -R/P, equations multiplied by powers of P; exact polynomial arithmetic).  The pivots P are
recorded: the reduced system is equivalent to the original one on {all P != 0}.  Then msolve on
    core + <T*alpha - 1> + <T_i*P_i - 1 for the distinct irreducible factors P_i of the pivots>.
A unit ideal means: for all parameter values (in the algebraic closure of F_p) with every P_i != 0, every stage-L
line jet has alpha = 0.  The loci P_i = 0 must be treated separately (rerun with that relation imposed).

Usage: swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,1,1,1,-1 --free h,omega --prime 32003 --tag hw
"""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_param import build, answer
from line_model import u2_coords, poly_str, write_ms, run_msolve


def pseudo_eliminate(eqs, targets, C, names, par_idx, keep_idx, verbose=True, maxterms=4000000):
    """eliminate variables linear with parameter-only coefficient. returns eqs, targets (with multipliers), pivots"""
    pivots = []
    factors = []
    npar = set(par_idx)
    while True:
        eqs = [e for e in eqs if e]
        best = None
        for ei, e in enumerate(eqs):
            degs = e.degrees()
            d = None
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
                if ok and coef:
                    key = (len(coef), len(d), -j)
                    if best is None or key < best[0]:
                        best = (key, ei, j, coef)
        if best is None:
            break
        _, ei, j, coef = best
        e = eqs.pop(ei)
        P = C.from_dict(coef)
        R = e - P * C.gen(j)                 # e = P x_j + R
        new = []
        for f in eqs:
            dj = f.degrees()[j]
            if dj == 0:
                new.append(f); continue
            # f = sum_i f_i x_j^i  ->  sum_i f_i (-R)^i P^(dj-i)
            parts = {}
            for m, c in f.to_dict().items():
                mm = list(m); i = mm[j]; mm[j] = 0
                parts.setdefault(i, {})[tuple(mm)] = c
            g = C.constant(0)
            for i, dct in parts.items():
                g += C.from_dict(dct) * (-R) ** i * P ** (dj - i)
            new.append(g)
        pivots.append((names[j], P))
        # strip the content in the irreducible factors of the pivots seen so far (valid on {pivots != 0})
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
            print(json.dumps(dict(eliminated=names[j], pivot=str(P)[:120], equations=len(eqs), terms=tot)), flush=True)
        if tot > maxterms:
            raise RuntimeError('term cap in pseudo-elimination (no conclusion)')
    return eqs, pivots


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,-1')
    ap.add_argument('--free', default='h,omega')
    ap.add_argument('--localize', default='')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--tag', default='core')
    ap.add_argument('--seconds', type=int, default=600)
    ap.add_argument('--tests', default='ux_110,ux_101')
    ap.add_argument('--keep', action='store_true')
    ap.add_argument('--nosolve', action='store_true')
    ap.add_argument('--export', default='', help='directory: write the msolve inputs there and do not solve')
    args = ap.parse_args()
    pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
    ts = time.time()
    M = build(args.stage, pars, free, args.prime, [v for v in args.localize.split(',') if v], False, False, verbose=False)
    C = M.ctx; names = list(M.names)
    u2 = u2_coords(M)
    par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
    keep_idx = {j for k in ('ux_110', 'ux_101') for j, d in enumerate(u2[k].degrees()) if d > 0}
    eqs = [e for e in M.eqs if e]
    print('BUILT', len(eqs), 'equations', round(time.time() - ts, 1), 's; alpha_y =', u2['ux_110'], '; alpha_z =', u2['ux_101'], flush=True)
    eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, keep_idx)
    # distinct irreducible factors of the pivots
    facs = {}
    for v, P in pivots:
        for g, k in P.factor()[1]:
            facs[str(g)] = g
    active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
    info = dict(stage=args.stage, pars=pars, free=free, prime=args.prime, equations=len(eqs),
                active=[names[j] for j in active], degrees=sorted(int(e.total_degree()) for e in eqs),
                terms=sum(len(e) for e in eqs), pivots=[(v, str(P)) for v, P in pivots], pivot_factors=sorted(facs),
                seconds=round(time.time() - ts, 1), tests={})
    print('CORE', json.dumps({k: info[k] for k in ('equations', 'active', 'degrees', 'terms', 'pivot_factors', 'seconds')}), flush=True)
    stem = f'swarm/M22/runs/{args.tag}_p{args.prime}_L{args.stage}'
    Path(stem + '.json').write_text(json.dumps(info, indent=1))
    if args.nosolve:
        return
    base = [poly_str(e, names) for e in eqs] + [poly_str(C.gen(a) * C.gen(b) - 1, names) for a, b in M.pairs]
    guards = []
    for i, (s, g) in enumerate(sorted(facs.items())):
        guards.append((f'G{i}', poly_str(g, names, prefix=f'G{i}') + '+' + str(args.prime - 1)))
    for k in [t for t in args.tests.split(',') if t]:
        g = u2[k]
        es = list(base) + [poly_str(g, names, prefix='T') + '+' + str(args.prime - 1)] + [q for _, q in guards]
        used = set(active) | set(par_idx) | {j for j, d in enumerate(g.degrees()) if d > 0}
        vs = ['T'] + [n for n, _ in guards] + [names[j] for j in sorted(used)][::-1]
        if args.export:
            out = f'{args.export}/{args.tag}_p{args.prime}_L{args.stage}_{k}.ms'
            write_ms(out, vs, args.prime, es)
            print('EXPORTED', out, 'variables', len(vs), 'equations', len(es), flush=True)
            continue
        src = f'{stem}_{k}.ms'; write_ms(src, vs, args.prime, es)
        rc, sec, txt = run_msolve(src, f'{stem}_{k}.answer.txt', args.seconds)
        a = answer(txt)
        info['tests'][k] = dict(returncode=rc, seconds=round(sec, 2), unit=(a in ('[1]:', '[1]')), leading=a[:300], variables=vs)
        print('TEST', k, json.dumps(info['tests'][k])[:600], flush=True)
        if not args.keep:
            Path(src).unlink(missing_ok=True); Path(f'{stem}_{k}.answer.txt').unlink(missing_ok=True)
        Path(stem + '.json').write_text(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
