"""M132: test of the twisted chart. The sigma- conjugate of the candidate at p = 13 has gam^2 a non-square mod 13, so
it has no F_13-point with k = 1 (the brief's census cannot see it). With nu a non-square, gam = sqrt(nu) g,
bet = sqrt(nu) b (g, b in F_p), the complexified rotation mu = 1/sqrt(nu) and the dilation lambda = sqrt(nu) map the
Fix point to the F_p-rational state
  (K, Kb, g, gb, Q, Qb, Q1, Qb1, J) = (1, nu, nu i g, -nu^2 i g, i b, -nu^2 i b, rho, nu^2 rho, 0),
  constants (nu hF, nu hFF, omF, lFF, lGG/nu).
Check: X^j Xi_4 = 0 there for j = 1..30 (hz.py); control with rho shifted."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hz
from orbit_ideal import coords_mod, D
from sympy import sqrt_mod, legendre_symbol
p = 13
I = 5
nu = next(a for a in range(2, p) if legendre_symbol(a, p) == -1)
r = int(sqrt_mod(D, p))
for rr in (r, p - r):
    cm = coords_mod(p, rr)
    G = cm['gam*gam']
    print('sqrt(D) -> %d: gam^2 = %d (%s)' % (rr, G, 'square' if legendre_symbol(G, p) == 1 else 'non-square'))
    if legendre_symbol(G, p) == 1:
        continue
    g = int(sqrt_mod(G * pow(nu, -1, p) % p, p))
    b = cm['gam*bet'] * pow(nu * g, -1, p) % p
    rho = cm['rho']
    c = [cm[k] for k in ('hF', 'hFF', 'omF', 'lFF', 'lGG')]
    ct = [nu * c[0] % p, nu * c[1] % p, c[2], c[3], c[4] * pow(nu, -1, p) % p]
    mdl = hz.Model()
    for shift in (0, 1):
        st = [1, nu, nu * I * g % p, -nu * nu * I * g % p, I * b % p, -nu * nu * I * b % p, (rho + shift) % p,
              nu * nu * (rho + shift) % p, 0]
        xi, _ = mdl.run(st, ct, 30, p, I)
        print('  twisted state (nu = %d, g = %d, b = %d, rho shift %d): X^j Xi_4 for j = 1..30 all zero: %s'
              % (nu, g, b, shift, all(v == 0 for v in xi[1:])))
