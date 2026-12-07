"""M159 referee addendum: h_F's first-order field. Is P2^{hF}_i - eps*(1/2) h^2 d_eta P0_i in I0 + m^5 for all 24 rows
(eps = +1 at p_v, -1 at p_u), at general positions, two primes?  (= psi = -eps (1/2) h^2 d_eta, the eta-shift.)
Usage: hF_shift.py <dir with rows.pkl>"""
import pickle
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import ref_check as RC  # noqa: E402

rows = pickle.load(open(sys.argv[1] + "/rows.pkl", "rb"))
for pi, p in enumerate(RC.PRIMES):
    rng = random.Random(11 + pi)
    for trial in range(3):
        pos = tuple(rng.randint(2, p - 2) for _ in range(3))
        unit = [1 if x == "hF" else 0 for x in RC.PROF]
        res = []
        for centre, eps in (("v", 1), ("u", -1)):
            base = RC.local(rows, centre, pos, [0] * 13, p)
            P0 = [l.get(0, {}) for l in base]
            P2 = [l.get(2, {}) for l in RC.local(rows, centre, pos, unit, p)]
            Q = RC.Quot(P0, p)
            half = pow(2, p - 2, p)
            ok = {}
            for sgn in (eps, -eps):
                ok[sgn] = all(not any(Q.red(RC.add(P2[i], {m: (-sgn * half * x) % p for m, x in
                                                        RC.mult(RC.deriv(P0[i], 2), (0, 0, 0, 2)).items()}, p=p)))
                              for i in range(24))
            res.append(f"p_{centre}: sign {eps:+d} {ok[eps]}, sign {-eps:+d} {ok[-eps]}")
        print(f"prime {p} trial {trial}: " + "; ".join(res), flush=True)
