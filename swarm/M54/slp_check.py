# Last updated 2026-11-19 10:23 by M54
"""Run M31's two SLP checkers on a certificate with the full output read, plus negative controls.

1. swarm/M31/slp_verify.py (python-flint) on SLP;
2. swarm/M31/slp2singular.py SLP --keep, then the kept Singular script rerun from a FILE through singrun.py (wall-clock
   and RSS guard) with the FULL output scanned: any Singular error line ('?'), any 'FAIL', or a missing
   'SINGULAR SLP VERIFIED' counts as failure (slp2singular itself pipes the script through stdin and shows 8 lines);
3. --controls: two faulted copies (one multiplier coefficient + 1 in the step that produces the last claimed element;
   one claim coefficient + 1); both checkers must reject each.
usage: slp_check.py SLP [--controls]      (repository root, under swarm/sw run; M31_CORES is set to this lane's cores)"""
import sys, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from singrun import run as singrun
os.environ.setdefault('M31_CORES', '4-7')
PY = sys.executable


def flint_check(path):
    r = subprocess.run([PY, os.path.join(ROOT, 'swarm/M31/slp_verify.py'), path, '--quiet'], capture_output=True, text=True)
    return r.returncode == 0, (r.stderr.strip().split('\n') or [''])[-1][:200]


def singular_check(path):
    r = subprocess.run([PY, os.path.join(ROOT, 'swarm/M31/slp2singular.py'), path, '--keep'], capture_output=True, text=True)
    spath = path + '.sing'
    if not os.path.exists(spath):
        return False, 'no script (%s)' % r.stderr.strip()[-200:]
    out = path + '.sing.out'
    rc, el, peak, why = singrun(spath, out, 1800, 2.8)
    txt = open(out).read().split('\n')
    errs = [l for l in txt if l.lstrip().startswith('?')]
    fails = [l for l in txt if 'FAIL' in l]
    ok = rc == 0 and not why and not errs and not fails and any(l.startswith('SINGULAR SLP VERIFIED') for l in txt)
    os.remove(spath)
    os.remove(out)
    return ok, '%s; %d lines, %d error lines, %d FAIL lines, %.1f s, %.2f GB%s' % (
        [l for l in txt if l.startswith('SINGULAR SLP')][:1], len(txt), len(errs), len(fails), el, peak,
        ' KILLED %s' % why if why else '')


def fault(path, kind):
    lines = open(path).read().split('\n')
    claims = [i for i, l in enumerate(lines) if l.startswith('CLAIM ')]
    if kind == 'claim':
        i = claims[-1]
    else:
        k = lines[claims[-1]].split()[1]
        st = [i for i, l in enumerate(lines) if l.startswith('STEP %s ' % k)][0]
        i = st + 1
        assert lines[i].startswith('T ')
    m = re.search(r'(\d+)\*', lines[i])
    lines[i] = lines[i][:m.start(1)] + str(int(m.group(1)) + 1) + lines[i][m.end(1):]
    bad = path.replace('.slp', '.fault_%s.slp' % kind)
    open(bad, 'w').write('\n'.join(lines))
    return bad, i + 1


if __name__ == '__main__':
    slp = sys.argv[1]
    ok1, msg1 = flint_check(slp)
    print('flint  (slp_verify.py):   %s %s' % ('VERIFIED' if ok1 else 'FAILED', '' if ok1 else msg1))
    ok2, msg2 = singular_check(slp)
    print('Singular (slp2singular):  %s  %s' % ('VERIFIED' if ok2 else 'FAILED', msg2))
    allok = ok1 and ok2
    if '--controls' in sys.argv:
        for kind in ('multiplier', 'claim'):
            bad, ln = fault(slp, kind)
            f1, m1 = flint_check(bad)
            f2, m2 = singular_check(bad)
            det = (not f1) and (not f2)
            print('control (%s coefficient + 1, line %d): flint %s, Singular %s -> %s' % (
                kind, ln, 'accepted' if f1 else 'rejected (%s)' % m1, 'accepted' if f2 else 'rejected (%s)' % m2,
                'DETECTED' if det else 'NOT DETECTED'))
            allok = allok and det
            os.remove(bad)
    print('RESULT: %s' % ('SLP VERIFIED BY BOTH CHECKERS%s' % (', controls detected' if '--controls' in sys.argv else '')
                          if allok else 'FAILED'))
    sys.exit(0 if allok else 1)
