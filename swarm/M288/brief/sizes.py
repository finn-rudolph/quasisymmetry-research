"""M288 brief first test: size of the identities behind R.1-R.6 (rows.py, X186 review).
Runs rows.py unchanged, then measures each object it asserts on: numerator terms after
clearing denominators, denominator factors, coefficient-derivative symbols (order), D degree."""
import runpy, sys, time, io, contextlib
import sympy as sp
t0 = time.time()
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path("swarm/X186/review/rows.py")
print("rows.py ran in %.1f s; its prints:" % (time.time()-t0))
print(buf.getvalue().strip())
objs = ["Py", "Pu", "Xy", "Xd", "Pe", "Xe", "Ps", "row", "Pw", "row1", "lead", "fast",
        "slow_times_JDelta"]
base = {str(s) for s in g["base"]} | {"sigma", "xs", "xxs", "pe_datum", "lam"}
def info(name, ex):
    ex = sp.expand(ex)
    num, den = sp.fraction(sp.together(ex))
    num = sp.expand(num)
    nt = len(sp.Add.make_args(num))
    dfac = sp.factor_list(den)[1]
    der = sorted({str(s) for s in ex.free_symbols
                  if str(s)[0] in "TX" and str(s) not in base and len(str(s)) > 1})
    order = max([len(s) - len(s.lstrip("TX")) for s in der], default=0)
    dD = sp.Poly(num, g["D"]).degree() if g["D"] in num.free_symbols else 0
    print(f"{name:18s} terms(num)={nt:6d}  den={[ (str(f),e) for f,e in dfac]}  "
          f"coeff-derivs={len(der)} maxorder={order}  degD={dD}")
for n in objs:
    info(n, g[n])
print("M1:", {str(k): sp.factor(v) for k, v in g["M1"].items() if v != 0})
print("total %.1f s" % (time.time()-t0))
