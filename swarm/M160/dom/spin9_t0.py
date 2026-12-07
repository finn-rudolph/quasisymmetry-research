"""X84 case (i) at lambda = 2 (B = w/t^2 a unit, t -> 0): residue equations from X84's Model at t = 0 without H40.
Checks that the weight truncation is not active (two truncation levels agree), then asks Singular whether the
residues of H30, W30 and their E-derivatives (rows 0-8 on an invariant S) force a = 0 when B, beta != 0."""
import sys
sys.path.insert(0, "/home/d92/Code/mhd/swarm/X84")
from spin_chart import Model, K  # noqa: E402
from qslib import singular  # noqa: E402

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 3
res_forms = {}
models = [Model(w, at_t_zero=True) for w in (14, 18)]
for key in ("H30", "W30"):
    fs = [m.eval(key) for m in models]
    for j in range(ORDER+1):
        stable = fs[0] == fs[1]
        print(f"E^{j} {key} at t=0: {len(fs[1])} terms, truncation-stable {stable}", flush=True)
        if stable:
            res_forms[f"E^{j} {key}"] = fs[1]
        fs = [m.E(f) for m, f in zip(models, fs)]
names = K.names()
src = [singular.ring(0, names), singular.ideal(list(res_forms.values()), names), """
proc satur(ideal I, poly h) {
  ideal S = std(I); ideal T = std(quotient(S, h));
  while (size(reduce(T, S, 1)) != 0) { S = T; T = std(quotient(S, h)); }
  return(S);
}
ideal S = satur(I, B*beta);
int inrad = 0; int k;
for (k = 1; k <= 12; k++) { if (reduce(a^k, S) == 0) { inrad = k; break; } }
""", singular.emit("a_power_in_ideal", "inrad"), singular.emit("S", "string(S)")]
res = singular.run("\n".join(src), timeout=1200, max_rss_gb=1.5, cores="8-11")
if not res.ok:
    print("SINGULAR FAILED", res.reason, res.error_lines[:5])
    raise SystemExit(3)
print("forms used:", list(res_forms), flush=True)
print("smallest k <= 12 with a^k in the (B beta)-saturated ideal (0 = none):", res.values["a_power_in_ideal"])
print("saturated ideal:", res.values["S"][:1500])
