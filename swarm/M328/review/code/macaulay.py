"""M328 referee. Nullstellensatz degree of the lane's five jet-chart curves at a fixed g, mod p (Macaulay matrices).
For D = Dmin..Dmax: is 1 in the F_p-span of {m * f_i : m a monomial in (mu, b, J), deg(m f_i) <= D}?  The smallest
such D is the degree of a certificate 1 = sum a_i f_i over F_p (at that g), a lower bound for the degree in (mu,b,J)
of any certificate over Q(g).  Also tries weighted degree (mu weight 2).
usage: macaulay.py bJ_pickle labels g0(a/b) p Dmin Dmax [w_mu]"""
import sys, pickle, itertools, time
from flint import nmod_mat
d = pickle.load(open(sys.argv[1], "rb")); labs = sys.argv[2].split(",")
a, b = map(int, sys.argv[3].split("/")); P = int(sys.argv[4]); D0, D1 = int(sys.argv[5]), int(sys.argv[6])
wmu = int(sys.argv[7]) if len(sys.argv) > 7 else 1
g0 = a * pow(b, -1, P) % P
names = d["vars"]  # g mu b J
W = (wmu, 1, 1)
polys = []
for lab, qd in d["res"]:
    if lab not in labs:
        continue
    f = {}
    for m, (c1, c2) in qd.items():
        e = dict(zip(names, m))
        key = (e["mu"], e["b"], e["J"])
        f[key] = (f.get(key, 0) + c1 * pow(c2, -1, P) * pow(g0, e["g"], P)) % P
    f = {k: v for k, v in f.items() if v}
    polys.append((lab, f))
wdeg = lambda k: sum(x * w for x, w in zip(k, W))
for D in range(D0, D1 + 1):
    t0 = time.time()
    monos = [k for k in itertools.product(range(D + 1), repeat=3) if wdeg(k) <= D]
    idx = {k: i for i, k in enumerate(monos)}
    rows = []
    for lab, f in polys:
        df = max(wdeg(k) for k in f)
        for m in monos:
            if wdeg(m) + df > D:
                continue
            row = {}
            for k, v in f.items():
                row[idx[tuple(x + y for x, y in zip(k, m))]] = v
            rows.append(row)
    # 1 in span  <=>  rank([A]) == rank([A; e_1]) where e_1 is the constant monomial
    M = nmod_mat(len(rows) + 1, len(monos), P)
    for i, row in enumerate(rows):
        for j, v in row.items():
            M[i, j] = v
    r1 = nmod_mat(len(rows), len(monos), [int(M[i, j]) for i in range(len(rows)) for j in range(len(monos))], P).rank() if rows else 0
    M[len(rows), idx[(0, 0, 0)]] = 1
    r2 = M.rank()
    print(f"D={D}: {len(rows)} rows x {len(monos)} monomials, rank {r1}, 1 in span: {r1 == r2}  ({time.time()-t0:.1f}s)",
          flush=True)
    if r1 == r2:
        break
