"""M61: point cross-checks for the plane statement of chart AN (brief: "pcross at points"), mod p.
Per point (h0, g0):
  pcross (qslib.engines.axis: M35's exporter and elimination, independent of M31's qexp and of M52's core), mode iia,
  s0 = 0, at stage 9 and stage 10 with the nr2 target (Rabinowitsch, nr2 h0 g0 (8h0 + g0) inverted as in
  swarm/M52/engine.py): stage 9 is expected NON-UNIT (338 jets over a generic point: the stage-10 rows decide) and
  stage 10 unit;
  this lane's charts: the PLANE charts AN and B of chart61.py (--ratio 1) specialised at the point with --at (K59: never
  rebuilt at the point), unweighted and with the weights of the cluster request (4,8,2,2,4), each expected [1].
Inputs go to the scratch directory ($M61_SCR); msolve through qslib.msolve (-g 2, exact -l 2 for the pcross legs).
Last updated 2026-11-21 14:05 by M61 (Claude Opus 5.5)
usage: swarm/sw run M61 swarm/M61/pts61.py --pts "a,b;c,d" [--p 65521]
Evidence: mod p at points (CLAIM)."""
import argparse, json, os, subprocess, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from qslib import msolve
from qslib.engines import axis

ap = argparse.ArgumentParser()
ap.add_argument('--pts', required=True)
ap.add_argument('--p', type=int, default=65521)
ap.add_argument('--skip9', type=int, default=0)
A = ap.parse_args()
p = A.p
SCR = os.environ.get('M61_SCR', '/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m61L')
os.makedirs(SCR, exist_ok=True)
PY = sys.executable


def ans(r):
    if not r.answer.ok:
        return 'NO ANSWER: ' + r.answer.reason[:50]
    if r.answer.is_unit:
        return 'unit'
    try:
        return 'NON-UNIT vdim %d' % r.answer.vdim()
    except Exception:  # noqa
        return 'NON-UNIT'


for pt in A.pts.split(';'):
    h, g = (int(x) % p for x in pt.split(','))
    out = {'pt': [h, g], 'p': p}
    t0 = time.time()
    for L in ([10] if A.skip9 else [9, 10]):
        S = axis.axis_system(L=L, par=dict(h0=h, g0=g), p=p, vac=True, mode='iia')
        files = axis.write_axis_inputs(S, SCR, tag='pts61_L%d_%d' % (L, os.getpid()))
        f = files['nr2'].path
        r = msolve.run_msolve(f, timeout=900, mode='g2', threads=2, linalg=2)
        out['pcross_L%d_nr2' % L] = ans(r)
        out['pcross_L%d_sha' % L] = files['nr2'].sha256[:16]
        for w in files.values():
            for x in (w.path, w.path + '.out'):
                if os.path.exists(x):
                    os.remove(x)
    for chart in ('AN', 'B'):
        for kum in ('', 'a2v=4,a3v=8,s1v=2,nr2=2,nr3=4'):
            tag = 'pts61_%s_%s_%d' % (chart, 'k' if kum else 'u', os.getpid())
            cmd = [PY, os.path.join(ROOT, 'swarm', 'M61', 'chart61.py'), '--spec', 'plane', '--chart', chart, '--ratio', '1',
                   '--p', str(p), '--at', 'h0=%d,g0=%d' % (h, g), '--outdir', SCR, '--out', tag]
            if kum:
                cmd += ['--kummer', kum]
            c = subprocess.run(cmd, capture_output=True, text=True)
            line = [x for x in c.stdout.splitlines() if x.startswith('CHART ')]
            if not line:
                out['M52_%s_%s' % (chart, 'k' if kum else 'u')] = 'generator failed: ' + c.stderr[-120:]
                continue
            d = json.loads(line[0][6:])
            r = msolve.run_msolve(d['path'], timeout=900, mode='g2', threads=2, linalg=44 if p > 2 ** 15 else 2)
            out['M52_%s_%s' % (chart, 'k' if kum else 'u')] = '%s (E0 %s)' % (ans(r), d['E0'])
            for x in (d['path'], d['path'] + '.out'):
                if os.path.exists(x):
                    os.remove(x)
    out['seconds'] = round(time.time() - t0, 1)
    print('PTS', json.dumps(out), flush=True)
