"""M41: second engine for a line test: qslib.engines.axis (M35's engine, independent of M31's exporter) on a line with
one symbolic parameter, with a polynomial in that parameter appended (e.g. the lower-stage eliminant from
line_elim.py), and a Rabinowitsch target: is the system [1]?
usage (repository root):
  python swarm/M41/axis_line_test.py --part iia --p 101 --L 10 --fixed h0=0 --sym g0 --append JSON --target nr2
JSON: a line_elim.py record (last line with coeffs at this prime) or {"coeffs": [...]} (low to high degree).
The hypothesis g0 != 0 (and s0 != 0 for part i) is saturated when that parameter is the symbolic one.
Evidence: mod p (CLAIM)."""
import sys, os, time, json, argparse
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
from qslib.engines import axis
from qslib import msolve as qm


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--part', required=True, choices=['iia', 'i', 'iib'])
    ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--fixed', default='h0=0', help='comma-separated param=value')
    ap.add_argument('--sym', default='g0')
    ap.add_argument('--append', default=None)
    ap.add_argument('--target', default=None)
    ap.add_argument('--timeout', type=float, default=3000)
    ap.add_argument('--work', default=None)
    a = ap.parse_args(argv)
    p = a.p
    par = {k: v for k, v in (x.split('=') for x in a.fixed.split(',') if x)}
    par[a.sym] = 'sym'
    t0 = time.time()
    S = axis.axis_system(L=a.L, par=par, p=p, vac=True, mode=a.part)
    names = list(S.names)
    ctx = S.polys[0].context()
    gens = dict(zip(names, ctx.gens()))
    polys = list(S.polys)
    print('axis engine: %s, stage %d, %s, p=%d: %d raw -> %d conditions, targets %s, absent %s (%.1fs)' % (
        a.part, a.L, par, p, S.n_raw, len(polys), S.targets, S.absent_targets, time.time() - t0), flush=True)
    if a.append:
        with open(a.append) as fh:
            recs = [json.loads(x) for x in fh if x.strip()]
        rr = [r for r in recs if r.get('coeffs') and r.get('p', p) == p][-1]
        x = gens[a.sym]
        e = sum((x ** k * (c % p) for k, c in enumerate(rr['coeffs']) if c % p), ctx.from_dict({}))
        polys.append(e)
        print('appended a polynomial of degree %d in %s' % (len(rr['coeffs']) - 1, a.sym), flush=True)
    guards = [gens[a.sym]] if a.sym in ('g0',) or (a.sym == 's0' and a.part == 'i') else []
    work = a.work or os.environ.get('TMPDIR', '/tmp')
    os.makedirs(work, exist_ok=True)
    path = os.path.join(work, 'axline_%s_%d_L%d_%s_%s.ms' % (a.part, p, a.L, a.fixed.replace('=', '').replace(',', '_'),
                                                            a.target or 'base'))
    tg = gens[a.target] if a.target else None
    qm.write_input(path, polys, p, names, guards=guards, target=tg)
    r = qm.run_msolve(path, timeout=a.timeout, mode='g1', threads=1)
    ans = r.answer
    st = 'NOANS: ' + ans.reason[:80] if not ans.ok else 'unit' if ans.is_unit else 'NOT unit (vdim %s)' % (ans.vdim(),)
    print(json.dumps(dict(engine='qslib.engines.axis', part=a.part, p=p, L=a.L, fixed=a.fixed, sym=a.sym,
                          appended=a.append, target=a.target, status=st, seconds=round(r.seconds, 1),
                          rss_mb=(r.max_rss_kb or 0) // 1024)), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
