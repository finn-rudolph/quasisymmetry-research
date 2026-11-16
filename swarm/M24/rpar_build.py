"""M24: parametric W-line model (R*(9)): X29's ParametricModel (free low parameters protected, exact, no component
lost) + the conditions [x^j] d_y G(x,0,0) = 0 (W = 0 along the symmetry line), over Q (prime 0) or F_p.
Saves the compatibility equations and the level-3 quantities chi_xxy, chi_xxz (the two helicoid targets) as strings.

Helicoid targets (normal form B0 = e_z, k = chi_xz):   chi_xxz = 2 (h^2 + k^2),   chi_xxy = 2 h (h^2 + k^2) / k.

Usage: swarm/sw run M24 swarm/M24/rpar_build.py --stage 9 --pars 1,1,1,1,1 --free h,s,omega --prime 0 --tag hsw
"""
import argparse, json, sys, time
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel            # noqa: E402
from wline_model import dyG_series, chi_coeffs          # noqa: E402


def build(L, pars, free, prime, relations=None, verbose=True, wline=True, lastfull=False):
    M = ParametricModel(L, pars, free, prime, (), rank=False, relations=relations or {})
    M.span = False
    for lev in (1, 2):
        assert not any(M.residual(lev))
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4) and not lastfull
        if lev == 3:
            pass
        M.step(lev, last)
        if lev == 3:
            chi3 = chi_coeffs(M, 3)
            M.chi_xxy = 2 * chi3[(2, 1, 0)]
            M.chi_xxz = 2 * chi3[(2, 0, 1)]
            M.track = [M.chi_xxy, M.chi_xxz]
        if not last and wline:
            M.eqs.append(dyG_series(M, lev - 3)[lev - 3])
            # keep the two targets in step with the substitutions: append them to X temporarily
            n0 = len(M.X)
            M.X = M.X + M.track
            M.eliminate(lev)
            M.track = M.X[n0:]; M.X = M.X[:n0]
        elif last:
            pass
    M.chi_xxy, M.chi_xxz = M.track
    return M


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--pars', default='1,1,1,1,1')
    ap.add_argument('--free', default='h,s,omega')
    ap.add_argument('--prime', type=int, default=0)
    ap.add_argument('--tag', default='rpar')
    ap.add_argument('--relations', default='')
    args = ap.parse_args()
    pars = args.pars.split(','); free = [v for v in args.free.split(',') if v]
    relations = dict(item.split('=', 1) for item in args.relations.split(';') if item)
    ts = time.time()
    M = build(args.stage, pars, free, args.prime, relations)
    names = list(M.names)
    eqs = [e for e in M.eqs if e]
    active = sorted({j for e in eqs for j, d in enumerate(e.degrees()) if d > 0})
    info = dict(stage=args.stage, pars=pars, free=free, prime=args.prime, names=names,
                free_parameters=M.free_parameters, pairs=[[names[a], names[b]] for a, b in M.pairs],
                physical_low_map=M.physical_low_map, active=[names[j] for j in active],
                degrees=[int(e.total_degree()) for e in eqs], terms=[len(e) for e in eqs],
                chi_xxy=str(M.chi_xxy), chi_xxz=str(M.chi_xxz),
                equations=[str(e) for e in eqs], seconds=round(time.time() - ts, 1))
    out = f'swarm/M24/runs/{args.tag}_p{args.prime}_L{args.stage}.json'
    Path(out).write_text(json.dumps(info))
    print('SAVED', out, 'equations', len(eqs), 'active', info['active'], 'total terms', sum(info['terms']),
          'max degree', max(info['degrees'] or [0]), 'seconds', info['seconds'])
    print('chi_xxy =', info['chi_xxy'][:300]); print('chi_xxz =', info['chi_xxz'][:300])


if __name__ == '__main__':
    main()
