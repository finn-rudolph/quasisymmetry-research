"""M40 t15 (K40 leg for E_q): at a root of this lane's E_q eliminant, M31's independent engine (qexp over Q, reduced
mod p by slices.fmt, solved by Singular) must show a non-symmetric stage-9 jet with nr2 = 0, ni2 != 0, and none at a
neighbouring parameter value.  usage: t15_Eq_k40.py p h g [h g ...]"""
import sys, os, subprocess
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M31'))
import qexp, slices
p = int(sys.argv[1])
args = sys.argv[2:]
for k in range(0, len(args), 2):
    h, g = Fraction(args[k]), Fraction(args[k + 1])
    E = qexp.QEng(9, str(h), str(g), '0', verbose=False)
    for w in range(5, 10):
        E.solve_stage(w)
    by_pass, elim = slices.passes(E)
    ps = by_pass[9]
    vs = slices.used(ps, E.names)
    out = []
    # M31's passes eliminate ni2 (stage 5: (16 h0 + g0)(s1 + ni2) = -g0 ni2), so on nr2 = 0 the chart ni2 != 0 is
    # s1v != 0 (for 8 h0 + g0 != 0)
    assert 's1v' in vs and 'nr2' in vs and 'ni2' not in vs
    for name, extra in (('chart B: nr2 = 0, s1 != 0', ['nr2', '1-tt*s1v']), ('chart A: nr2 != 0', ['1-tt*nr2'])):
        vv = ['tt'] + vs
        polys = [slices.fmt(f, E.names, p) for f in ps] + extra
        scr = 'ring r = %d, (%s), dp;\nideal I = %s;\nideal G = std(I);\nprint("DIMVDIM"); dim(G); vdim(G);\nquit;\n' % (p, ','.join(vv), ',\n'.join(polys))
        r = subprocess.run(['timeout', '600', 'Singular', '-q'], input=scr, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='1'))
        assert 'DIMVDIM' in r.stdout and '?' not in r.stdout, r.stdout[-300:]
        d, v = r.stdout.split('DIMVDIM')[1].split()[:2]
        out.append('%s: dim %s, vdim %s' % (name, d, v))
    print('M31 engine + Singular, (h0, g0) = (%s, %s) mod %d, stage 9, variables %s: %s' % (h, g, p, vs, '; '.join(out)), flush=True)
