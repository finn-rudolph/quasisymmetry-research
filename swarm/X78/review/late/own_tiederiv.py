"""Late X78 referee: own recomputation of irregular_ties.md (tie-line exclusions, half wall m = 1/2, corner (4,3,2)).

Engine: own_ties.Ray (own substitution, own Frenet rows from the raw rows). On an exact equation xi^(3j) P = 0 with
first order j0, E(xi^(3j - j0) P) = 0 too; its first coefficient is reduced by the leading P relation (Z^2 = root).
Modes:
  lines EMAX   the three tie lines (omF != 4: p - m = 1/2; omF = 4: 2p = 1 + m, m < 1/2 and m > 1/2) for all primitive
               triples with e <= EMAX, and the M-row chain on the line m < 1/2;
  half         m = 1/2, omF = 4, e even <= 22, every p in (1/2, 1);
  corner       (e, j, i) = (4, 3, 2): three successive normalized E-coefficients of P.
"""
import sys
import time
from math import gcd

import sympy as sp
from flint import fmpq
from own_ties import Ray, ROWTERMS, K, KG, KN, X, s, y, Z, b, h, zero, iZ, rows, Rt
from own_frenet import TNAMES

t0 = time.time()
ROWTERMS["M"] = [([int(v) for v in e], co) for e, co in (rows["W30"] - fmpq(35, 4)*rows["L4_W11"]).to_dict().items()]
g = KG["omG"]
H = h*g
o = KG["omF"]


def red(f, root):
    out = zero
    for ex, cf in f.terms():
        ee = list(map(int, ex))
        pw, ee[iZ] = divmod(ee[iZ], 2)
        out += K.from_dict({tuple(ee): cf})*root**pw
    return out


def sym(f):
    return sp.sympify(str(f).replace("^", "**"))


def subs_params(f, **vals):
    args = [vals.get(k, KG[k]) for k in KN]
    return f.compose(*args)


def lines(emax):
    counts = {}
    for e in range(3, emax + 1):
        for j in range(2, e):
            for i in range(1, j):
                if gcd(gcd(e, j), i) > 1:
                    continue
                for four, test in ((False, 2*(j - i) == e), (True, 2*j == e + i and 2*i != e)):
                    if not test:
                        continue
                    if not four:
                        root, init, expect, label = (4 - o)*X**2, 3*j - 3*i, 170*X**4*(o - 4)**2, "omF != 4, p = m + 1/2"
                    elif 2*i < e:
                        root, init, expect, label = -(2*s + fmpq(3, 2)*H)*X, 3*j - 2*i, -2*X**3*H, "omF = 4, m < 1/2"
                    else:
                        root, init = -(720*s + 480*H)*X/302, e + 3*j - 4*i
                        expect, label = fmpq(32640, 151)*X**5*(2*H + 3*s), "omF = 4, m > 1/2"
                    extra = j - i
                    lowline = four and 2*i < e
                    cap = max(init + extra, 3*j - i if lowline else 0)
                    ray = Ray(e, j, i, four, cap)
                    A, B = ray.solve()
                    pf, low = ray.series("P", 3, A, B)
                    assert min(pf) == init, (e, j, i, four, min(pf), init)
                    assert red(pf[init], root) == 0
                    ray.cap = extra
                    q = ray.E({k - init: v for k, v in pf.items() if k - init <= extra}, A, B)
                    kk = min(q)
                    ans = red(q[kk], root)
                    assert ans == expect, (e, j, i, four, kk, ans)
                    if lowline:
                        ray.cap = cap
                        mf, _ = ray.series("M", 3, A, B)
                        L = KG["lGG"] + g**2
                        cubic = 3*KG["lGG"]*g + KG["mGGG"] + g**3
                        T = 6*KG["lFG"]*g + 13*L + 3*KG["mFGG"]
                        assert min(mf) == 3*j - 3*i and mf[min(mf)] == 4*b*X**3*cubic

                        def frozen(**vals):
                            vv = {k: subs_params(v, **vals) for k, v in mf.items()}
                            vv = {k: v for k, v in vv.items() if v != 0}
                            k0 = min(vv)
                            return k0, red(vv[k0], root)
                        U = {"mGGG": -3*KG["lGG"]*g - g**3}
                        k0, co = frozen(**U)
                        assert k0 == 3*j - 2*i and co == 4*b*X**2*T, (k0, co)
                        U["mFGG"] = -2*KG["lFG"]*g - fmpq(13, 3)*L
                        k0, co = frozen(**U)
                        if 3*i <= e:
                            assert k0 == 3*j - i and co.derivative(KN.index("y")) == 8*X*s, (e, j, i, k0, co)
                            sub = "3m <= 1: y-derivative 8Xs"
                        else:
                            assert k0 == 3*j + e - 4*i and co == 44*X**4*b*L, (k0, co)
                            k0, co = frozen(lGG=-g**2, mGGG=2*g**3, mFGG=-2*KG["lFG"]*g)
                            assert co == 4*X**2*Z*(43*H + 55*s), (e, j, i, co)
                            sub = "3m > 1: 44 b X^4 L, then 4 X^2 Z (43H + 55s)"
                        counts[sub] = counts.get(sub, 0) + 1
                    counts[label] = counts.get(label, 0) + 1
        print("e", e, counts, round(time.time() - t0, 1), "s", flush=True)
    return counts


