"""M153 brief writer, first test (trust base): how large is a stored certificate for one recomputation step of
M152's alt-2 closing (`cert/curve_ii_alt2.json`, branch q != 0, last step: gcd of two univariate resultants in W0)?
Compares (a) the recomputed data (the two polynomials), (b) Bezout cofactors s*R1 + t*R2 = 1 over Q (a stored
identity a kernel could check by polynomial multiplication), (c) a mod-p certificate: deg(R1 mod p) = deg R1 and
gcd(R1 mod p, R2 mod p) = 1 imply gcd(R1, R2) = 1 over Q.
Input: scratch/M152/nz_RU.pkl (M152's regenerable intermediate data; read only).
Run: SW_CORES=8-11 swarm/sw run M153 swarm/M153/brief/gcd_cert_size.py scratch/M152/nz_RU.pkl
"""
import pickle, sys, time, re
import flint
d = pickle.load(open(sys.argv[1], 'rb'))
def parse(s):
    # univariate in W0 with rational coefficients, sympy-style string
    s = s.replace(' ', '').replace('**', '^')
    terms = re.findall(r'[+-]?[^+-]+', s)
    coeffs = {}
    for tm in terms:
        m = re.fullmatch(r'([+-]?)(\d+(?:/\d+)?)?\*?(W0(?:\^(\d+))?)?', tm)
        if not m:
            raise ValueError('cannot parse term ' + tm[:60])
        sign = -1 if m.group(1) == '-' else 1
        c = flint.fmpq(m.group(2)) if m.group(2) else flint.fmpq(1)
        e = 0 if not m.group(3) else (int(m.group(4)) if m.group(4) else 1)
        coeffs[e] = coeffs.get(e, flint.fmpq(0)) + sign * c
    n = max(coeffs) + 1
    return flint.fmpq_poly([coeffs.get(i, 0) for i in range(n)])
def bits(p):
    num = p.numer(); den = p.denom()
    return sum(int(abs(int(c))).bit_length() for c in num.coeffs()) + int(den).bit_length()
R = {k: parse(v) for k, v in d.items()}
for k, p in R.items():
    print(f'{k}: degree {p.degree()}, total coefficient bits {bits(p)}, string {len(d[k])} chars')
k1, k2 = sorted(R)
R1, R2 = R[k1], R[k2]
t0 = time.time()
g, s, t = R1.xgcd(R2)
dt = time.time() - t0
print(f'gcd over Q: {g} (degree {g.degree()}), xgcd time {dt:.1f} s')
if g.degree() != 0:
    print('UNEXPECTED: gcd not constant'); sys.exit(3)
for name, p in (('s', s), ('t', t)):
    print(f'Bezout cofactor {name}: degree {p.degree()}, total coefficient bits {bits(p)} (~{bits(p)//8//1024} KB binary, ~{int(bits(p)*0.301)//1024} KB decimal)')
# check identity
assert s * R1 + t * R2 == g
# (c) mod-p certificate
N1 = R1.numer(); N2 = R2.numer()
for p in (65521, 4294967291):
    a = flint.nmod_poly([int(c) % p for c in N1.coeffs()], p)
    b = flint.nmod_poly([int(c) % p for c in N2.coeffs()], p)
    gp = a.gcd(b)
    print(f'p = {p}: deg(R1 mod p) = {a.degree()} (deg R1 = {N1.degree()}), deg(R2 mod p) = {b.degree()}, gcd mod p degree {gp.degree()}')
print('DONE')
