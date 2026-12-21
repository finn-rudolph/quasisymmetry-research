"""M299, validation V1.  rows.py (stratum rows as polynomials) against M277's p4lib (raw X162 rows on series), mod p.

At random points: t, s, n, I2, constants and a random jet w_0..w_5 in F_p.  The axis data are built as power series
in h independently of rows.py:  phi' = 2 (w + n);  K = A + e cos phi;  sigma = -e sin phi / K;  tau from Riccati.
Then p4lib.axis_jets -> P_j, T_j and the raw rows are evaluated; rows.py's polynomials are evaluated at
(S, K, Ki, A, n, w_j, constants).  Also checked: Riccati defect = 0 and (p, Y) = w (a, b).
"""
import sys, random
sys.path.insert(0, "swarm/M277")
sys.path.insert(0, "swarm/M299")
import p4lib as L
import rows as R

P = L.P
random.seed(299)
M = 12                     # series order (jets up to 5 need derivatives up to order 6)
rows = R.load()
RT = {nm: [(tuple((i, int(e)) for i, e in enumerate(mon) if e), int(c.p) % P * L.inv(int(c.q)) % P)
           for mon, c in f.to_dict().items()] for nm, f in rows.items()}


def ev(terms, vals):
    tot = 0
    for mon, c in terms:
        acc = c
        for i, e in mon:
            acc = acc * pow(vals[R.NAMES[i]], e, P) % P
        tot = (tot + acc) % P
    return tot


def sint(a):
    return [0] + [a[i] * L.inv(i + 1) % P for i in range(len(a) - 1)]


bad = 0
for trial in range(6):
    t, s = random.randrange(2, P), random.randrange(2, P)
    n, I2 = random.randrange(1, P), random.randrange(P)
    A = (t + L.inv(t)) * L.inv(2) % P
    e = (t - L.inv(t)) * L.inv(2) % P
    c0 = (1 - s * s) * L.inv(1 + s * s) % P
    s0 = 2 * s * L.inv(1 + s * s) % P
    wj = [random.randrange(1, P) for _ in range(6)] + [random.randrange(P) for _ in range(M - 5)]
    fact = 1
    w = []
    for i in range(M + 1):
        w.append(wj[i] * L.inv(fact) % P)
        fact = fact * (i + 1) % P
    u = L.sscale(2, L.sadd(w, L.sconst(n, M)))
    # cos, sin of phi(h): c' = -s u, s' = c u
    cs, sn = [0] * (M + 1), [0] * (M + 1)
    cs[0], sn[0] = c0, s0
    for m in range(M):
        acc_c = sum(sn[j] * u[m - j] for j in range(m + 1)) % P
        acc_s = sum(cs[j] * u[m - j] for j in range(m + 1)) % P
        cs[m + 1] = (-acc_c) * L.inv(m + 1) % P
        sn[m + 1] = acc_s * L.inv(m + 1) % P
    K = L.sadd(L.sconst(A, M), L.sscale(e, cs))
    Ki = L.sinv(K)
    sigma = L.sscale(-e, L.smul(sn, Ki))
    x = L.sscale(-n, sigma)
    # Riccati solved for T, then tau
    T = L.sscale(L.inv(2 * n), L.smul(K, L.ssub(L.sder(x), L.sadd(L.smul(x, x),
                 L.sscale(n * n, L.ssub(L.sconst(1, M), L.smul(Ki, Ki)))))))
    tau = L.ssub(L.sadd(T, L.sconst(I2, M)), L.sscale(n, Ki))
    jets = L.axis_jets(K, sigma, tau, n, I2, 5)
    assert all(v == 0 for v in jets["riccati"][:M - 2]), "Riccati"
    # (p, Y) = w (a, b)
    a_ = (-e * s0) % P * L.inv(K[0]) % P
    b_ = (A - L.inv(K[0])) % P
    assert jets["P"][0] == wj[0] * a_ % P and jets["T"][0] == wj[0] * b_ % P, "(p,Y) = w (a,b)"
    consts = {nm: random.randrange(P) for nm in L.LIN2 + L.LIN3}
    consts["I2"] = I2
    # k: only even powers enter (asserted in rows.py); use K by giving k^2
    rr = L.rows(False)
    raw = {}
    for nm in ("Q2", "C32", "Q3"):
        tot = 0
        for mon, c in rr[nm]:
            acc = c
            kp = 0
            for i, ex in mon:
                name = L.NAMES[i]
                if name == "k":
                    kp += ex
                elif name == "ki":
                    kp -= ex
                elif name == "nu":
                    acc = acc * pow(n, ex, P) % P
                elif name == "ni":
                    acc = acc * pow(L.inv(n), ex, P) % P
                elif name == "x":
                    acc = acc * pow(jets["x"], ex, P) % P
                elif name[0] in "PT" and name[1:].isdigit():
                    acc = acc * pow(jets[name[0]][int(name[1:])], ex, P) % P
                else:
                    acc = acc * pow(consts[name], ex, P) % P
            assert kp % 2 == 0
            acc = acc * (pow(K[0], kp // 2, P) if kp >= 0 else pow(L.inv(K[0]), -kp // 2, P)) % P
            tot = (tot + acc) % P
        raw[nm] = tot
    vals = {"S": e * s0 % P, "K": K[0], "Ki": L.inv(K[0]), "A": A, "n": n, "ni": L.inv(n), "I2": I2,
            "wi": L.inv(wj[0]), "Ei": L.inv((A * A - 1) % P)}
    for j in range(6):
        vals[f"w{j}"] = wj[j]
    vals.update(consts)
    mine = {nm: ev(RT[nm], vals) for nm in RT}
    ok = all(raw[nm] == mine[nm] for nm in raw)
    bad += not ok
    print(f"trial {trial}: raw {raw}  stratum polynomial {mine}  {'equal' if ok else 'DIFFERENT'}")
print("V1:", "PASS (rows.py = raw X162 rows on the stratum at 6 random points mod %d)" % P if not bad else "FAIL")
sys.exit(0 if not bad else 1)
