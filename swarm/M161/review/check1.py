"""M161 referee, check 1 (q-form engine qeng.py, mpmath 40 digits): at M149's example and at the brief writer's
zero of beta (helix_bracket.txt, zero 0), recompute the solved constants, the spectrum of the linearisation
(roots of det M(lambda)), the centre frequency, the degeneracy dR0.V = 0, beta, g2 and Lam = g2/beta.
Usage: swarm/sw run M161 swarm/M161/review/check1.py
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from mpmath import mp, mpf, mpc, findroot, polyroots, exp, pi, nstr
import qeng as Q

mp.dps = 40
num = Q.Num("mp")
PTS = {
    "M149 example (refined)": ["1.5868353489", "-0.8875782731", "-0.2651567685", "1.5190067575", "-4.4023198076",
                               "-0.1546173502", "-0.0691456699"],
    "brief zero 0": ["1.5940950059", "-1.4556631848", "-1.2126094255", "5.3265814156", "-8.572711979",
                     "1.2144280255", "-1.5558272885"],
}
NUG = {"M149 example (refined)": 1.92696558, "brief zero 0": 0.86391101}


def detfun(par, cs, lam):
    M, _ = Q.linmat(par, cs, Q.Cx(lam.real, lam.imag), num)
    d = Q.det3(M)
    return mpc(d.re, d.im)


def main():
    t00 = time.time()
    for name, ps in PTS.items():
        par = [mpf(x) for x in ps]
        cs = Q.constants(par, num)
        im = Q.realify(cs, num)
        print(f"== {name}: par = {ps}")
        print("   hF={} hFF={} lFF={} hFFF={}  (imag parts {})".format(
            *[nstr(cs[k].re, 12) for k in ("hF", "hFF", "lFF", "hFFF")], [nstr(abs(x), 3) for x in im]))
        # spectrum: det M(lambda) as a polynomial (fit at N points on a circle)
        N, rad = 24, mpf(6)
        vals = [detfun(par, cs, rad * exp(2j * pi * k / N)) for k in range(N)]
        coef = [sum(vals[k] * exp(-2j * pi * k * m / N) for k in range(N)) / N / rad ** m for m in range(N)]
        deg = max(m for m in range(N) if abs(coef[m]) > mpf(10) ** -25 * max(abs(c) for c in coef))
        roots = polyroots(list(reversed(coef[:deg + 1])), maxsteps=200, extraprec=200)
        roots = sorted(roots, key=lambda r: (float(r.real), float(r.imag)))
        print(f"   det M(lambda): degree {deg}; roots: " + ", ".join(nstr(r, 6) for r in roots))
        lam = findroot(lambda l: detfun(par, cs, l), mpc(0, NUG[name]))
        print(f"   centre root lambda = {nstr(lam, 15)}")
        nu = lam.imag
        r = Q.analyse(par, nu, num)
        dval = abs(mpc(r['det'].re, r['det'].im))
        print(f"   at nu = Im lambda: |det M| = {nstr(dval, 3)}")
        # degeneracy, relative: |dR0.v| / sum |dR0_k v_k|
        rel = abs(mpc(r['r0v'].re, r['r0v'].im)) / sum(abs(mpc(x.re, x.im)) * abs(mpc(y.re, y.im))
                                                          for x, y in zip(r['rlin'], r['v']))
        print(f"   |dR0.V| relative = {nstr(rel, 3)}")
        y = r["y"]
        print(f"   order-2 harmonic 0: tau2 = {nstr(mpc(y[0].re, y[0].im), 8)}, rho = {nstr(mpc(y[1].re, y[1].im), 8)},"
              f" conj check |y_qb - conj y_q| = {nstr(abs(mpc(y[2].re, y[2].im) - mpc(y[1].re, -y[1].im)), 3)}")
        beta = mpc(r["beta"].re, r["beta"].im)
        g2 = r["g2"]
        vn = r["vn"]
        print(f"   beta = {nstr(beta, 12)}  (per |v|^2: {nstr(beta / vn, 12)}),  g2 = {nstr(g2, 12)},  "
              f"Lam = g2/beta = {nstr(g2 / beta.real, 12)},  beta/g2 = {nstr(beta.real / g2, 12)}")
        print(f"   [{time.time() - t00:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
