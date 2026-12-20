"""M297. 21's divergent full-speed end (no pairs): expand Riccati + P5 rows to order N."""
import sys, time, pickle
sys.path.insert(0, "swarm/M297/review/code")
from series import Series, build_chart, evaluate, table, WEIGHT
from flint import fmpq_mpoly_ctx, fmpq

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
rows = sys.argv[2] if len(sys.argv) > 2 else "QCMNAB"
prof = "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I2 I4 pp pp2".split()
unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
vars_ = ["j", "T", "n", "h"] + prof + unk
R = fmpq_mpoly_ctx.get(vars_)
G = dict(zip(vars_, R.gens()))
j, T, n, h = G["j"], G["T"], G["n"], G["h"]
S = Series(R, N, [j * j + 1, n * h - 1])
X = [R.constant(1)] + [G[f"X{i}"] for i in range(1, N + 1)]
U = [R.constant(0)] + [G[f"U{i}"] for i in range(1, N + 1)]
V = [T] + [G[f"V{i}"] for i in range(1, N + 1)]
Z, Ui, Vi, alpha = build_chart(S, X, U, V)
H = S.shift(Z, 1)
Zpow = [S.const(1)]
for i in range(12):
    Zpow.append(S.mul(Zpow[-1], Z))
# Riccati: dX = X^2 - 1 + H^4 - 2 H V / n
H2 = S.mul(H, H)
ric = S.add(S.add(S.d(X), S.scal(-1, S.mul(X, X))), S.const(1))
ric = S.add(ric, S.scal(-1, S.mul(H2, H2)))
ric = S.add(ric, S.scal(2 * h, S.mul(H, V)))
mp = {"x": S.scal(j * n, X), "nu": S.const(n), "ni": S.const(h)}
for i in range(8):
    mp[f"P{i}"] = S.scal((j * n) ** (i + 1), Ui[i])
    mp[f"T{i}"] = S.scal((j * n) ** i, Vi[i])
for s in prof:
    mp[s] = S.const(G[s])
for s in "a b c d a3 b3 c3 d3".split():
    mp[s] = None
eqs = {"R": ric}
tab = table()
for s in rows:
    t0 = time.time()
    eqs[s] = evaluate(S, tab[s], WEIGHT[s], mp, Zpow)
    print(s, "evaluated %.1fs" % (time.time() - t0), [len(c) for c in eqs[s]], flush=True)
out = {s: [str(c) for c in ser] for s, ser in eqs.items()}
pickle.dump((vars_, out), open(f"scratch/M297R_21_N{N}.pkl", "wb"))
for s, ser in eqs.items():
    for m, c in enumerate(ser):
        if len(c) < 400:
            print(f"[{s} t^{m}]", c)
        else:
            print(f"[{s} t^{m}] ({len(c)} terms)")
