"""M161 referee, check 2 (q-form engine qeng.py, mpmath 40 digits): locate the zero of beta on the family of
degenerate real level-4 helices independently of the brief writer's code, and bracket it.

Square system G = 0 in u = (t0, qR, qI, omF, nu) with (omG, lFG, lGG) fixed at the brief writer's 10-digit values:
  Re/Im det M(i nu) = 0          (i nu is a root of the linearisation: a centre pair),
  Re/Im dR0 . v = 0              (v = cross product of rows 0, 1 of M(i nu): the mode is invisible to R0),
  Re beta / g2 = 0.
Then the family alone (first four equations) at omF = omF* +- h, unknowns (t0, qR, qI, nu): beta/g2 on both sides.
Writes the zero (40 digits) to zero2_point.txt for the interval check.
Usage: swarm/sw run M161 swarm/M161/review/zero2.py
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from mpmath import mp, mpf, mpc, findroot, nstr, matrix
import qeng as Q

mp.dps = 40
num = Q.Num("mp")
P0 = ["1.5940950059", "-1.4556631848", "-1.2126094255", "5.3265814156", "-8.572711979", "1.2144280255", "-1.5558272885"]
FIX = [mpf(x) for x in P0[4:]]
NU0 = mpf("0.863911007892016")
S = {}


def C(x):
    return mpc(x.re, x.im)


def G(u, nfam=5, omF=None):
    t0, qR, qI = u[0], u[1], u[2]
    if nfam == 5:
        oF, nu = u[3], u[4]
    else:
        oF, nu = omF, u[3]
    par = [t0, qR, qI, oF] + FIX
    r = Q.analyse(par, nu, num)
    d, rv = C(r["det"]), C(r["r0v"])
    out = [d.real / S["d"], d.imag / S["d"], rv.real / S["r"], rv.imag / S["r"]]
    if nfam == 5:
        out.append(C(r["beta"]).real / r["g2"])
    return out, r


def main():
    t00 = time.time()
    u0 = [mpf(x) for x in P0[:4]] + [NU0]
    par = [mpf(x) for x in P0[:4]] + FIX
    rr = Q.analyse(par, NU0, num)
    # scales: typical size of det and of dR0.v (sum of absolute contributions), fixed
    S["d"] = sum(abs(C(rr["M"][0][j])) for j in range(3)) * sum(abs(C(rr["M"][1][j])) for j in range(3)) * \
        sum(abs(C(rr["M"][2][j])) for j in range(3))
    S["r"] = sum(abs(C(x)) * abs(C(y)) for x, y in zip(rr["rlin"], rr["v"]))
    print(f"scales: det {nstr(S['d'], 4)}, dR0.v {nstr(S['r'], 4)}")
    g0, _ = G(u0, 5)
    print("residual at the brief writer's zero:", [nstr(x, 3) for x in g0])
    f = lambda *u: G(list(u), 5)[0]
    sol = findroot(f, u0, tol=mpf(10) ** -32, maxsteps=30)
    sol = [sol[i] for i in range(5)]
    g1, r1 = G(sol, 5)
    print(f"Newton (5x5): u = (t0, qR, qI, omF, nu) =\n   " + "\n   ".join(nstr(x, 30) for x in sol))
    print("   residual:", [nstr(x, 3) for x in g1], f"[{time.time() - t00:.0f}s]")
    cs = r1["cs"]
    print("   hF={} hFF={} lFF={} hFFF={}".format(*[nstr(cs[k].re, 15) for k in ("hF", "hFF", "lFF", "hFFF")]))
    print(f"   beta = {nstr(C(r1['beta']), 6)}, g2 = {nstr(r1['g2'], 8)}, det M(0) = {nstr(C(Q.det3(r1['M0'])), 8)}")
    print(f"   shift from the brief writer's point: " + ", ".join(nstr(sol[i] - u0[i], 3) for i in range(5)))
    with open(os.path.join(os.path.dirname(__file__), "zero2_point.txt"), "w") as fh:
        fh.write(" ".join(nstr(x, 38) for x in sol) + "\n")
    # Jacobian of the square system at the zero (finite differences, 40 digits): its smallest singular value
    h = mpf(10) ** -15
    Jc = matrix(5, 5)
    for k in range(5):
        up = list(sol); up[k] += h
        um = list(sol); um[k] -= h
        gp, _ = G(up, 5); gm, _ = G(um, 5)
        for i in range(5):
            Jc[i, k] = (gp[i] - gm[i]) / (2 * h)
    U, Sv, V = mp.svd_r(Jc)
    print("   singular values of the 5x5 Jacobian:", [nstr(Sv[i], 4) for i in range(5)], f"[{time.time() - t00:.0f}s]")
    # bracket along the family: omF = omF* +- h, unknowns (t0, qR, qI, nu)
    for hh in ("0.001", "0.01", "0.03", "0.1"):
        line = []
        for sg in (+1, -1):
            oF = sol[3] + sg * mpf(hh)
            f4 = lambda *u: G(list(u), 4, oF)[0]
            s4 = findroot(f4, [sol[0], sol[1], sol[2], sol[4]], tol=mpf(10) ** -30, maxsteps=30)
            s4 = [s4[i] for i in range(4)]
            g4, r4 = G(s4, 4, oF)
            b = C(r4["beta"])
            line.append(f"omF*{'+' if sg > 0 else '-'}{hh}: beta/g2 = {nstr(b.real / r4['g2'], 8)} "
                        f"(Im beta/g2 {nstr(b.imag / r4['g2'], 2)}; family residual {nstr(max(abs(x) for x in g4), 2)}; "
                        f"hF={nstr(r4['cs']['hF'].re, 8)})")
        print("   " + "\n   ".join(line), f"[{time.time() - t00:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
