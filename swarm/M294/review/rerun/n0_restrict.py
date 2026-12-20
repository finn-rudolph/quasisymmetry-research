"""M294. free0_rows.json (n = 0 engine, used by theorem1.py) equals free0_rows_n.json (symbolic-n engine, validated
against X162 by xcheck_x162.py) at n = 0, pp = 0 (pp = 0 is forced at n = 0 by the degree-1 radial equation)."""
import json
from flint import fmpq_mpoly_ctx, fmpq_mpoly

d0 = json.load(open("scratch/M294_ref/free0_rows.json"))
dn = json.load(open("scratch/M294_ref/free0_rows_n.json"))
r0 = fmpq_mpoly_ctx.get(d0.pop("names"))
rn = fmpq_mpoly_ctx.get(dn.pop("names"))
assert set(d0) == set(dn)
for key in sorted(d0):
    fn = fmpq_mpoly(dn[key], rn).subs({"n": 0, "pp": 0})
    f0 = fmpq_mpoly(d0[key], r0)
    vals = [r0.gens()[list(r0.names()).index(s)] if s in r0.names() else r0.constant(0) for s in rn.names()]
    ok = fn.compose(*vals) == f0
    print(key, len(f0), "terms:", "EQUAL" if ok else "DIFFER")
    assert ok
print("PASS n0_restrict: the n = 0 rows are the n = 0 specialisation of the X162-validated rows")
