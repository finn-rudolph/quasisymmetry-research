"""Per-line linear-model floors at a saved field: for each line alone and for all lines together, the best residual
within range(J) using singular directions above rcond (relative to the largest singular value of all lines).
usage: linfloor.py NAME REF FIELD K "s1,.." transits nhel"""
import sys, numpy as np
argv = sys.argv[1:]
sys.argv = ["boz2.py"] + argv[:6] + [argv[6], "0", "0", "_lf"]
src = open("swarm/M5/boz2.py").read().split("if os.environ.get(\"BZ_CHECK\"):")[0]
exec(src)
J = jacobian(a, iotas)
nl = len(ss); T_ = J.shape[0] // nl
Uall, Sall, _ = np.linalg.svd(J, full_matrices=False)
for rc in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 0):
    k = Uall[:, Sall > rc * Sall[0]]
    rr = r - k @ (k.T @ r)
    per = [np.linalg.norm(rr[i * T_:(i + 1) * T_]) for i in range(nl)]
    print(f"all lines, rcond {rc:.0e} (rank {k.shape[1]}): total {np.linalg.norm(rr):.2e} per line " + " ".join("%.2e" % v for v in per), flush=True)
for i in range(nl):
    Ji = J[i * T_:(i + 1) * T_]; ri = r[i * T_:(i + 1) * T_]
    Ui, Si, _ = np.linalg.svd(Ji, full_matrices=False)
    out = []
    for rc in (1e-2, 1e-4, 1e-6, 0):
        k = Ui[:, Si > rc * Sall[0]]
        out.append(np.linalg.norm(ri - k @ (k.T @ ri)))
    print(f"line s={ss[i]}: alone, rcond 1e-2/1e-4/1e-6/0: " + " ".join("%.2e" % v for v in out) + f" (now {np.linalg.norm(ri):.2e}); sv max {Si[0]/Sall[0]:.1e}", flush=True)
