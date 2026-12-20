"""M277. Embedding of certified closed members whose box enclosure of the whole curve was too wide in
closed_certify2.py (wrapping of the parameter balls over a long curve with a > 5).

Run: swarm/sw run M277 swarm/M277/embed_thin.py > swarm/M277/embed_thin.txt      (writes embed_thin.json)

The test of closed_certify2.py (X31's argument) is applied to the curve with the MIDPOINT parameters th0 = (a0, b0,
rho0), integrated with thin balls, and transferred to every parameter th in the certified box by a perturbation bound:
  the frame F = [T, e1, e2] solves F' = F Om(t), Om skew with entries k1, k2, |Om| = |kappa|,
  kappa = e^{i rho t} (a cos t - i b sin t).  For D = F_th - F_th0:  D' = D Om_th + F_th0 (Om_th - Om_th0), and since
  the propagator of Y' = Y Om_th is orthogonal,  |D(t)| <= int_0^t |kappa_th - kappa_th0| ds  (operator norm).
  |kappa_th - kappa_th0| <= |da| + |db| + |drho| t max(|a0|, |b0|) <= delta (1 + amax t),  delta = rad a + rad b + rad rho.
  Hence |T_th - T_th0|(t) <= delta (t + amax t^2/2)  and  |x_th - x_th0|(t) <= eps := delta (t^2/2 + amax t^3/6).
So if the cell centres of the midpoint curve satisfy |c_i - c_j| > h + 2 eps(q pi) for all non-neighbouring cells, the
cells of the true curve are disjoint; neighbouring cells: 2 amax h < 1 with amax a bound on the whole box, as before.
The cyclic structure uses the certified closure of the true curve.
Evidence level: interval arithmetic, internally checked; the generalised tail bound of closed_certify2.py and the
perturbation bound above are this lane's and have not been reviewed.
"""
import json
import re
import sys
import time

from flint import arb, ctx

sys.path.insert(0, "swarm/X31")
sys.argv = ["closed_certify2.py", "none"]
src = open("swarm/M277/closed_certify2.py").read()
cc2 = {}
exec(compile(src[: src.index("fam = sys.argv[1]")], "closed_certify2.py", "exec"), cc2)
ctx.dps = 100
T0 = time.time()
step12, up = cc2["step12"], cc2["up"]


def ball(s):
    m = re.match(r"\[(-?[0-9.]+) \+/- ([0-9.e-]+)\]", s)
    return arb(m.group(1), m.group(2))


out = []
for fn in ("swarm/M277/closed_certified2_sm.json",):
    for r in json.load(open(fn)):
        if not r.get("certified_closed") or r.get("certified_embedded"):
            continue
        a, b, rho, q = ball(r["a"]), ball(r["b"]), ball(r["rho"]), r["q"]
        assert a > 0 and b > 0
        a0, b0, rho0 = a.mid(), b.mid(), rho.mid()
        delta = (a.rad() + b.rad() + rho.rad()) * 2  # generous: the box around the midpoint has these radii
        ua, ub = up(a), up(b)
        amax = ua if ua > ub else (ub if ub > ua else ua + ub)
        tmax = q * arb.pi()
        eps = delta * (tmax**2 / 2 + amax * tmax**3 / 6)
        res = dict(kind=r["kind"], p=r["p"], q=q, a=r["a"], b=r["b"], rho=r["rho"], certified_embedded=False, eps=eps.str(5))
        print(f"{r['kind']} p/q = {r['p']}/{q}: a = {a0.str(12)}, b = {b0.str(12)}, rho = {rho0.str(12)}; delta = {delta.str(3)}, eps = {eps.str(3)}", flush=True)
        for M in (128 * q, 256 * q, 512 * q):
            h = q * arb.pi() / M
            y = [arb(z) for z in [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0]]
            y = step12(y, a0, b0, rho0, arb(0), h / 2)
            cen = [y[:3]]
            for i in range(1, M):
                y = step12(y, a0, b0, rho0, (arb(i) - arb("1/2")) * h, h)
                cen.append(y[:3])
            need = (h + 2 * eps) ** 2
            bad = 0
            minratio = arb(10000)
            for i in range(M):
                ci = cen[i]
                for j in range(i + 2, M):
                    if M - (j - i) < 2:
                        continue
                    cj = cen[j]
                    ds = (ci[0] - cj[0]) ** 2 + (ci[1] - cj[1]) ** 2 + (ci[2] - cj[2]) ** 2
                    if not ds > need:
                        bad += 1
                    rr = ds / need
                    if rr < minratio:
                        minratio = rr
            ok = bad == 0 and bool(2 * amax * h < 1)
            print(f"   M = {M}: pairs failing {bad}; least |c_i - c_j|^2 / (h + 2 eps)^2 = {minratio.str(10)}; 2 amax h = {(2 * amax * h).str(6)}; "
                  f"radius of the last centre {max(c.rad() for c in cen[-1]).str(3)}; {'CERTIFIED EMBEDDED' if ok else 'not certified at this M'} "
                  f"({time.time() - T0:.0f} s)", flush=True)
            res["cells"] = M
            res["least_ratio"] = minratio.str(10)
            if ok:
                res["certified_embedded"] = True
                break
            if minratio < arb("0.9"):
                break  # centres closer than the cell width: a finer subdivision is needed, stop here
        out.append(res)
        json.dump(out, open("swarm/M277/embed_thin.json", "w"), indent=1)
print("\nsummary:", [(r["kind"], f"{r['p']}/{r['q']}", r["certified_embedded"]) for r in out])
