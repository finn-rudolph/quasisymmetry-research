"""M22: parametric version of line_model.py.  Zero-strain second jets (a, h, k, r, t = -r) with a chosen subset of
(a, h, omega = r) FREE (k is fixed by scaling), invariant stage-L system + line conditions, exported for msolve with
the Rabinowitsch tests T*alpha_y - 1, T*alpha_z - 1.  Reuses X29's ParametricModel (read-only import).

Coordinates: X29's strain coordinates s = (r+t)/2 (fixed to 0 here), omega = (r-t)/2 = r.
free a  => the chart a != 0 (inverse ia), symbol solved over Q(a) (X27/X29's exact converter).

Usage: swarm/sw run M22 swarm/M22/line_param.py --stage 9 --pars 1,1,1,1,-1 --free h,omega --prime 32003 --tag hw
"""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, 'swarm/X29')
sys.path.insert(0, 'swarm/X13')
sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel        # noqa: E402
from line_model import line_condition, u2_coords, poly_str, write_ms, run_msolve   # noqa: E402


def answer(txt):
    return ''.join(l for l in txt.splitlines() if not l.startswith('#')).replace(' ', '')


def build(L, pars, free, prime, localize=(), rank=False, span=False, verbose=True, cap=3000000):
    M = ParametricModel(L, pars, free, prime, localize, rank=rank, relations={})
    M.span = span
    for lev in (1, 2):
        assert not any(M.residual(lev))
    assert not line_condition(M, 2), 'zero strain required: t = -r'
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        info = M.step(lev, last)
        if lev == 3 and rank:
            M.use_rank_chart()
        if not last:
            M.eqs.append(line_condition(M, lev))
            n = M.eliminate(lev)
            active = sorted({j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0})
            if verbose:
                print(json.dumps(dict(level=lev, after_line=True, equations=len(M.eqs), active=len(active),
                                      substitutions=n, terms=sum(len(e) for e in M.eqs),
                                      Xterms=sum(len(f) for f in M.X))), flush=True)
        if info['terms'] + info['Xterms'] > cap:
            raise RuntimeError('term cap reached at level %d (no conclusion)' % lev)
    return M


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,-1')
    ap.add_argument('--free', default='h,omega')
    ap.add_argument('--localize', default='')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--tag', default='hw')
    ap.add_argument('--rank', action='store_true')
    ap.add_argument('--span', action='store_true')
    ap.add_argument('--seconds', type=int, default=300)
    ap.add_argument('--tests', default='base,ux_110,ux_101')
    ap.add_argument('--keep', action='store_true')
    ap.add_argument('--export', default='', help='directory: write the msolve inputs there and do not solve')
    args = ap.parse_args()
    pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
    ts = time.time()
    M = build(args.stage, pars, free, args.prime, [v for v in args.localize.split(',') if v], args.rank, args.span)
    names = list(M.names)
    u2 = u2_coords(M)
    active = sorted({j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0})
    pairs = [M.ctx.gen(a) * M.ctx.gen(b) - 1 for a, b in M.pairs]
    base = [poly_str(e, names) for e in M.eqs] + [poly_str(e, names) for e in pairs]
    used0 = set(active) | {j for ab in M.pairs for j in ab} | {names.index(n) for n in M.free_parameters}
    info = dict(stage=args.stage, pars=pars, free=free, prime=args.prime, equations=len(M.eqs),
                active=[names[j] for j in active], degrees=sorted(int(e.total_degree()) for e in M.eqs),
                terms=sum(len(e) for e in M.eqs), build_seconds=round(time.time() - ts, 1),
                alpha_y=str(u2['ux_110']), alpha_z=str(u2['ux_101']), pivots=getattr(M, 'pivot_records', [])[:200],
                symbol_denominators=M.symbol_denominators, tests={})
    print('BUILT', {k: info[k] for k in ('equations', 'active', 'degrees', 'terms', 'build_seconds')}, flush=True)
    print('alpha_y =', info['alpha_y'][:300]); print('alpha_z =', info['alpha_z'][:300])
    stem = f'swarm/M22/runs/{args.tag}_p{args.prime}_L{args.stage}'
    for k in [t for t in args.tests.split(',') if t]:
        g = None if k == 'base' else u2[k]
        if g is not None and (not g or g.is_constant()):
            info['tests'][k] = dict(skipped='constant ' + str(g)); continue
        eqs = list(base); used = set(used0)
        if g is not None:
            eqs.append(poly_str(g, names, prefix='T') + '+' + str(args.prime - 1))
            used |= {j for j, d in enumerate(g.degrees()) if d > 0}
        vs = (['T'] if g is not None else []) + [names[j] for j in sorted(used)][::-1]
        if args.export:
            out = f'{args.export}/{args.tag}_p{args.prime}_L{args.stage}_{k}.ms'
            write_ms(out, vs, args.prime, eqs)
            print('EXPORTED', out, 'variables', len(vs), 'equations', len(eqs), flush=True)
            continue
        src = f'{stem}_{k}.ms'
        write_ms(src, vs, args.prime, eqs)
        rc, sec, txt = run_msolve(src, f'{stem}_{k}.answer.txt', args.seconds)
        a = answer(txt)
        info['tests'][k] = dict(returncode=rc, seconds=round(sec, 2), unit=(a in ('[1]:', '[1]')), leading=a[:400],
                                variables=vs)
        print('TEST', k, json.dumps(info['tests'][k])[:700], flush=True)
        if not args.keep:
            Path(src).unlink(missing_ok=True); Path(f'{stem}_{k}.answer.txt').unlink(missing_ok=True)
    Path(stem + '.json').write_text(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
