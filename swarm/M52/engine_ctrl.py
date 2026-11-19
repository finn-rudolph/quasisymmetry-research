"""M52: the planted control set (chart B of the stage-9 conditions on g0 = 6) seen by M35's pcross, pointwise.

Last updated 2026-11-19 10:38 by M52 (Claude Opus 5.5)
usage: swarm/sw run M52 swarm/M52/engine_ctrl.py --p 113 --g0 6 --h0 32,43,52,92,1,2,3
At each point: pcross stage-9 conditions (qslib.engines.axis, its own exporter and elimination; s1 eliminated as
num/pivot) + pivot * L (L translated by s1 -> num/pivot), inverse zt * nr2 * g0 * (8h0 + g0) * (pcross guards) - 1;
msolve -g 2.  NON-UNIT = a planted point.  The lane's pipeline (chart.py + Singular) and M41's census found the
planted h0 = 32, 43, 52, 92 at p = 113 (NOTES.md).  Each point in a fresh process (python-flint contexts accumulate).
"""
import argparse, json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

ap = argparse.ArgumentParser()
ap.add_argument('--p', type=int, default=113)
ap.add_argument('--g0', default='6')
ap.add_argument('--h0', required=True)
ap.add_argument('--one', default='')
A = ap.parse_args()

if A.one:
    from qslib import msolve
    from qslib.engines import axis
    h, g, p = (int(x) for x in A.one.split(','))
    S = axis.axis_system(L=9, par=dict(h0=h, g0=g), p=p, vac=True, mode='iia')
    names = list(S.names)
    ctx = S.polys[0].context()
    gen = dict(zip(names, ctx.gens()))
    _, num, piv = [e for e in S.eliminated if e[0] == 's1'][0]
    nr2 = gen['nr2']
    Lp = (64 * h**3 * nr2 - 36 * h**2 * g * nr2 - 3 * h * g**2 * nr2 - 96 * h * nr2**2 - 8 * g * nr2**2 - 4 * h * nr2) * piv \
         - h * g * num
    guard = nr2 * ((h * g * (8 * h + g)) % p)
    for q in S.guards:
        guard = guard * q
    used = [n for i, n in enumerate(names) if any(f.degrees()[i] for f in S.polys + [Lp, guard])]
    path = os.path.join(ROOT, 'swarm', 'M52', 'work', 'engctrl_%d_%d_%d.ms' % (p, h, g))
    msolve.write_input(path, S.polys + [Lp], p, used, target=guard, aux_last=True)
    r = msolve.run_msolve(path, timeout=600, mode='g2', threads=2)
    a = r.answer
    out = 'unit' if (a.ok and a.is_unit) else (('NON-UNIT vdim %s' % a.vdim()) if a.ok else 'NO ANSWER ' + a.reason[:60])
    print('PT', json.dumps(dict(p=p, h0=h, g0=g, answer=out, seconds=round(r.seconds, 2))), flush=True)
    for x in (path, path + '.out'):
        if os.path.exists(x):
            os.remove(x)
    sys.exit(0)

for h in A.h0.split(','):
    r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--one', '%s,%s,%d' % (h, A.g0, A.p), '--h0', 'x'],
                       capture_output=True, text=True)
    line = [l for l in r.stdout.splitlines() if l.startswith('PT ')]
    print(line[0] if line else 'PT h0=%s FAILED %s' % (h, r.stderr[-300:]), flush=True)
