"""M277. Certified unknottedness of closed embedded members that wind once, monotonically, about a line.

Run: swarm/sw run M277 swarm/M277/unknot_certify.py > swarm/M277/unknot_certify.txt     (writes unknot_certified.json)

Claim certified for each member listed at the end: there is a line ell (through x0, direction e1 x e2) such that, with
X = (x - x0).e1, Y = (x - x0).e2 along the closed curve x(t),
   G(t) = X Y' - Y X' = ((x - x0).e1)(T.e2) - ((x - x0).e2)(T.e1)  has one sign for all t,
and the planar curve (X, Y) winds exactly once about the origin.  Then every half-plane bounded by ell meets the curve
exactly once, so the curve is a closed braid on one strand about ell: it is unknotted (and embedded).
The line is taken from a float64 computation (symmetry axis of the curve, as in knot_type.py); only its use is
certified, so its accuracy does not matter.
Method: the curve is cut into M cells; at the cell centres x and T are enclosed with the validated integrator on the
whole certified parameter box (X31's embedding_arb.step inside X31's range |a| < 3, |b| < 1, |rho| < 1/2, otherwise
step12 of closed_certify2.py with this lane's tail bound).  On a cell |x - x_c| <= h/2 and |T - T_c| <= amax h/2
(|T'| = |kappa| <= amax = max(a, b)); G is evaluated in ball arithmetic with these radii added, so the enclosure
holds on the whole cell.  Winding: the sum over cells of arg(z_{i+1} / z_i), z = X + i Y at the centres (principal
values; valid because the increment of the angle over a cell is below h sup G / inf (X^2 + Y^2) < 3).  The cyclic sum
uses the certified closure.
Evidence level: interval arithmetic, internally checked.
"""
import json
import re
import sys
import time

import numpy as np
from flint import acb, arb, ctx

sys.path.insert(0, "swarm/X31")
import embedding_arb as EA

sys.argv = ["closed_certify2.py", "none"]
src = open("swarm/M277/closed_certify2.py").read()
cc2 = {}
exec(compile(src[: src.index("fam = sys.argv[1]")], "closed_certify2.py", "exec"), cc2)
ctx.dps = 80
T0 = time.time()


def ball(s):
    m = re.match(r"\[(-?[0-9.]+) \+/- ([0-9.e-]+)\]", s)
    return arb(m.group(1), m.group(2))


