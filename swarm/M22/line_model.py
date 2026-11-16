"""M22: invariant vacuum stage-L model over a fixed zero-strain second jet, WITH the line conditions
    d_x^j S_xy (x,0,0) = 0   (zero strain along the symmetry line l = x-axis), j = 0 .. L-3.

Reuses X29's exact exporter class (read-only import; nothing is written outside swarm/M22).
Second jet (a,h,k,r,t) with t = -r:  B0 = e_z, u0 = (0,a,1), Hess chi = [[0,h,k],[h,0,0],[k,0,0]],
Du = [[0,r,ah+k],[t,0,0],[-ah-k,0,0]].

Output: an msolve input for   I_L + <line conditions> + <T*g - 1>   for g in a list of "non-Killing" low
coordinates (the level-3 coefficients of u, i.e. the quadratic part of u; u Killing <=> they vanish, given
zero strain on the line).  A unit ideal for every such g means: every solution of the stage-L system with zero
line strain (over the algebraic closure of F_p, on this second jet) has the quadratic part of u equal to zero.

Run:  swarm/sw run M22 swarm/M22/line_model.py --stage 7 --pars 1,1,1,1,-1 --prime 32003 --tag s0_1
"""
import argparse, json, sys, time, subprocess
from pathlib import Path
sys.path.insert(0, 'swarm/X29')
sys.path.insert(0, 'swarm/X13')
from inv_model import InvariantModel          # noqa: E402
from model import constant_eliminate          # noqa: E402


def ucol(M, lev, comp, mon):
    S = M.S; R = S.R
    key = ('u', lev, comp, R.idx[mon])
    if not hasattr(M, '_colidx'):
        M._colidx = {tuple(c): j for j, c in enumerate(S.cols)}
    return M._colidx[key]


def line_condition(M, lev):
    """coefficient of x^(lev-2) in (d_y u_x + d_x u_y)(x,0,0); uses level-lev unknowns (u of degree lev-1)."""
    j = lev - 2
    cx = M.X[ucol(M, lev, 0, (j, 1, 0))]
    cy = M.X[ucol(M, lev, 1, (j + 1, 0, 0))]
    return cx + (j + 1) * cy


def build(L, pars, prime, line=True, verbose=True, lastfull=False):
    M = InvariantModel(L, pars, prime=prime)
    for lev in (1, 2):
        assert not any(M.residual(lev))
    assert not line_condition(M, 2), 'second jet must have zero strain (t = -r)'
    C = M.ctx
    for lev in range(3, L + 1):
        last = (lev == L and lev >= 4) and not lastfull
        M.step(lev, last)
        if line and not last:
            M.eqs.append(line_condition(M, lev))
            protected = M.invert + [j for ab in M.pairs for j in ab]
            M.eqs, M.X, nsub = constant_eliminate(M.eqs, M.X, C, protected, M.invert, M.pairs)
            if verbose:
                active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
                print(json.dumps(dict(level=lev, after_line=True, equations=len(M.eqs), active=len(active),
                                      substitutions=nsub, terms=sum(len(e) for e in M.eqs))), flush=True)
    return M


def u2_coords(M):
    """the invariant coefficients of the quadratic part of u (level 3)."""
    S = M.S; R = S.R
    out = {}
    for j, c in enumerate(S.cols):
        if c[0] == 'u' and c[1] == 3 and M.cm[j]:
            out[f'u{"xyz"[c[2]]}_{"".join(map(str, R.mons[c[3]]))}'] = M.X[j]
    return out


def write_ms(path, names, prime, eqs):
    Path(path).write_text(','.join(names) + '\n' + str(prime) + '\n' + ',\n'.join(eqs) + '\n')


def poly_str(f, names, prefix=''):
    """expanded string of a flint mpoly, each term optionally multiplied by the variable `prefix`."""
    terms = []
    for m, c in f.to_dict().items():
        t = [str(int(c))] + ([prefix] if prefix else [])
        for n, e in zip(names, m):
            if e == 1:
                t.append(n)
            elif e > 1:
                t.append(f'{n}^{e}')
        terms.append('*'.join(t))
    return '+'.join(terms) if terms else '0'


def run_msolve(src, out, seconds, threads=4):
    cmd = ['taskset', '-c', '12-15', 'timeout', str(seconds), 'msolve', '-f', src, '-o', out, '-t', str(threads), '-g', '1']
    ts = time.time()
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    txt = Path(out).read_text() if Path(out).exists() else ''
    return r.returncode, time.time() - ts, txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=7)
    ap.add_argument('--pars', default='1,1,1,1,-1')
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--tag', default='s0')
    ap.add_argument('--noline', action='store_true')
    ap.add_argument('--seconds', type=int, default=120)
    ap.add_argument('--solve', action='store_true')
    args = ap.parse_args()
    pars = args.pars.split(',')
    ts = time.time()
    M = build(args.stage, pars, args.prime, line=not args.noline)
    C = M.ctx
    names = list(M.names)
    u2 = u2_coords(M)
    W = M.ranktwo()
    active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
    info = dict(stage=args.stage, pars=pars, prime=args.prime, line=not args.noline,
                equations=len(M.eqs), active=[names[j] for j in active],
                degrees=sorted(int(e.total_degree()) for e in M.eqs),
                terms=sum(len(e) for e in M.eqs), build_seconds=time.time() - ts,
                u2={k: str(v) for k, v in u2.items()}, W=str(W))
    stem = f'swarm/M22/runs/{args.tag}_p{args.prime}_L{args.stage}' + ('_noline' if args.noline else '')
    print('u2 coordinates (quadratic part of u):')
    for k, v in u2.items():
        print('  ', k, '=', v)
    print('W =', W)
    print('equations', len(M.eqs), 'active', info['active'], 'degrees', info['degrees'])
    results = {}
    if args.solve:
        base = [poly_str(e, names) for e in M.eqs]
        # variables that appear anywhere
        tests = {'base': None}
        for k, v in u2.items():
            if v and not v.is_constant():
                tests[k] = v
        tests['W'] = W
        for k, g in tests.items():
            eqs = list(base)
            used = set(active)
            if g is not None:
                eqs.append(poly_str(g, names, prefix='T') + '+' + str(args.prime - 1))
                used |= set(j for j, d in enumerate(g.degrees()) if d > 0)
            vs = (['T'] if g is not None else []) + [names[j] for j in sorted(used)][::-1]
            src = f'{stem}_{k}.ms'
            write_ms(src, vs, args.prime, eqs)
            rc, sec, txt = run_msolve(src, f'{stem}_{k}.answer.txt', args.seconds)
            unit = txt.strip().replace('\n', '').replace(' ', '') in ('[1]:', '[1]', '[1]:[1]')
            results[k] = dict(returncode=rc, seconds=round(sec, 2), unit=unit, answer_head=txt[:200])
            print('TEST', k, results[k], flush=True)
    info['tests'] = results
    Path(stem + '.json').write_text(json.dumps(info, indent=1))


if __name__ == '__main__':
    main()
