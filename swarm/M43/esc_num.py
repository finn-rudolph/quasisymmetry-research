"""M43: numerical shape of the escaping stage-9 solution near a drop plane (positive control for the analysis at O*).
p = pd + eps v; msolve real roots (char 0, qslib.msolve); for the real root of largest |nr2| print the chart coordinates
sigma = 1/nr2, U = S1+I2, a = S2, N3, b = I2 - 32/g0 (S_i = x_i / nr2^B_i), at 15 digits.
usage: esc_num.py h,g,s vh,vg,vs eps1 eps2 ...   (writes runs/esc_<tag>.txt)"""
import sys, os, re
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M42')); sys.path.insert(0, os.path.join(HERE, '..', '..'))
from m42lib import load_sym, specialise, clear, to_str, X
from qslib import msolve
import mpmath
mpmath.mp.dps = 30
pd = [Fraction(a) for a in sys.argv[1].split(',')]; v = [Fraction(a) for a in sys.argv[2].split(',')]
sym = load_sym()
out = []
for e in sys.argv[3:]:
    eps = Fraction(e)
    pt = tuple(pd[i] + eps * v[i] for i in range(3))
    spec = [clear(q) for q in specialise(sym, pt)]
    path = os.path.join(HERE, 'runs', 'esc_num.ms')
    msolve.write_input(path, [to_str(q, X, None) for q in spec], 0, variables=X)
    run = msolve.run_msolve(path, timeout=1200, mode='solve', threads=4, cores='8-11')
    txt = open(path + '.out').read() if os.path.exists(path + '.out') else ''
    nums = re.findall(r'\[\s*(-?\d+(?:\s*/\s*2\^\d+)?)\s*,\s*(-?\d+(?:\s*/\s*2\^\d+)?)\s*\]', txt)
    def val(sx):
        sx = sx.replace(' ', '')
        if '/2^' in sx:
            a, b = sx.split('/2^'); return mpmath.mpf(int(a)) / mpmath.mpf(2) ** int(b)
        return mpmath.mpf(int(sx))
    mids = [(val(a) + val(b)) / 2 for a, b in nums]
    sols = [mids[i:i + 5] for i in range(0, len(mids) - len(mids) % 5, 5)]
    if not sols:
        print('eps', eps, 'no real solutions parsed', run.answer.kind if hasattr(run.answer, 'kind') else run.answer); continue
    import json
    dump = [[mpmath.nstr(v, 20) for v in so] for so in sols]
    json.dump({'p': [str(x) for x in pt], 'sols': dump}, open(os.path.join(HERE, 'runs', 'esc_all_%s.json' % str(eps).replace('/', 'o')), 'w'))
    s1, s2, nr2, nr3, ni2 = max(sols, key=lambda x: abs(x[2]))
    g0 = mpmath.mpf(pt[1].numerator) / pt[1].denominator
    line = 'eps %s: %d real; sigma=1/nr2 %s  U=S1+I2 %s  a=S2 %s  N3 %s  b=I2-32/g0 %s' % (
        eps, len(sols), mpmath.nstr(1 / nr2, 8), mpmath.nstr((s1 + ni2) / nr2 ** 2, 8), mpmath.nstr(s2 / nr2 ** 4, 8),
        mpmath.nstr(nr3 / nr2 ** 3, 8), mpmath.nstr(ni2 / nr2 ** 2 - 32 / g0, 8))
    print(line, flush=True); out.append(line)
tag = sys.argv[1].replace(',', '_').replace('/', 'o').replace('-', 'm')
open(os.path.join(HERE, 'runs', 'esc_%s.txt' % tag), 'a').write('\n'.join(out) + '\n')
