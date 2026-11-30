# M123: a third, minimal reader of an affcert certificate (probabilistic only, NOT a proof): the identity
# sum NUM * m * F_j - DEN * T evaluated at random points modulo three primes, with the generators as listed in the
# file. Guards against a shared misreading of the format by affcert.py and certcheck.py.
# usage: python3 swarm/M123/lane/spotcheck.py CERT
# spot check of an affcert certificate: evaluate sum NUM*m*F_j - DEN*T at random points modulo random primes,
# with the generators taken from the certificate file itself (third, minimal reader; probabilistic only)
import sys, random
sys.set_int_max_str_digits(0)
path = sys.argv[1]
f = open(path)
hdr = [next(f) for _ in range(3)]
ng = int(next(f).split()[1])
gens = []
for _ in range(ng):
    g = []
    for tok in next(f).split():
        c, _, m = tok.partition(':'); g.append((int(c), tuple(int(x) for x in m.split(','))))
    gens.append(g)
line = next(f)
if line.startswith('DIVIDED'): line = next(f)
T = [(1, None)]
if line.startswith('TARGET'):
    T = []
    for tok in line.split()[1:]:
        c, _, m = tok.partition(':') if ':' in tok else ('1', None, tok)
        T.append((int(c), tuple(int(x) for x in m.split(','))))
    line = next(f)
den = int(line.split()[1], 0)
nrows = int(next(f).split()[1])
rows = []
for _ in range(nrows):
    j, mu, num = next(f).split(); rows.append((int(j), tuple(int(x) for x in mu.split(',')), int(num, 0)))
n = len(gens[0][0][1])
for p in (1000000007, 998244353, 2305843009213693951):
    pt = [random.randrange(p) for _ in range(n)]
    def ev(m): 
        r = 1
        for a, e in zip(pt, m): r = r * pow(a, e, p) % p
        return r
    gv = [sum(c * ev(m) for c, m in g) % p for g in gens]
    lhs = sum(num % p * ev(mu) * gv[j] for j, mu, num in rows) % p
    rhs = den % p * sum(c * (ev(m) if m else 1) for c, m in T) % p
    print(f'p = {p}: sum - DEN*T at a random point = {(lhs - rhs) % p}')
