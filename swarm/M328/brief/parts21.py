"""M328 brief. Labelled real and imaginary parts of the two-end system of 21 at a sample (T, n), over F_p.

build(N, rows, tv, nv, P) -> (pv, [(label, poly)]); label = row + order + ('r' | 'i').
Two conjugate ends in M297's chart (swarm/M297/code/local.py): F(P) at j, F(Pbar) at -j with its own jets.
Re = (F(P) + F(Pbar))/2, Im = (F(P) - F(Pbar))/(2j). tv 'a/b' (T' = T, g > 0) or 'ja/b' (T' = -T, g < 0)."""
import sys
sys.path.insert(0, "swarm/M297/code")
sys.path.insert(0, ".")
from local import expand, PROF
from flint import fmpq_mpoly_ctx, nmod_mpoly_ctx


def build(N, ROWS, tv, nv, P=65537):
    JV = next(x for x in range(2, P) if x * x % P == P - 1)
    imag = tv.startswith("j")
    a, b = map(int, tv.lstrip("j").split("/"))
    Tval = a * pow(b, -1, P) % P
    if imag:
        Tval = Tval * JV % P
    unk = [f"{s}{i}" for i in range(1, N + 1) for s in "XUV"]
    vars_ = ["j", "T", "n", "h"] + PROF + unk
    R = fmpq_mpoly_ctx.get(vars_)
    G = dict(zip(vars_, R.gens()))
    S, eqs = expand(R, G, N, rows=ROWS, pairs={}, verbose=False)
    pv = PROF + unk + [u + "c" for u in unk]
    Rp = nmod_mpoly_ctx.get(pv, modulus=P)
    names = list(R.names())

    def to_p(f, copy):
        d = {}
        jv = JV if copy == 0 else P - JV
        tt = Tval if (copy == 0 or not imag) else (P - Tval) % P
        for mono, c in f.to_dict().items():
            e = dict(zip(names, map(int, mono)))
            co = int(c.p) * pow(int(c.q), -1, P) % P
            co = co * pow(jv, e["j"], P) * pow(tt, e["T"], P) * pow(nv, e["n"], P) * pow(pow(nv, -1, P), e["h"], P) % P
            key = [0] * len(pv)
            for nm, k in e.items():
                if k and nm not in ("j", "T", "n", "h"):
                    key[pv.index(nm + ("c" if copy == 1 and nm in unk else ""))] += k
            key = tuple(key)
            d[key] = (d.get(key, 0) + co) % P
        return Rp.from_dict({k: v for k, v in d.items() if v})

    inv2, invj = pow(2, -1, P), pow(JV, -1, P)
    out = []
    for s in ["R"] + list(ROWS):
        for m, f in enumerate(eqs[s]):
            if not f:
                continue
            f0, f1 = to_p(f, 0), to_p(f, 1)
            for lab, q in ((f"{s}{m}r", (f0 + f1) * inv2), (f"{s}{m}i", (f0 - f1) * inv2 * invj)):
                if q != 0:
                    out.append((lab, q))
    return pv, out
