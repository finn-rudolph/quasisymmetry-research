"""M166: monomial support of the generators in (u, v, e) (coefficients polynomials in t,c,d,a), at given constants."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "brief"))
import gens
spec = sys.argv[1] if len(sys.argv) > 1 else "dl=1"
spec = spec if spec.startswith("rand:") else {kv.split("=")[0]: kv.split("=")[1] for kv in spec.split(",")}
S, R = gens.six(spec)
iu, iv, ie = [S.names.index(x) for x in "uve"]
for k in gens.NAMES:
    num, sh = R[k]
    sup = {}
    for ex, co in zip(num.monoms(), num.coeffs()):
        key = (ex[iu], ex[iv], ex[ie])
        sup[key] = sup.get(key, 0) + 1
    print(k, "monomials u^i v^j e^k (count of tcda-terms):", sorted(sup.items()))
