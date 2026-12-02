"""c = d sub-branch of the constant-curvature branch with t and e = 2 delta t free (mod p): where does C3|_{c=d}
vanish identically in r? Run after curv_general.py's definitions (imports it with --K 0)."""
import sys
sys.argv = [sys.argv[0], sys.argv[1]] + ['--K', '0'] + sys.argv[2:]
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import curv_general as cg
from flint import nmod_mpoly_ctx
p = cg.p
S2 = nmod_mpoly_ctx.get(('t', 'e'), modulus=p)
coeffs = {}
for ex, cf in cg.Csym.terms():
    er, et, eti, ee, eei = ex[0], ex[5], ex[6], ex[7], ex[8]
    assert ex[1] == ex[2] == ex[3] == ex[4] == 0
    key = (et - eti, ee - eei)
    coeffs.setdefault(er, {})
    coeffs[er][key] = (coeffs[er].get(key, 0) + int(cf)) % p
mt = min(k[0] for c in coeffs.values() for k in c)
me = min(k[1] for c in coeffs.values() for k in c)
polys = {er: S2.from_dict({(k[0] - mt, k[1] - me): v for k, v in c.items() if v}) for er, c in coeffs.items()}
for er in sorted(polys):
    print('r^%d coefficient:' % er, polys[er])
g = None
for f in polys.values():
    g = f if g is None else g.gcd(f)
print('gcd of the r-coefficients (common curve):', g)
