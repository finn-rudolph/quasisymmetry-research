"""M26: evidence for the finite statement (S0) of the document (stage 9, formulation J):
    every invariant stage-9 jet with a k != 0, zero strain along the line AND W = 0 along the line has alpha_y = alpha_z = 0.

Uses M22's model builder (read-only import of swarm/M22/wline_model.py: X29's exporter + both line conditions,
`build(L, pars, prime, wline='all', sline=True)`), writes msolve inputs to a scratch directory and results to
swarm/M26/audit/.  For each zero-strain second jet (a,h,k,r,-r):
    base  : is there any jet with both line conditions?  (unit = no jet: (S0) holds vacuously on the slice)
    ux_110, ux_101 : Rabinowitsch tests T*alpha - 1 for the coefficients of xy and xz in u_x (unit = alpha vanishes).
Usage: swarm/sw run M26 swarm/M26/audit/s0_sweep.py --prime 32003 --scratch <dir> [--slices "a,h,k,r;..."]
(msolve is called with taskset -c 0-3; do not run this under a small ulimit -v: use SW_MEM_GB=6 or call python directly.)
"""
import argparse, json, os, subprocess, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from wline_model import build            # noqa: E402
from line_model import u2_coords, poly_str, write_ms    # noqa: E402

DEFAULT = [
    # (a,h,k,r), t = -r.            comment
    ('1,-3,1,-2', 'axisymmetric non-helicoid family (d=R=q=1, q\'=2): jets exist, Phi = 8'),
    ('1,1,1,2', 'helical hypersurface Phi = 0 (Killing witness)'),
    ('2,1,1,3', 'helical hypersurface Phi = 0'),
    ('1/2,2,1,4', 'helical hypersurface Phi = 0'),
    ('-1,1,1,0', 'helical hypersurface Phi = 0'),
    ('1,0,1,0', 'helical hypersurface, umbilic h = 0'),
    ('1,1,1,1', 'generic zero-strain second jet'),
    ('2,-1,1,3', 'generic'),
    ('1/2,3,1,-2', 'generic'),
    ('3,1/2,1,2/3', 'generic'),
    ('-2,1,1,5', 'generic'),
    ('1,2,1,-1', 'generic'),
    ('1,0,1,1', 'umbilic h = 0, off the hypersurface'),
    ('2,0,1,-3', 'umbilic h = 0, off the hypersurface'),
]


def msolve(src, seconds, threads=4):
    out = src + '.out'
    if os.path.exists(out):
        os.remove(out)
    t0 = time.time()
    r = subprocess.run(['taskset', '-c', '0-3', 'timeout', str(seconds), 'msolve', '-g', '2', '-t', str(threads), '-f', src, '-o', out],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    txt = open(out).read() if os.path.exists(out) else ''
    body = ''.join(l for l in txt.splitlines() if not l.startswith('#')).replace(' ', '')
    return r.returncode, round(time.time() - t0, 1), body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stage', type=int, default=9)
    ap.add_argument('--prime', type=int, default=32003)
    ap.add_argument('--scratch', required=True)
    ap.add_argument('--slices', default='')
    ap.add_argument('--seconds', type=int, default=600)
    ap.add_argument('--tag', default='s0_sweep')
    A = ap.parse_args()
    slices = [(s, '') for s in A.slices.split(';')] if A.slices else DEFAULT
    results = []
    for spec, comment in slices:
        a, h, k, r = spec.split(',')
        t = r[1:] if r.startswith('-') else ('-' + r if r != '0' else '0')
        pars = [a, h, k, r, t]
        ts = time.time()
        M = build(A.stage, pars, A.prime, 'all', True, verbose=False)
        names = list(M.names)
        u2 = u2_coords(M)
        eqs = [e for e in M.eqs if e]
        const = [e for e in eqs if e.is_constant()]
        active = sorted(set(j for e in eqs for j, dg in enumerate(e.degrees()) if dg > 0))
        rec = dict(pars=pars, comment=comment, equations=len(eqs), active=[names[j] for j in active],
                   build_seconds=round(time.time() - ts, 1), tests={})
        base = [poly_str(e, names) for e in eqs]
        for test in ('base', 'ux_110', 'ux_101'):
            if const:
                rec['tests'][test] = 'unit (non-zero constant equation)'
                continue
            g = None if test == 'base' else u2.get(test)
            if test != 'base' and (g is None or not g):
                rec['tests'][test] = 'target identically zero'
                continue
            if g is not None and g.is_constant():
                rec['tests'][test] = 'TARGET IS A NON-ZERO CONSTANT %s' % g
                continue
            es = list(base); used = set(active)
            if g is not None:
                es.append(poly_str(g, names, prefix='T') + '+' + str(A.prime - 1))
                used |= {j for j, dg in enumerate(g.degrees()) if dg > 0}
            vs = (['T'] if g is not None else []) + [names[j] for j in sorted(used)][::-1]
            if not vs:
                vs = ['dummy']
            src = os.path.join(A.scratch, '%s_%s.ms' % (A.tag, test))
            write_ms(src, vs, A.prime, es)
            rc, sec, body = msolve(src, A.seconds)
            unit = body in ('[1]:', '[1]')
            rec['tests'][test] = ('unit' if unit else 'NON-UNIT ' + body[:160]) + ' (rc %d, %.1f s)' % (rc, sec)
        results.append(rec)
        print(json.dumps(rec), flush=True)
    out = 'swarm/M26/audit/%s_L%d_p%d.json' % (A.tag, A.stage, A.prime)
    with open(out, 'w') as fh:
        json.dump(results, fh, indent=1)
    print('WROTE', out)


if __name__ == '__main__':
    main()
