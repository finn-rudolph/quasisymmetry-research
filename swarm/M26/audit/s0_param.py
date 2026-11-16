"""M26: the finite statement (S0) with SYMBOLIC second-jet parameters (formulation J, X29's ParametricModel, M22's
line conditions and pseudo-elimination; all imported read-only).

(S0), stage L: an invariant stage-L jet with a k != 0, zero strain along the line and W = 0 along the line has
alpha_y = alpha_z = 0.   Zero strain at the point: t = -r, i.e. s = 0, omega = r in X29's strain coordinates.

The script builds the model with both line conditions at every level below L, eliminates kernel variables that occur
linearly with a parameter-only pivot (pseudo-substitution; the pivots are guards and are printed), and prints the
remaining core.  With --analyse it factorises every core equation and reports the common structure.
Usage: swarm/sw run M26 swarm/M26/audit/s0_param.py --pars 1,1,1,1,-1 --free h,omega --prime 32003
       (--prime 0 for exact rational arithmetic)
"""
import argparse, json, os, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel            # noqa: E402
from wline_model import dyG_series                      # noqa: E402
from core_param import pseudo_eliminate                 # noqa: E402
from line_model import line_condition, u2_coords        # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,-1')
    ap.add_argument('--free', default='h,omega')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--nostrain', action='store_true', help='impose only W = 0 along the line')
    ap.add_argument('--out', default='')
    ap.add_argument('--solve', default='', help='scratch directory: run the msolve tests there (needs --prime > 0)')
    ap.add_argument('--export', default='', help='directory: write the msolve inputs of the two tests there and stop')
    ap.add_argument('--seconds', type=int, default=900)
    ap.add_argument('--noguards', action='store_true', help='do not add the pivot guards to the msolve tests')
    ap.add_argument('--quiet', action='store_true')
    ap.add_argument('--cguard', action='store_true', help='add the guard Gc*(4h^2+1) - 1 (k = 1): the complex locus 4h^2 + k^2 = 0')
    ap.add_argument('--nopseudo', action='store_true', help='skip the pseudo-elimination: no pivot locus is excluded')
    A = ap.parse_args()
    pars = A.pars.split(','); free = [v for v in A.free.split(',') if v]
    L = A.stage; ts = time.time()
    M = ParametricModel(L, pars, free, A.prime, (), rank=False, relations={})
    M.span = False
    C = M.ctx; names = list(M.names)
    for lev in (1, 2):
        assert not any(M.residual(lev))
    if not A.nostrain:
        assert not line_condition(M, 2), 'zero strain required: t = -r'
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4)
        M.step(lev, last)
        if not last:
            if not A.nostrain:
                M.eqs.append(line_condition(M, lev))
            M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
            M.eliminate(lev)
        act = sorted({j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0})
        print(json.dumps(dict(level=lev, equations=len([e for e in M.eqs if e]), active=[names[j] for j in act],
                              terms=sum(len(e) for e in M.eqs), seconds=round(time.time() - ts, 1))), flush=True)
    u2 = u2_coords(M)
    par_idx = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
    keep_idx = {j for k in ('ux_110', 'ux_101') for j, d in enumerate(u2[k].degrees()) if d > 0}
    eqs = [e for e in M.eqs if e]
    print('alpha_y (ux_110) =', str(u2['ux_110'])[:300])
    print('alpha_z (ux_101) =', str(u2['ux_101'])[:300])
    print('low map:', M.physical_low_map, 'free parameters:', M.free_parameters, 'pairs:', [(names[a], names[b]) for a, b in M.pairs])
    if A.nopseudo:
        pivots = []
    else:
        eqs, pivots = pseudo_eliminate(eqs, None, C, names, par_idx, keep_idx, verbose=False)
    facs = {}
    for v, P in pivots:
        for g, k in P.factor()[1]:
            facs[str(g)] = g
    active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
    nonpar = [j for j in active if j not in par_idx]
    print('CORE', json.dumps(dict(equations=len(eqs), active=[names[j] for j in active],
                                  kernel_variables=[names[j] for j in nonpar],
                                  degrees=sorted(int(e.total_degree()) for e in eqs), terms=sum(len(e) for e in eqs),
                                  pivot_factors=sorted(facs), seconds=round(time.time() - ts, 1))), flush=True)
    # structure: factorise each equation; report the factors that involve kernel variables
    common = None
    for i, e in enumerate(eqs):
        cst, fl = e.factor()
        kern = []; parf = []
        for g, mlt in fl:
            dg = g.degrees()
            if any(dg[j] for j in nonpar):
                kern.append((str(g) if len(g) < 12 else '<%d terms, degrees %s>' % (len(g), {names[j]: dg[j] for j in nonpar if dg[j]}), mlt))
            else:
                parf.append((str(g) if len(g) < 12 else '<parameter factor, %d terms>' % len(g), mlt))
        kset = {k for k, m in kern}
        common = kset if common is None else (common & kset)
        if i < 40 and not A.quiet:
            print('  eq %2d: %d terms; kernel factors %s; parameter factors %s' % (i, len(e), kern, parf), flush=True)
    print('COMMON kernel factors of all core equations:', sorted(common) if common is not None else None)
    if A.export and not A.solve:
        A.solve = A.export
    if A.solve:
        import subprocess
        from line_model import poly_str, write_ms
        base = [poly_str(e, names) for e in eqs] + [poly_str(C.gen(a) * C.gen(b) - 1, names) for a, b in M.pairs]
        guards = []
        if not A.noguards:
            for i, (sname, g) in enumerate(sorted(facs.items())):
                guards.append(('G%d' % i, poly_str(g, names, prefix='G%d' % i) + '+' + str(A.prime - 1)))
        tag = 's0par_' + '_'.join(pars).replace('/', 'o').replace('-', 'm') + '_' + ''.join(free)
        for test in ('ux_110', 'ux_101'):
            g = u2[test]
            if not g:
                print('TEST', test, 'target identically zero'); continue
            es = list(base) + [poly_str(g, names, prefix='T') + '+' + str(A.prime - 1)] + [q for _, q in guards]
            used = set(active) | set(par_idx) | {j for j, d in enumerate(g.degrees()) if d > 0}
            parnames = [names[j] for j in sorted(set(par_idx))]
            extra = []
            if A.cguard:
                es.append('4*Gc*h^2+1*Gc+%d' % (A.prime - 1))
                extra = ['Gc']
            vs = ['T'] + extra + [n for n, _ in guards] + [names[j] for j in sorted(used) if names[j] not in parnames][::-1] + parnames
            src = os.path.join(A.solve, '%s_%s_p%d.ms' % (tag, test, A.prime))
            write_ms(src, vs, A.prime, es)
            if A.export:
                print('EXPORTED', src, 'variables', len(vs), 'of which parameters (last)', len(parnames),
                      'equations', len(es), '; eliminate to the parameters with: msolve -e', len(vs) - len(parnames), flush=True)
                continue
            out = src + '.out'
            if os.path.exists(out):
                os.remove(out)
            t0 = time.time()
            r = subprocess.run(['taskset', '-c', '0-3', 'timeout', str(A.seconds), 'msolve', '-g', '2', '-t', '4', '-f', src, '-o', out],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            txt = open(out).read() if os.path.exists(out) else ''
            body = ''.join(l for l in txt.splitlines() if not l.startswith('#')).replace(' ', '')
            print('TEST', test, 'guards', [str(q) for q in sorted(facs)] if guards else 'none', 'variables', vs,
                  '->', 'UNIT' if body in ('[1]:', '[1]') else ('NON-UNIT ' + body[:600] if body else 'NO ANSWER'),
                  '(rc %d, %.1f s)' % (r.returncode, time.time() - t0), flush=True)
    if A.out:
        with open(A.out, 'w') as fh:
            json.dump(dict(pars=pars, free=free, prime=A.prime, stage=L, names=names,
                           core=[str(e) for e in eqs], pivots=[(v, str(P)) for v, P in pivots],
                           alpha_y=str(u2['ux_110']), alpha_z=str(u2['ux_101'])), fh)
        print('WROTE', A.out)


if __name__ == '__main__':
    main()
