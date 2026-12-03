"""Referee's own check of X78 regular_center.md, flat parabolic profile (h=g=0): t-adic solve of S and D^2 Y from
H30-38/3 C3 and W11, then C3 and W30. Own Frenet dictionary as in frenet_regular.py; rows from res_L45/C3 only.
Ring Q[T,x,ix,Y,P,b] with T^2=t; S=sum_{n>=1} t^n s_n, D^2Y=sum_{n>=0} t^n z_n, z_0=xP (lane's leading trace).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flint import fmpq, fmpq_mpoly_ctx
from frenet_regular import load_rows, PARAMS

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
names = ("T", "x", "ix", "Y", "P", "b", "sig", "zet")
R = fmpq_mpoly_ctx.get(names)
T, x, ix, Y, P, b, sig, zet = R.gens()
zero, one = R.constant(0), R.constant(1)
MAXT = 2*N + 2   # D never lowers T-degree; W30 lane order 3 = T^8


def red(f):
    if f == 0:
        return f
    out = {}
    for e, c in f.to_dict().items():
        if e[0] > MAXT:
            continue
        i = min(e[1], e[2])
        k = (e[0], e[1]-i, e[2]-i) + e[3:]
        out[k] = out.get(k, 0) + c
    return R.from_dict({k: c for k, c in out.items() if c != 0})


s = [zero]*(N+1)   # s[n], n>=1
z = [x*P] + [zero]*N


def field(nsym):
    """D on generators; the unknown at order nsym enters as sig (S) and zet (D^2 Y), with D sig = D zet = 0
    placeholders (their derivatives are tested separately)."""
    S = sum((T**(2*n)*s[n] for n in range(1, N+1)), zero) + T**(2*nsym)*sig
    DP = sum((T**(2*n)*z[n] for n in range(0, N+1)), zero) + T**(2*nsym)*zet
    Dx = -x**2 + 2*b*T**2*Y - b**2*T**4
    return {0: red(T*(S - x)), 1: Dx, 2: red(-ix**2*Dx), 3: P, 4: red(DP)}


def D(f, fld):
    out = zero
    for i, v in fld.items():
        df = f.derivative(i)
        if df != 0:
            out += df*v
    return red(out)


rows = load_rows()
pol = {"C3": rows["C3"], "W11": rows["L4_W11"],
       "H30": sum((rows[f"L4_H{j}{3-j}"] for j in range(4)), []),
       "W30": rows["L5_W12"] + rows["L5_W21"]}
prof = {p: zero for p in PARAMS}
prof.update(omF=R.constant(4), lFF=R.constant(-4), mFFF=R.constant(8))


def evaluate(nsym):
    fld = field(nsym)
    S = fld[0]*0  # unused
    Sfull = sum((T**(2*n)*s[n] for n in range(1, N+1)), zero) + T**(2*nsym)*sig
    spn = b*T**2 - Y
    a_, b_ = x + b*T**2, x - b*T**2
    val = {"K0": (1, one), "Kb0": (1, one), "u0": (-1, one), "ub0": (-1, one), "g0": (1, a_), "gb0": (1, b_)}
    q, qb = (Sfull + Y)*fmpq(1, 2), (Sfull - Y)*fmpq(1, 2)
    for j in range(6):
        val[f"Q{j}"], val[f"Qb{j}"] = (0, red(q)), (0, red(qb))
        q, qb = D(q, fld) + 2*spn*q, D(qb, fld) - 2*spn*qb
    for p in PARAMS:
        val[p] = (0, prof[p])
    out = {}
    for k, terms in pol.items():
        top = max(sum(val[v][0]*e for v, e in m) for _, m in terms)
        f = zero
        for c, m in terms:
            w = sum(val[v][0]*e for v, e in m)
            g = R.constant(fmpq(c.numerator, c.denominator))
            for v, e in m:
                g = red(g*val[v][1]**e)
            f += g*T**(top-w)
        out[k] = red(f)
    return out


def coef(f, k):
    return R.from_dict({(0,)+e[1:]: c for e, c in f.to_dict().items() if e[0] == k}) if f != 0 else zero


# offsets: lane's t^n coefficient of a row = my T^(2n+off); determined empirically from where the unknowns enter
for n in range(1, N+1):
    ev = evaluate(n)
    A = ev["H30"] - fmpq(38, 3)*ev["C3"]
    W = ev["W11"]
    kA = min(k for k in range(MAXT+1) if coef(A, k) != 0 and coef(A, k).degrees()[6] > 0)
    kW = min(k for k in range(MAXT+1) if coef(W, k) != 0 and coef(W, k).degrees()[7] > 0)
    cA, cW = coef(A, kA), coef(W, kW)
    # lower orders must already vanish
    bad = [(nm, k, str(coef(F_, k))[:300]) for nm, F_, kk in (("A", A, kA), ("W", W, kW)) for k in range(kk) if coef(F_, k) != 0]
    if bad: print("NONZERO lower", bad); sys.exit(3)
    pA = cA.derivative(6); pW = cW.derivative(7)
    print(f"order {n}: A first unknown at T^{kA} pivot {pA} (sig-free part has zet: {cA.degrees()[7]}),"
          f" W at T^{kW} pivot {pW}", flush=True)
    assert cA.degrees()[6] == 1 and cW.degrees()[7] == 1
    assert cA.degrees()[7] == 0 and pA == fmpq(4, 3)*x
    s[n] = red(-(cA - pA*sig)*ix*fmpq(3, 4))
    ev = evaluate(n)          # s_n now explicit (true derivatives); sig enters nowhere below T^(2n)
    W = red(ev["W11"].compose(*[R.gens()[i] if i != 6 else zero for i in range(8)]))
    cW = coef(W, kW)
    assert all(coef(W, k) == 0 for k in range(kW)), [str(coef(W, k))[:200] for k in range(kW) if coef(W, k) != 0]
    pW = cW.derivative(7)
    assert pW == -2*one, pW
    z[n] = red((cW - pW*zet)*fmpq(1, 2))
ev = evaluate(N+1) if False else None
# final evaluation with all corrections, unknowns zero
sig0 = {6: zero, 7: zero}
fin = evaluate(N+5)  # nsym beyond range: T^(2(N+5)) beyond MAXT -> no effect
fin = {k: red(v.compose(*[R.gens()[i] if i not in (6, 7) else zero for i in range(8)])) for k, v in fin.items()}
A = fin["H30"] - fmpq(38, 3)*fin["C3"]
print("residual A orders through", [k for k in range(2*N+4) if coef(A, k) != 0][:3])
print("residual W11 orders", [k for k in range(2*N+6) if coef(fin["W11"], k) != 0][:3])
for k in range(0, 2*N+7):
    for nm in ("C3", "W30"):
        c = coef(fin[nm], k)
        if c != 0:
            # keep terms with low total (Y,P)-degree for display: lane's grading t-degree 2, Y,P degree each
            lowYP = R.from_dict({e: cc for e, cc in c.to_dict().items() if e[3]+e[4] <= 1})
            print(nm, f"T^{k}", "terms with (Y,P)-degree<=1:", lowYP)
