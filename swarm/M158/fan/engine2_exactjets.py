"""Check of engine 2's limit-first shortcut: evaluate rows on the FRAME WITH jets (exact jet polynomials per key) and
compare the key set with engine 1's (which has no zero-limit keys).  Usage: engine2_exactjets.py C3,L4_W11"""
import sys
sys.argv = [sys.argv[0]] + (sys.argv[1:] if len(sys.argv) > 1 else ["C3"])
rows = sys.argv[1].split(",")
sys.argv = sys.argv[:1]
sys.path.insert(0, "swarm/M158/fan")
import engine2 as E2
import fanlib as FL
names, raw = FL.load_rows()
cache = {}
def mv(keys):
    keys = tuple(sorted(keys))
    if keys in cache: return cache[keys]
    r = E2.Q.c(E2.ONE) if not keys else mv(keys[:-1]) * E2.FRAME[keys[-1]]
    cache[keys] = r
    return r
for r in rows:
    tot = E2.Q({})
    for nm, wgt in E2.POL[r]:
        for co, mono in E2.RAW[nm]:
            cst = E2.C2.constant(E2.fmpq(co.numerator, co.denominator)) * wgt
            keys = []
            for v, e in mono.items():
                if v in E2.CONSTS: cst = cst * E2.g[v] ** e
                else: keys += [v] * e
            tot = tot + mv(keys).scale(cst)
    nz = {k for k, v in tot.t.items() if v != 0}
    g1 = set(FL.groups_of(names, raw[r], "xz"))
    print(r, "exact-jet nonzero keys:", len(nz), " engine 1 keys:", len(g1), " equal sets:", nz == g1, flush=True)
