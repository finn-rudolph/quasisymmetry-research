"""factor over Q the eliminating polynomial of an msolve -P 2 output (zero-dimensional case)
usage: param_factor.py <file.out>"""
import sys, re, time
sys.set_int_max_str_digits(0)
from flint import fmpz_poly
txt = open(sys.argv[1]).read()
# format: [0, [charac, nvars, deg, [vars], [linear form], [1, [[deg, [coeffs...]], ...
m = re.search(r"\[1,\s*\[\[\s*(\d+),\s*\[", txt)
deg = int(m.group(1))
j = m.end() - 1
k = txt.index(']', j)
coeffs = [int(c) for c in txt[j + 1: k].replace('\n', ' ').split(',')]
print('eliminating polynomial: degree %d, %d coefficients, max digits %d' % (deg, len(coeffs), max(len(str(abs(c))) for c in coeffs)))
f = fmpz_poly(coeffs)
t0 = time.time()
c, fac = f.factor()
print('factorisation over Q (%.1fs): content %s digits; factors (degree, multiplicity): %s' % (time.time() - t0, len(str(c)), [(g.degree(), e) for g, e in fac]))
