"""Order 8: reduce the normalized order-8 entries modulo the order <= 7 system (M179's own table, mod p, with
b20, b02, c30, c21, c03 symbolic; other profile constants random).

System through order 7 (reduce7.py): b20 <- Q2_2, c30 <- realC_2, L1 = 0, w = c21 - c03 <- realC_3 (pivot aw =
(3/8)(X0^2+1)/nu), 1 + 2 X0^2 = 0, Omega7 = 0 (linear in Z0, pivot cz; guard cz != 0).
Run: swarm/M179/run.sh swarm/M179/reduce8.py <table.json> <prime>
"""
import sys

import reduce7 as R

ch, g, sub, pseudo, lin = R.ch, R.g, R.sub, R.pseudo, R.lin
X0 = g["X0"]


def modX(p):
    i = ch.idx["X0"]
    out = ch.zero
    for e in range(max(p.degrees()[i], 0) + 1):
        c = ch.red(p.coefficient_of(i, e))
        if c:
            out = out + c * X0 ** (e % 2) * ch.ctx.constant(-1) ** (e // 2) / 2 ** (e // 2)
    return ch.red(out)


aw, bw = R.aw, R.bw
Om = modX(R.Om)
cz, rz = lin(Om, "Z0")
print("Omega7 at X0^2=-1/2: Z0 coefficient", cz)


def full(e):
    e = sub(R.red2(e), "L1", ch.zero)
    if e:
        e = pseudo(e, aw, bw, "dX")
    if e:
        e = modX(e)
    if e:
        e = modX(pseudo(e, cz, rz, "Z0"))     # products in pseudo() are reduced mod 2 X0^2 + 1 again
    return e


print("check: order-7 entries vanish on the order <= 7 system:")
for n in sorted(R.rows):
    if 7 in R.rows[n]:
        print("   ", n, "[7] ->", "0" if not full(R.rows[n][7]) else "NONZERO")
res = {}
print("order-8 entries:")
for n in sorted(R.rows):
    if 8 in R.rows[n]:
        e = full(R.rows[n][8])
        res[n] = e
        print("   %-5s [8]: raw %d terms -> %d terms, variables %s" % (n, len(R.rows[n][8]), len(e), R.vs(e)))
        if e:
            print("        ", str(e)[:1200])
print("\nL2 structure of the order-8 residues:")
iL = ch.idx["L2"]
lin2 = {}
for n, e in res.items():
    if not e:
        continue
    dL = max(e.degrees()[iL], 0)
    a = modX(e.coefficient_of(iL, 1)) if dL >= 1 else ch.zero
    b = modX(e.coefficient_of(iL, 0))
    lin2[n] = (a, b)
    print("   %-4s: degree %d in L2; L2-coefficient %d terms, variables %s" % (n, dL, len(a), R.vs(a)))
    if a and len(a) < 30:
        print("         L2-coefficient:", a)
names8 = list(lin2)
print("eliminants a_i b_j - a_j b_i (L2 eliminated), reduced mod 2X0^2+1:")
elim = {}
for i in range(len(names8)):
    for j in range(i + 1, len(names8)):
        ai, bi = lin2[names8[i]]
        aj, bj = lin2[names8[j]]
        e = modX(ch.red(ai * bj - aj * bi))
        elim[names8[i], names8[j]] = e
        print("   (%s,%s): %d terms, variables %s, degrees K %d nu %d" % (
            names8[i], names8[j], len(e), R.vs(e), e.degrees()[ch.idx["K"]] if e else -1,
            e.degrees()[ch.idx["nu"]] if e else -1))
print("REDUCE8_DONE")
