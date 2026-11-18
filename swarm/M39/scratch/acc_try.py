import time, numpy as np
import sys; sys.path.insert(0, 'swarm/M39/qslib/tests')
from qslib import acceptance as A
import qs_test_fields as F
for name, fam, labels in (("helical", F.helical(), (0.02, 0.1, 0.25)), ("solovev", F.solovev(), (0.005, 0.02)),
                          ("landreman eps=0", F.landreman1(0.0), (0.002, 0.02)), ("landreman eps=0.1", F.landreman1(0.1), (0.002, 0.02)),
                          ("landreman eps=0.5", F.landreman1(0.5), (0.002, 0.02))):
    t0 = time.time()
    diag = A.make_diag(fam["B"], fam["psi"])
    r = A.evaluate(diag, [fam["surface"](l, 12) for l in labels], fam["dpdpsi"])
    print("%-18s %.1fs" % (name, time.time() - t0), {k: r[k] for k in ("equilibrium", "quasisymmetric", "b_varies", "no_symmetry", "accepted")})
    for row in r["per_surface"]:
        print("    div %.1e force %.1e two %.1e cur %.1e tri %.1e Bvar %.3f" % (row["div"], row["force"], row["two_term"], row["current"], row["triple"], row["Bvar"]))
    k = r["killing"]
    print("    defect %.2e second %.2e a %s w %s pitch %s axis_point %s" % (k["defect"], k["second"], np.round(k["a"], 4), np.round(k["w"], 4), k.get("pitch"), None if "axis_point" not in k else np.round(k["axis_point"], 4)))
# psi spread on surfaces
for name, fam, labels in (("helical", F.helical(), (0.02, 0.1, 0.25)), ("solovev", F.solovev(), (0.005, 0.02)), ("landreman", F.landreman1(0.3), (0.002, 0.02))):
    import jax, jax.numpy as jnp
    for l in labels:
        ps = np.asarray(jax.vmap(fam["psi"])(jnp.asarray(fam["surface"](l, 8))))
        print(name, l, "psi on surface: %.3e +- %.1e" % (ps.mean(), np.ptp(ps)))