def float_axis(a, b, rho, q, nper=2000):
    def rhs(t, y):
        k1 = ((a + b) * np.cos((rho - 1) * t) + (a - b) * np.cos((rho + 1) * t)) / 2
        k2 = ((a + b) * np.sin((rho - 1) * t) + (a - b) * np.sin((rho + 1) * t)) / 2
        o = np.empty(12)
        o[0:3] = y[3:6]; o[3:6] = k1 * y[6:9] + k2 * y[9:12]; o[6:9] = -k1 * y[3:6]; o[9:12] = -k2 * y[3:6]
        return o
    y = np.zeros(12); y[5] = 1; y[6] = 1; y[10] = 1
    n = q * nper
    h = q * np.pi / n
    P = np.empty((n + 1, 3)); P[0] = y[:3]
    for i in range(n):
        t = i * h
        k1 = rhs(t, y); k2 = rhs(t + h / 2, y + h / 2 * k1); k3 = rhs(t + h / 2, y + h / 2 * k2); k4 = rhs(t + h, y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        P[i + 1] = y[:3]
    A_, B_ = P[:nper:20], P[nper:2 * nper:20]
    ca, cb = A_.mean(0), B_.mean(0)
    U, S, Vt = np.linalg.svd((A_ - ca).T @ (B_ - cb))
    R = Vt.T @ np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
    wv, V = np.linalg.eig(R)
    u = np.real(V[:, np.argmin(np.abs(wv - 1))]); u /= np.linalg.norm(u)
    x0 = P[:-1].mean(0)
    e1 = np.cross(u, [0.3, 0.5, 0.81]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    return x0, e1, e2


members = [dict(kind="ff", p=1, q=3, a="[2.1404341079214699078 +/- 1.47e-20]", b="[0.5544058631890631635 +/- 2.58e-20]",
                rho="[-0.31827749922245536730279 +/- 4.95e-24]", src="forcefree_certify.txt")]
for fn in ("closed_certified.json", "closed_certified2_ff.json", "closed_certified2_fp.json", "closed_certified2_sm.json"):
    for r in json.load(open("swarm/M277/" + fn)):
        if r.get("certified_closed"):
            members.append(dict(kind=r["kind"], p=r["p"], q=r["q"], a=r["a"], b=r["b"], rho=r["rho"], src=fn))
out = []
for mem in members:
    a, b, rho, q = ball(mem["a"]), ball(mem["b"]), ball(mem["rho"]), mem["q"]
    af, bf, rf = float(a.mid().str(17, radius=False)), float(b.mid().str(17, radius=False)), float(rho.mid().str(17, radius=False))
    x0f, e1f, e2f = float_axis(af, bf, rf, q)
    x0 = [arb(float(z)) for z in x0f]
    e1 = [arb(float(z)) for z in e1f]
    e2 = [arb(float(z)) for z in e2f]
    in_range = bool(a < 3 and b < 1 and abs(rho) < arb("1/2") and b < a and 0 < b)
    stepper = EA.step if in_range else cc2["step12"]
    ua, ub = cc2["up"](a), cc2["up"](b)
    amax = ua if ua > ub else (ub if ub > ua else ua + ub)
    n1 = sum((z * z for z in e1), arb(0)).sqrt()
    n2 = sum((z * z for z in e2), arb(0)).sqrt()
    res = dict(kind=mem["kind"], p=mem["p"], q=q, a=mem["a"], b=mem["b"], rho=mem["rho"], source=mem["src"],
               integrator="X31 embedding_arb.step" if in_range else "closed_certify2.step12", certified_unknotted=False)
    verdict = "not certified"
    for M in (256 * q, 1024 * q):
        h = q * arb.pi() / M
        if not (h < arb("1/25")):
            continue
        y = [arb(z) for z in [0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0]]
        y = stepper(y, a, b, rho, arb(0), h / 2)
        cen = [y[:6]]
        for i in range(1, M):
            y = stepper(y, a, b, rho, (arb(i) - arb("1/2")) * h, h)
            cen.append(y[:6])
        rx = h / 2
        rT = amax * h / 2
        pos = neg = und = 0
        zs = []
        gmin, speed = None, arb(0)
        for c in cen:
            Xc = sum(((c[k] - x0[k]) * e1[k] for k in range(3)), arb(0))
            Yc = sum(((c[k] - x0[k]) * e2[k] for k in range(3)), arb(0))
            Xp = sum((c[3 + k] * e1[k] for k in range(3)), arb(0))
            Yp = sum((c[3 + k] * e2[k] for k in range(3)), arb(0))
            zs.append(acb(Xc, Yc))
            X, Y = Xc + arb(0, n1 * rx), Yc + arb(0, n2 * rx)
            Xd, Yd = Xp + arb(0, n1 * rT), Yp + arb(0, n2 * rT)
            G = X * Yd - Y * Xd
            if G > 0:
                pos += 1
            elif G < 0:
                neg += 1
            else:
                und += 1
            r2 = X * X + Y * Y
            if r2 > 0:
                sp = abs(G) / r2
                spu = cc2["up"](sp)
                if spu > speed:
                    speed = spu
            else:
                und += 1
            ag = abs(G)
            lo = ag.mid() - ag.rad()
            if gmin is None or lo < gmin:
                gmin = lo
        mono = und == 0 and (pos == 0 or neg == 0)
        line = f"   M = {M}: cells with G > 0: {pos}, G < 0: {neg}, undecided: {und}; least lower bound of |G| = {gmin.str(5)}"
        if mono and bool(h * speed < 3):
            tot = arb(0)
            okarg = True
            for i in range(M):
                w = zs[(i + 1) % M] / zs[i]
                if not (w.real > 0):
                    okarg = False
                    break
                tot += w.arg()
            wind = tot / (2 * arb.pi())
            line += f"; angle increment per cell < {(h * speed).str(5)}; winding = {wind.str(12)}"
            if okarg and (abs(wind) > arb("0.5")) and (abs(wind) < arb("1.5")):
                verdict = "CERTIFIED UNKNOTTED (winds once, monotonically, about the line)"
                res.update(certified_unknotted=True, cells=M, winding=wind.str(12), least_abs_G=gmin.str(5),
                           x0=[float(z) for z in x0f], e1=[float(z) for z in e1f], e2=[float(z) for z in e2f])
            elif okarg:
                verdict = f"monotone, closed braid on {wind.str(6)} strands: not an unknot certificate"
                res.update(monotone=True, winding=wind.str(12), cells=M)
        print(f"{mem['kind']} p/q = {mem['p']}/{q} ({mem['src']}, {res['integrator']})")
        print(line, f"({time.time() - T0:.0f} s)", flush=True)
        if mono or (neg > 0 and pos > 0):
            break
    print("   ->", verdict, flush=True)
    out.append(res)
    json.dump(out, open("swarm/M277/unknot_certified.json", "w"), indent=1)
print("\nsummary:")
for r in out:
    print(f"   {r['kind']} p/q = {r['p']}/{r['q']} ({r['source']}): {'CERTIFIED UNKNOTTED' if r['certified_unknotted'] else ('monotone, winding ' + r['winding'] if r.get('monotone') else 'no certificate')}")
