"""M62 Part A item 1: the prior check's copies of qexp / e50 code against the originals (unified diff of the sources).

Pairs (original -> copy):
  swarm/M31/qexp.py QEng.solve_stage          -> swarm/M62/prior/harm_p0.py QLog.solve_stage   (qexp's pivot rows logged)
  swarm/M50/e50line.py Line.run               -> swarm/M62/prior/harm_sym.py LineForced.run    (e50 pivot rows forced)
  swarm/M50/e50.py eliminate_cjets            -> swarm/M62/prior/harm_p0.py elim_forced        (T2 only; point test)
Prints the sha256 of every source file read and the diff of each pair (docstrings included).

usage: diff_copies.py
"""
import sys, os, inspect, difflib, hashlib, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
for p in (os.path.join(HERE, 'prior'), os.path.join(ROOT, 'swarm', 'M31'), os.path.join(ROOT, 'swarm', 'M50')):
    sys.path.insert(0, p)
import qexp, e50, e50line          # noqa: E402
import harm_p0, harm_sym           # noqa: E402


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def src(obj):
    return textwrap.dedent(inspect.getsource(obj)).splitlines()


for mod in (qexp, e50, e50line, harm_p0, harm_sym):
    print('%s sha256 %s' % (os.path.relpath(mod.__file__, ROOT), sha(mod.__file__)))
pairs = [('qexp.QEng.solve_stage', qexp.QEng.solve_stage, 'harm_p0.QLog.solve_stage', harm_p0.QLog.solve_stage),
         ('e50line.Line.run', e50line.Line.run, 'harm_sym.LineForced.run', harm_sym.LineForced.run),
         ('e50.eliminate_cjets', e50.eliminate_cjets, 'harm_p0.elim_forced', harm_p0.elim_forced)]
for na, a, nb, b in pairs:
    sa, sb = src(a), src(b)
    d = list(difflib.unified_diff(sa, sb, na, nb, n=1, lineterm=''))
    nminus = sum(1 for l in d if l.startswith('-') and not l.startswith('---'))
    nplus = sum(1 for l in d if l.startswith('+') and not l.startswith('+++'))
    print('\n==== %s (%d lines) -> %s (%d lines): %d lines removed, %d added' % (na, len(sa), nb, len(sb), nminus, nplus))
    for l in d:
        print(l)
