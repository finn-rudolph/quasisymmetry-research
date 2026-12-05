"""Fork L (X86 verdict 12): ordinary-chart check off the fibre (g != 0) at sample rational rate pairs (r, h):
on the graph of W30, W31 (unknown series N = n/A, Z = z/A, rates fixed), the H30 coefficients of A^0, A^1 and the
nonradial rows' coefficients of A^0, A^1, A^2 vanish (o, eta, chi symbolic), i.e. the orders A^2 radial / A^3
nonradial also hold off the fibre (samples only, CLAIM level). Same engine, top part and tables as exc_lim.py.
Usage: exc_ord.py P1|P2 c d r1 h1 r2 h2 ..."""
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from exc_lim import P1, P2, KP, NF, build, tables, sconst, smul, sadd, sinv, SMALL  # noqa: E402


def run_ord(tabs, r0, h0, N=5, newton=4):
    one = KP.const(1)
    W = KP.gen("w")
    Aser = [KP(), one] + [KP()] * (N - 1)
    U = sconst(KP.const((1 + r0) / 16), N)
    V = sconst(KP.const((1 + h0) / 16), N)
    Fb = sadd(sadd(U, V), [u * NF(-16) for u in smul(U, V, N)])

    def evaluate(Nser, Zser):
        n, z = smul(Aser, Nser, N), smul(Aser, Zser, N)
        T = smul(smul(smul(Aser, Aser, N), sconst(W, N), N), sinv(sadd(Fb, n), N), N)
        vals = dict(zip(SMALL, (U, V, n, z, Aser, T)))
        pw = {}

        def power(nm, k):
            if (nm, k) not in pw:
                pw[(nm, k)] = sconst(one, N) if k == 0 else smul(power(nm, k - 1), vals[nm], N)
            return pw[(nm, k)]
        out = {}
        for key, tab in tabs.items():
            acc = [KP()] * (N + 1)
            for mon, cf in tab.items():
                if sum(mon[2:5]) + 2 * mon[5] > N:
                    continue
                ser = sconst(one, N)
                for nm, kk in zip(SMALL, mon):
                    if kk:
                        ser = smul(ser, power(nm, kk), N)
                acc = sadd(acc, [s * cf for s in ser])
            out[key] = acc
        return out
    Nser, Zser = [KP()] * (N + 1), [KP()] * (N + 1)
    base = evaluate(Nser, Zser)
    qN, qZ = evaluate(sconst(one, N), Zser), evaluate(Nser, sconst(one, N))
    m = {k: (qN[k][1] - base[k][1], qZ[k][1] - base[k][1]) for k in ("W30", "W31")}
    det = m["W30"][0] * m["W31"][1] - m["W30"][1] * m["W31"][0]
    assert det.is_const() and det, "(n, z) minor"
    idet = det.inv()
    for j in range(0, newton + 1):
        b = evaluate(Nser, Zser)
        u, v = b["W30"][j + 1], b["W31"][j + 1]
        dn = idet * (m["W31"][1] * u - m["W30"][1] * v)
        dz = idet * (m["W30"][0] * v - m["W31"][0] * u)
        Nser = Nser[:j] + [Nser[j] - dn] + Nser[j + 1:]
        Zser = Zser[:j] + [Zser[j] - dz] + Zser[j + 1:]
    vals = evaluate(Nser, Zser)
    assert all(not vals[k][j] for k in ("W30", "W31") for j in range(newton + 2)), "graph not solved"
    return vals


def main():
    t0 = time.time()
    prof = P1 if sys.argv[1] == "P1" else P2
    c, d = Fr(sys.argv[2]), Fr(sys.argv[3])
    rates = [(Fr(sys.argv[i]), Fr(sys.argv[i + 1])) for i in range(4, len(sys.argv), 2)]
    names, top = build(prof)
    tabs = tables(names, top, prof, c, d)
    for r0, h0 in rates:
        g = 3 * h0 * r0 - h0 - r0 - 1
        vals = run_ord(tabs, r0, h0)
        out = []
        for k, y in vals.items():
            if k in ("W30", "W31"):
                continue
            lo = 2 if k == "H30" else 3
            out.append(f"{k}: zero below A^{lo} {all(not y[j] for j in range(lo))}, A^{lo} nonzero {bool(y[lo])}")
        print("rates", (str(r0), str(h0)), "g =", g, "|", "; ".join(out), round(time.time() - t0, 1), "s", flush=True)
    print("complete")


if __name__ == "__main__":
    main()
