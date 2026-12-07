"""M153 brief writer, first test, part 2 (fast): sizes of the two univariate resultants of M152's alt-2 closing
(branch q != 0), the mod-p certificate for gcd = 1, and the bit size of Res(R1, R2) (the scale of the denominators of
Bezout cofactors over Q). Input: scratch/M152/nz_RU.pkl (read only).
Run: SW_CORES=8-11 swarm/sw run M153 swarm/M153/brief/gcd_modp.py scratch/M152/nz_RU.pkl
"""
import pickle, sys, time, re
import flint
d = pickle.load(open(sys.argv[1], 'rb'))
def parse(s):
    s = s.replace(' ', '').replace('**', '^')
    coeffs = {}
    for tm in re.findall(r'[+-]?[^+-]+', s):
        m = re.fullmatch(r'([+-]?)(\d+(?:/\d+)?)?\*?(W0(?:\^(\d+))?)?', tm)
        if not m: raise ValueError(tm[:60])
        c = flint.fmpq(m.group(2)) if m.group(2) else flint.fmpq(1)
        if m.group(1) == '-': c = -c
        e = 0 if not m.group(3) else (int(m.group(4)) if m.group(4) else 1)
        coeffs[e] = coeffs.get(e, flint.fmpq(0)) + c
    return flint.fmpq_poly([coeffs.get(i, 0) for i in range(max(coeffs) + 1)])
t0 = time.time()
R = {k: parse(v) for k, v in d.items()}
print(f'parsed in {time.time()-t0:.1f} s', flush=True)
N = {}
for k, p in R.items():
    n = p.numer()  # primitive integer polynomial up to the content
    N[k] = n
    hb = max(int(abs(int(c))).bit_length() for c in n.coeffs())
    tb = sum(int(abs(int(c))).bit_length() for c in n.coeffs())
    print(f'{k}: degree {n.degree()}, max coefficient {hb} bits, total {tb} bits (~{tb//8//1024} KB)', flush=True)
k1, k2 = sorted(N)
a, b = N[k1], N[k2]
for p in (65521, 4294967291):
    t0 = time.time()
    ap = flint.nmod_poly([int(c) % p for c in a.coeffs()], p)
    bp = flint.nmod_poly([int(c) % p for c in b.coeffs()], p)
    g = ap.gcd(bp)
    print(f'p = {p}: deg {ap.degree()}/{a.degree()}, {bp.degree()}/{b.degree()}; gcd mod p degree {g.degree()} '
          f'({time.time()-t0:.2f} s)', flush=True)
t0 = time.time()
r = a.resultant(b) if hasattr(a, 'resultant') else None
if r is None:
    print('no fmpz_poly.resultant in this flint; skipped')
else:
    print(f'Res(R1, R2): {int(abs(int(r))).bit_length()} bits (~{int(abs(int(r))).bit_length()//8//1024} KB), '
          f'{time.time()-t0:.1f} s; nonzero: {r != 0}', flush=True)
hb1 = max(int(abs(int(c))).bit_length() for c in a.coeffs()); hb2 = max(int(abs(int(c))).bit_length() for c in b.coeffs())
print(f'a priori: Bezout cofactor coefficients are minors of the {a.degree()+b.degree()}-square Sylvester matrix, '
      f'about deg2*h1 + deg1*h2 = {b.degree()*hb1 + a.degree()*hb2} bits each, {a.degree()+b.degree()} coefficients')
print('DONE')
