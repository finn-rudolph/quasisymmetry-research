"""CRT + rational reconstruction of D_degasc(h0, g0) from per-prime files mp/D_<i>.npz (canonical normalisation:
coefficient of the lex-largest monomial = 1).  Reports success vs number of primes and the heights."""
import glob, numpy as np
from math import isqrt, lcm, gcd
files = sorted(glob.glob('mp/D_*.npz'), key=lambda f: int(f.split('_')[-1].split('.')[0]))
data = []
for f in files:
    Z = np.load(f); P = int(Z['P']); D = Z['D']
    nz = [tuple(map(int, x)) for x in np.argwhere(D != 0)]
    top = max(nz)
    inv = pow(int(D[top]), -1, P)
    data.append((P, top, {m: int(D[m]) * inv % P for m in nz}))
tops = set(t for _, t, _ in data); assert len(tops) == 1, tops
supp = set(data[0][2])
assert all(set(d) == supp for _, _, d in data), 'support differs between primes'
mons = sorted(supp)
print('primes', len(data), 'support', len(mons), 'top monomial', tops)
def ratrec(a, M):
    B = isqrt(M // 2)
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > B:
        q = r0 // r1; r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > B or gcd(r1, abs(s1)) != 1:
        return None
    return (r1 if s1 > 0 else -r1, abs(s1))
for K in [8, 12, 16, 20, 24, len(data) - 1]:
    use = data[:K]; chk = data[K] if K < len(data) else None
    M = 1
    for P, _, _ in use: M *= P
    ok = 0; bits = []; den = 1
    for m in mons:
        x, Mx = 0, 1
        for P, _, d in use:
            # incremental CRT
            t = (d[m] - x) * pow(Mx, -1, P) % P
            x += Mx * t; Mx *= P
        r = ratrec(x, M)
        if r is None: continue
        if chk is not None:
            Pc = chk[0]
            if r[0] * pow(r[1], -1, Pc) % Pc != chk[2][m]: continue
        ok += 1; bits.append(max(abs(r[0]).bit_length(), r[1].bit_length())); den = lcm(den, r[1])
    print('K = %2d primes (%4d bits): %5d of %d coefficients reconstructed and confirmed%s' % (
        K, M.bit_length(), ok, len(mons), (', max bits %d, lcm of denominators %d bits' % (max(bits), den.bit_length())) if bits else ''))
