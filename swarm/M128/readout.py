r"""M128 read-out of Job S: is every point of V_sigma a symmetric Killing point?

For each configuration TAG = s<seed>_p<p>_K<K>_g<w> (inputs from swarm/M128/gen_jobS.py) it reads the msolve answers
in DIR, named <TAG>_<kind>.ms.answer (as qslib/cluster/gen_solve.sh writes them) or <TAG>_<kind>.answer:
  kill : Fix /\ {KC1..KC4}, guard           -> n = vdim (the symmetric Killing points of Fix, with multiplicity) x w
  ctl  : main + KC1..KC4                     -> positive control: zero-dimensional and vdim(ctl) == vdim(kill) > 0.
         Since ctl's ideal contains kill's, equal vdims mean equal ideals: every symmetric Killing point lies on
         V_sigma (the construction of N_2..N_K is consistent with the Killing solutions).
  rab  : main + Rabinowitsch target T = sum c_i KC_i (run with -l 44)
         [1]  -> T vanishes on every point of V_sigma (over the algebraic closure of F_p): every point is a symmetric
                 Killing point, except with probability <= (number of components)/p over the random c_i (a non-Killing
                 component on which this particular combination vanishes); the two primes use the same integers c_i.
         other basis under -l 44 -> not sound; a non-Killing candidate: rerun exact (-l 2) to read it.
  main : N_2..N_K, guard (exact -l 2, -g 2; optional) -> dimension and vdim of V_sigma (vdim / w: the guard weight w
         multiplies vdim by w, qslib/README.md "Weighted inputs"); with rab = [1] it must be zero-dimensional with
         vdim(main) >= vdim(kill) (a cross-check); vdim(main)/vdim(kill) = the mean multiplicity of the Killing points.

Usage:  python swarm/M128/readout.py DIR TAG [TAG ...] [--rab KIND] [--ctl KIND] [--main KIND]
        (--rab ctlrab / kill3rab: the known-answer tests of this script; see swarm/M128/result.md)
Prints a verdict per TAG and an overall verdict. Exit status: 0 = every TAG has a verdict (either way); 1 = a control
failed or the answers contradict each other; 3 = no verdict (an answer is missing or msolve gave no answer).
"""
import argparse, itertools, os, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from qslib import msolve

ap = argparse.ArgumentParser()
ap.add_argument('dir')
ap.add_argument('tags', nargs='+')
ap.add_argument('--rab', default='rab', help='kind read as the Rabinowitsch run (default rab)')
ap.add_argument('--ctl', default='ctl', help='kind read as the positive control (default ctl)')
ap.add_argument('--main', default='main', help='kind read as the exact run of V_sigma (default main)')
args = ap.parse_args()


def read(tag, kind):
    for name in ('%s_%s.ms.answer' % (tag, kind), '%s_%s.answer' % (tag, kind)):
        path = os.path.join(args.dir, name)
        if os.path.exists(path):
            return path, msolve.read_answer(path)
    return None, None


def krull_dim(lms, variables):
    """Dimension of the ideal from its leading monomials: the largest set of variables that no leading monomial is
    supported in (the standard monomials then contain all monomials in them)."""
    supp = []
    for m in lms:
        s = set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*', m))
        supp.append(s)
        if not s:          # a constant: the unit ideal
            return -1
    for r in range(len(variables), -1, -1):
        for S in itertools.combinations(variables, r):
            if not any(s <= set(S) for s in supp):
                return r
    return -1


def describe(ans):
    if not ans.ok:
        return 'NO ANSWER (%s)' % ans.reason, None, None
    if ans.is_unit:
        return '[1]', -1, 0
    lms = ans.leading_monomials()
    d = krull_dim(lms, ans.variables)
    v = ans.vdim()
    return 'basis, %d elements, dimension %d, vdim %s' % (len(lms), d, v), d, v


overall = []
for tag in args.tags:
    mt = re.search(r'_g(\d+)$', tag)
    w = int(mt.group(1)) if mt else 1
    print('== %s (guard weight %d)' % (tag, w))
    res = {}
    for kind in ('kill', args.ctl, args.main, args.rab):
        path, ans = read(tag, kind)
        if ans is None:
            print('   %-8s missing' % kind)
            res[kind] = None
            continue
        txt, d, v = describe(ans)
        print('   %-8s %s  [%s, mode %s, variables %s]' % (kind, txt, os.path.basename(path), ans.mode,
                                                         ','.join(ans.variables) if ans.ok else '-'))
        res[kind] = (ans, d, v)
    # positive control
    kill, ctl, main, rab = res['kill'], res[args.ctl], res[args.main], res[args.rab]
    status = 'verdict'
    if kill is None or ctl is None or not kill[0].ok or not ctl[0].ok:
        control = 'NO CONTROL (kill or ctl missing or without answer)'
        status = 'none'
    elif kill[1] == 0 and ctl[1] == 0 and kill[2] and kill[2] == ctl[2]:
        control = 'OK: the %d symmetric Killing points of Fix (with multiplicity; vdim %d / weight %d) all lie on ' \
                  'V_sigma' % (kill[2] // w, kill[2], w)
    else:
        control = 'FAILED: kill dim %s vdim %s, ctl dim %s vdim %s (expected: both 0, equal, > 0)' % (
            kill[1], kill[2], ctl[1], ctl[2])
        status = 'fail'
    print('   control: %s' % control)
    # decisive run
    if rab is None or not rab[0].ok:
        verdict = 'NO VERDICT (%s has no answer)' % args.rab
        status = 'none' if status != 'fail' else status
    elif rab[0].is_unit:
        verdict = 'ALL KILLING: every point of V_sigma is a symmetric Killing point (mod p; CLAIM)'
    else:
        verdict = 'NON-KILLING CANDIDATE: %s is not [1] (under -l 44 not sound: rerun %s exact, -l 2 -g 2, and ' \
                  'read its basis)' % (args.rab, args.rab)
    # cross-check with the exact run
    if main is not None and main[0].ok and kill is not None and kill[0].ok:
        if main[1] == -1:
            print('   main: [1]: V_sigma is EMPTY, contradicting the control (the Killing points lie on it)')
            status = 'fail'
        elif main[1] == 0:
            print('   main: zero-dimensional, vdim %d = %d points with multiplicity (weight %d); Killing points %d; '
                  'mean multiplicity %.3g' % (main[2], main[2] // w, w, kill[2] // w, main[2] / kill[2]))
            if main[2] < kill[2]:
                print('   main: vdim below the Killing count: INCONSISTENT')
                status = 'fail'
        else:
            print('   main: V_sigma has dimension %d' % main[1])
            if rab is not None and rab[0].ok and rab[0].is_unit:
                print('   main: positive-dimensional while rab = [1] (the Killing set of Fix is finite): INCONSISTENT')
                status = 'fail'
    print('   verdict: %s' % verdict)
    overall.append((tag, status, verdict))

print('== overall')
if any(s == 'fail' for _, s, _ in overall):
    print('   CONTROL FAILED OR INCONSISTENT ANSWERS: no conclusion; check the construction')
    sys.exit(1)
if any(s == 'none' for _, s, _ in overall):
    print('   NO VERDICT: an answer or a control is missing')
    sys.exit(3)
if all(v.startswith('ALL KILLING') for _, _, v in overall):
    print('   ALL KILLING at every configuration (%d): (N_sigma) at these symmetric constants, CLAIM' % len(overall))
else:
    print('   NON-KILLING CANDIDATE at: %s' % ', '.join(t for t, _, v in overall if not v.startswith('ALL')))
sys.exit(0)
