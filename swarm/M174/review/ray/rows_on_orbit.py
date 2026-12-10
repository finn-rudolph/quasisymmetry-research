# Do the four frozen rows vanish on the ray orbit at zero constants? (Outside the route: delta = h_F = 0.)
# Evaluates each row table exactly at X(l) = (-1/(4 l^2), -l/2, -l/2, 0, l, l, 0) for l = 1, 2, 3.
import re, sys
from fractions import Fraction as Fr
src = open(sys.argv[1]).read()
def factors(m):
    out=[]
    while m>0:
        n=m-1; out.append(n%24); m=n//24
    return out
terms = dict(re.findall(r'def (\w+_terms\d+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]', src, re.S))
for l in [Fr(1), Fr(2), Fr(3)]:
    t, c, d, a, u, v, e = Fr(-1,4)/l**2, -l/2, -l/2, Fr(0), l, l, Fr(0)
    z = [t, c, d, a, u, v, e, 1/t, 1/c, 1/d] + [Fr(0)]*14
    out = []
    for name, scale, chunks in re.findall(r'def (\w+) : TermTable where\s*scale := ([^\n]*)\n\s*chunks := \[(.*?)\]', src, re.S):
        if not name.startswith('R'): continue
        num, den = [int(x) for x in scale.split('/')]
        val = Fr(0)
        for ch in [x.strip() for x in chunks.split(',')]:
            for cc, m in re.findall(r'\((-?\d+),\s*(\d+)\)', terms[ch]):
                p = Fr(int(cc))
                for i in factors(int(m)): p *= z[i]
                val += p
        out.append((name, Fr(num, den)*val))
    print('l =', l, out, flush=True)