def half():
    xx, ss, zz, gg, hh = sp.symbols("X s Z omG hF")
    groups = {}
    for e in range(4, 24, 2):
        i = e//2
        for j in range(i + 1, e):
            if gcd(gcd(e, j), i) > 1:
                continue
            init = 3*j + min(-2*i, e - i - 2*j)
            cap = init + e
            ray = Ray(e, j, i, True, cap)
            A, B = ray.solve()
            pf, _ = ray.series("P", 3, A, B)
            assert min(pf) == init
            ray.cap = e
            df = ray.E({k - init: v for k, v in pf.items() if k - init <= e}, A, B)
            HH = hh*gg
            if 4*j < 3*e:
                gen, root = xx, -(8*ss + 6*HH)/(720*ss + 480*HH)
                expected, label = xx*(3*HH + 4*ss)*(13*HH + 16*ss)/(60*(2*HH + 3*ss)), "below 3/4"
            elif 4*j > 3*e:
                gen, root = xx, sp.Rational(-2, 151)
                expected, label = 3744*zz**2/sp.Integer(22801), "above 3/4"
            else:
                gen, root = zz, -xx*((8*ss + 6*HH) + (720*ss + 480*HH)*xx**2)/(4 + 302*xx**2)
                T = xx**2
                expected = 2*xx**3*((32640*T*T + 365*T - 2)*HH + (48960*T*T + 1008*T)*ss)/(151*T + 2)
                label = "at 3/4"
            rd = lambda co: sp.cancel(sp.rem(sym(co), gen**2 - root, gen))
            assert rd(pf[init]) == 0, (e, j, i)
            k = min(df)
            dp = rd(df[k])
            assert sp.cancel(dp - expected) == 0, (e, j, i, sp.factor(dp))
            groups[label] = groups.get(label, 0) + 1
    return groups


def corner():
    cap = 18
    ray = Ray(4, 3, 2, True, cap)
    A, B = ray.solve()
    pf, _ = ray.series("P", 3, A, B)
    X0, S0, Z0, Hs = sp.symbols("X s Z H")
    Tt = X0**2
    V2 = -X0*((8*S0 + 6*Hs) + (720*S0 + 480*Hs)*Tt)/(4 + 302*Tt)

    def reduced(a):
        e = sym(a).subs(sp.Symbol("omG"), Hs/sp.Symbol("hF"))
        return sp.factor(sp.cancel(sp.rem(sp.cancel(e), Z0**2 - V2, Z0)))
    f, order, out = pf, cap, []
    for n in range(3):
        k = min(f)
        order -= k
        v = reduced(f[k])
        out.append(v)
        print("corner P", n, "order", k, "reduced:", v, flush=True)
        ray.cap = order
        f = ray.E({l - k: q for l, q in f.items()}, A, B)
    T = Tt
    first = 2*X0**3*((32640*T**2 + 365*T - 2)*Hs + (48960*T**2 + 1008*T)*S0)/(151*T + 2)
    second = -2*X0**4*((704640*T**2 + 9005*T - 26)*Hs + (1056960*T**2 + 21024*T)*S0)/(151*T + 2)
    assert out[0] == 0 and sp.cancel(out[1] - first) == 0 and sp.cancel(out[2] - second) == 0
    Sc = -Hs*(32640*T**2 + 365*T - 2)/(48960*T**2 + 1008*T)
    gen = sp.factor(second.subs(S0, Sc))
    print("corner: second at s from the first =", gen, flush=True)
    assert sp.cancel(gen + 10*Hs*T**2*(728*T + 11)/(340*T + 7)) == 0
    ct = sp.Rational(-7, 340)
    print("corner, H = 0: first forces T = -7/340 (48960 T^2 + 1008 T = 0, T != 0); second's s-coefficient there:",
          sp.factor(((1056960*T**2 + 21024*T)).subs(X0**2, ct)), "; first's H-coefficient at T = -7/340:",
          (32640*T**2 + 365*T - 2).subs(X0**2, ct), flush=True)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "lines":
        print("tie lines:", lines(int(sys.argv[2])), flush=True)
    elif mode == "half":
        print("half wall:", half(), flush=True)
    elif mode == "corner":
        corner()
    print("time", round(time.time() - t0, 1), "s; EXIT 0")
