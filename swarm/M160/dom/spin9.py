"""X84 surface case (i), the interval lambda > 2 (slope_projection.md, 'The remaining interval by one weighted
rescaling'), without H40: X84's own weighted model (spin_chart.Model, weights a,P,U,V,B = 1,1,2,3,4, truncated at
weight 5) and only rows that vanish on a 9-row invariant S: H30 (the H03 family), W30, W31 (W12, W21), H41..H44
(h_FFFF-free polarized combinations; on S they vanish modulo rows 0-8 by Lemma H''), and their E-derivatives.
Prints each lowest layer, then asks Singular whether the lowest layers force a = P = U = V = B = 0 (beta != 0)."""
import sys
sys.path.insert(0, "/home/d92/Code/mhd/swarm/X84")
from spin_chart import Model, wt, layer, K  # noqa: E402
from qslib import singular  # noqa: E402

m = Model(5)
forms = {}
for key in ("H30", "W30", "W31", "H41", "H42", "H43", "H44", "H40"):
    f = m.eval(key)
    for j in range(4):
        n = wt(f)
        if n <= 5:
            forms[f"E^{j} {key}"] = layer(f, n)
            print(f"E^{j} {key}: weight {n}: {layer(f, n)}", flush=True)
        f = m.E(f)
names = K.names()
TESTS = {
    "rows 0-8 only (no H40), all listed derivatives": lambda k: "H40" not in k,
    "with H40 (control)": lambda k: True,
    "H30, W30, W31 only, E^0..E^3": lambda k: k.split()[1] in ("H30", "W30", "W31"),
    "no H40, E^0..E^2 only": lambda k: "H40" not in k and k[2] in "012",
    "H30, W30 only, E^0..E^3": lambda k: k.split()[1] in ("H30", "W30"),
    "H30 only, E^0..E^3": lambda k: k.split()[1] == "H30",
}
for label, keep in TESTS.items():
    use_h40 = "control" in label
    sel = [p for k, p in forms.items() if keep(k)]
    src = [singular.ring(0, names), 'LIB "primdec.lib";', singular.ideal(sel, names), """
proc satur(ideal I, poly h) {
  ideal S = std(I); ideal T = std(quotient(S, h));
  while (size(reduce(T, S, 1)) != 0) { S = T; T = std(quotient(S, h)); }
  return(S);
}
ideal S = satur(I, beta);
ideal R = radical(S);
int ok = 1; int i;
ideal target = a, P, U, V, B;
for (i = 1; i <= 5; i++) { if (reduce(target[i], std(R)) != 0) { ok = 0; } }
""", singular.emit("forced", "ok"), singular.emit("radical", "string(std(R))")]
    res = singular.run("\n".join(src), timeout=600, max_rss_gb=1.5, cores="8-11")
    if not res.ok:
        print("SINGULAR FAILED", res.reason, res.error_lines[:5])
        raise SystemExit(3)
    print(label, ": lowest layers force a=P=U=V=B=0:",
          res.values["forced"], "; radical (beta saturated):", res.values["radical"][:400], flush=True)
