"""M41: confirm a census point (hit or not) by two further legs.
usage (repository root): python swarm/M41/confirm.py --part iia|i|iib --p P --pt h,g[,s] [--L 10] [--work DIR]
  leg A: census.py, raw route (M31's export, numeric-pivot elimination, msolve via qslib);
  leg B: qslib.engines.axis (M35's engine, independent of M31's exporter) at the same point, msolve via qslib;
  leg C: Singular std (dp) of leg A's system, written from python-flint's printer (no qslib writer, no msolve).
Prints one line per leg and target: unit / NOT (with vdim where msolve gives it) / NOANS.  Evidence: mod p (CLAIM)."""
import sys, os, time, argparse, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import census
from qslib import msolve as qm


def singular_unit(polys, names, p, target, timeout=1800):
    """True if Singular's std of polys (+ target*zt - 1) is {1}; False if not; None on failure."""
    used = sorted({names[i] for f in polys for i, e in enumerate(f.degrees()) if e}, key=names.index)
    vars_ = used + (['zt'] if target else [])
    gens = [str(f).replace(' ', '') for f in polys]
    if target:
        gens.append('zt*%s-1' % target)
    script = ('ring r = %d, (%s), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\n'
              'print(size(G)); print(G[1]);\nprint("END");\nquit;\n' % (p, ','.join(vars_), ',\n'.join(gens)))
    try:
        r = subprocess.run(['Singular', '-q'], input=script, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, 'timeout'
    out = r.stdout.strip().split('\n')
    if r.returncode != 0 or not out or out[-1] != 'END' or '?' in r.stdout:
        return None, r.stdout[-200:]
    return (out[0].strip() == '1' and out[1].strip() == '1'), 'size %s' % out[0].strip()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--part', required=True)
    ap.add_argument('--p', type=int, required=True)
    ap.add_argument('--pt', required=True)
    ap.add_argument('--L', type=int, default=10)
    ap.add_argument('--work', default=None)
    ap.add_argument('--legs', default='ABC')
    a = ap.parse_args(argv)
    pt = tuple(int(x) % a.p for x in a.pt.split(','))
    work = a.work or os.environ.get('TMPDIR', '/tmp')
    C = census.Census(a.part, a.p, a.L, pre=False, work=work, verbose=False)
    red, used = C.system(pt, None)
    if 'A' in a.legs:
        t0 = time.time()
        res = C.decide(red, 'confA')
        print('A census raw route: %s (%d polys, %d vars, %.1fs)' % ({k: v for k, v in res.items()}, len(red),
                                                                     len(used), time.time() - t0), flush=True)
    if 'B' in a.legs:
        from qslib.engines import axis
        t0 = time.time()
        par = dict(zip(C.params, pt))
        S = axis.axis_system(L=a.L, par=par, p=a.p, vac=True, mode=a.part if a.part != 'iib' else 'iib')
        files = axis.write_axis_inputs(S, work, tag='confB_%s_%d_%s' % (a.part, a.p, '_'.join(map(str, pt))))
        out = {}
        for label, info in files.items():
            if a.part != 'i' and label == 'base':
                continue
            r = qm.run_msolve(info.path, timeout=1800, mode='g1', threads=1)
            ans = r.answer
            out[label] = ('NOANS' if not ans.ok else 'unit' if ans.is_unit else
                          'NOT (vdim %s)' % (ans.vdim(),))
        print('B qslib.engines.axis: %s; targets absent from the conditions: %s (%d polys, %.1fs)' % (
            out, S.absent_targets, len(S.polys), time.time() - t0), flush=True)
    if 'C' in a.legs:
        t0 = time.time()
        out = {}
        for tg in (C.targets or (None,)):
            u, info = singular_unit(red, C.names, a.p, tg)
            out[tg or 'base'] = ('unit' if u else 'NOT' if u is False else 'NOANS') + ' (%s)' % info
        print('C Singular std: %s (%.1fs)' % (out, time.time() - t0), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
