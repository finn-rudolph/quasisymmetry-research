# Control for rows_on_orbit.py: the four rows at zero constants at a point off the orbit, and the
# orbit point with eta perturbed; both should be nonzero if the vanishing on the orbit means something.
import re, sys
from fractions import Fraction as Fr
src = open(sys.argv[1]).read()
def factors(m):
    out=[]
    while m>0:
        n=m-1; out.append(n%24); m=n//24
    return out
terms = dict(re.findall(r'def (\w+_terms\d+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]', src, re.S))
tabs = [(n, s, ch) for n, s, ch in re.findall(r'def (\w+) : TermTable where\s*scale := ([^\n]*)\n\s*chunks := \[(.*?)\]', src, re.S) if n.startswith('R')]
pts = {'random': [Fr(3,7), Fr(-2,5), Fr(5,3), Fr(1,2), Fr(-7,4), Fr(2,9), Fr(11,6)],
       'orbit, eta=1/10': [Fr(-1,4), Fr(-1,2), Fr(-1,2), Fr(0), Fr(1), Fr(1), Fr(1,10)]}
for lab, (t, c, d, a, u, v, e) in pts.items():
    z = [t, c, d, a, u, v, e, 1/t, 1/c, 1/d] + [Fr(0)]*14
    out = []
    for name, scale, chunks in tabs:
        num, den = [int(x) for x in scale.split('/')]
        val = Fr(0)
        for ch in [x.strip() for x in chunks.split(',')]:
            for cc, m in re.findall(r'\((-?\d+),\s*(\d+)\)', terms[ch]):
                p = Fr(int(cc))
                for i in factors(int(m)): p *= z[i]
                val += p
        out.append((name, float(Fr(num, den)*val)))
    print(lab, out, flush=True)
