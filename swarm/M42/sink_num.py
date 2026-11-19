"""M42: numerical look at the escaping stage-9 point near a drop plane: real roots (msolve, char 0) of the core at
p = p_d + eps*v for a few eps; for the real root of largest |nr2|, print its B-chart coordinates
S1+I2, S2, N3, I2 - 32/g0 (all -> 0 if the escape goes to O*).  usage: sink_num.py h,g,s vh,vg,vs eps1 eps2 ..."""
import sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from qslib import msolve
pd = [Fraction(a) for a in sys.argv[1].split(',')]; v = [Fraction(a) for a in sys.argv[2].split(',')]
sym = load_sym()
for e in sys.argv[3:]:
    eps = Fraction(e)
    pt = tuple(pd[i] + eps * v[i] for i in range(3))
    spec = [clear(q) for q in specialise(sym, pt)]
    path = os.path.join(RUNS, 'sink_num.ms')
    msolve.write_input(path, [to_str(q, X, None) for q in spec], 0, variables=X)
    env = dict(os.environ, OMP_NUM_THREADS='4')
    subprocess.run(['timeout', '900', 'msolve', '-t', '4', '-f', path, '-o', path + '.out'], capture_output=True, env=env)
    txt = open(path + '.out').read()
    # real solutions: lists of 5 intervals [a, b]; take midpoints
    nums = re.findall(r'\[\s*(-?[\d]+(?:\s*/\s*2\^\d+)?)\s*,\s*(-?[\d]+(?:\s*/\s*2\^\d+)?)\s*\]', txt)
    def val(sx):
        sx = sx.replace(' ', '')
        if '/2^' in sx:
            a, b = sx.split('/2^'); return Fraction(int(a), 2 ** int(b))
        return Fraction(int(sx))
    mids = [(val(a) + val(b)) / 2 for a, b in nums]
    sols = [mids[i:i + 5] for i in range(0, len(mids) - len(mids) % 5, 5)]
    g0 = pt[1]
    if not sols:
        print('eps', eps, 'no real solutions parsed'); continue
    s = max(sols, key=lambda x: abs(x[2]))
    s1, s2, nr2, nr3, ni2 = [float(t) for t in s]
    print('eps %s: %d real sols; largest |nr2| = %.3e: S1+I2 = %.3e, S2 = %.3e, N3 = %.3e, I2-32/g0 = %.3e (I2 = %.4f, 32/g0 = %.4f)' % (
        eps, len(sols), abs(nr2), (s1 + ni2) / nr2 ** 2, s2 / nr2 ** 4, nr3 / nr2 ** 3, ni2 / nr2 ** 2 - 32 / float(g0), ni2 / nr2 ** 2, 32 / float(g0)), flush=True)
