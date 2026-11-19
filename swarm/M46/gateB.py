"""M46 Gate B (positive control at z5): on the line p = (h, g, h + d) through a point of the drop plane h0 = s0
the stage-9 core must have a branch escaping to z5(p) with sigma ~ d^2.  Chart nr2 = 1, z5 = (4/h, 8/h^3, 4/(3h^2),
-2/h) (independent of s0).  Substitute sigma = d^2 s, S = z5 + d Y and expand in d:
   Psi_j(d; s, Y) = Phi_j(h, g, h + d; d^2 s, z5 + d Y) = d a_j(Y) + d^2 b_j(s, Y) + d^3 c_j(s, Y) + ...
a_j = J0(z5) Y at d = 0 (rank 1 on the plane).  Leading system: a(Y) = 0 for a row with a != 0 and, for the left
kernel K of the coefficient matrix of a, (K b)(s, Y) = 0.  Its solutions with s != 0 are the escaping branches.
The script writes the leading system, solves it with Singular over Q (primary decomposition + vdim), and prints
the solutions with s != 0 and the Jacobian of the leading system there (simple root => analytic branch by IFT).
usage: gateB.py [h,g = 1,-2] [rows = 9|all]"""
import sys, time
from fractions import Fraction
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpq_mat
from m46lib import load_core, chart_nr2, sing_poly
from singrun import run_sing

hg = [Fraction(v) for v in (sys.argv[1] if len(sys.argv) > 1 else '1,-2').split(',')]
rows = sys.argv[2] if len(sys.argv) > 2 else '9'
h, g = hg
ctx = fmpq_mpoly_ctx.get(('d', 's', 'Y1', 'Y2', 'Y3', 'Y4'), Ordering.lex)
D, Sg, Y1, Y2, Y3, Y4 = ctx.gens()


def fq(c):
    c = Fraction(c)
    return fmpq(c.numerator, c.denominator)


def const(c):
    return ctx.from_dict({(0,) * 6: fq(c)})


z5 = [4 / h, 8 / h**3, Fraction(4, 3) / h**2, -2 / h]
base = [const(z5[0]) + D * Y1, const(z5[1]) + D * Y2, const(z5[2]) + D * Y3, const(z5[3]) + D * Y4]
sig = D * D * Sg
s0 = const(h) + D
F = load_core()
idx = list(range(5)) if rows == '9' else list(range(19))
t0 = time.time()
NMAX = 3
Psi = []
for j in idx:
    ch = chart_nr2(F[j])
    # powers
    pw = {}

    def P(f, k, key):
        if (key, k) not in pw:
            pw[(key, k)] = f ** k if k else const(1)
        return pw[(key, k)]
    tot = ctx.from_dict({})
    for (k, e1, e2, e4, e5), cp in ch.items():
        if 2 * k > NMAX + 0 and False:
            continue
        cpoly = ctx.from_dict({})
        for (a, b, c), v in cp.items():
            cpoly = cpoly + const(Fraction(v) * h**a * g**b) * P(s0, c, 's0')
        tot = tot + cpoly * P(sig, k, 'sig') * P(base[0], e1, 0) * P(base[1], e2, 1) * P(base[2], e4, 2) * P(base[3], e5, 3)
    Psi.append(tot)
print('expanded %d rows  %.1fs' % (len(Psi), time.time() - t0), flush=True)


def dcoef(f, n):
    out = {}
    for mon, c in f.to_dict().items():
        if mon[0] == n:
            out[mon[1:]] = Fraction(int(c.p), int(c.q))
    return out


lowest = [min(m[0] for m in f.to_dict()) for f in Psi]
print('lowest d-orders of the rows:', lowest)
a = [dcoef(f, 1) for f in Psi]
b = [dcoef(f, 2) for f in Psi]
c3 = [dcoef(f, 3) for f in Psi]
# a_j are linear forms in Y: matrix (rows x 4)
lin = [[aj.get(tuple(1 if i == k else 0 for i in range(5)), Fraction(0)) for k in range(1, 5)] for aj in a]
for aj in a:
    assert all(sum(m) == 1 and m[0] == 0 for m in aj), 'a_j is not a linear form in Y'
M = fmpq_mat(len(lin), 4, [fq(v) for r in lin for v in r])
print('rank of the linear level a = J0(z5) at d = 0:', M.rank())
# left kernel of M: combinations with vanishing d-linear term
MT = fmpq_mat(4, len(lin), [fq(lin[i][k]) for k in range(4) for i in range(len(lin))])
# nullspace of M^T (vectors c with c^T M = 0): solve via rref of M^T
R, rk = MT.rref()
piv = []
r = 0
for col in range(len(lin)):
    if r < rk and R[r, col] != 0:
        piv.append(col)
        r += 1
free = [cidx for cidx in range(len(lin)) if cidx not in piv]
K = []
for fcol in free:
    v = [Fraction(0)] * len(lin)
    v[fcol] = Fraction(1)
    for r_i, pc in enumerate(piv):
        val = R[r_i, fcol]
        v[pc] = -Fraction(int(val.p), int(val.q))
    K.append(v)


def comb(v, polys):
    out = {}
    for cj, pj in zip(v, polys):
        if cj:
            for m, cc in pj.items():
                out[m] = out.get(m, 0) + cj * cc
    return {m: cc for m, cc in out.items() if cc}


names = ['s', 'Y1', 'Y2', 'Y3', 'Y4']
lead = [a[piv[i]] for i in range(len(piv))] + [comb(v, b) for v in K]
lead = [f for f in lead if f]
print('leading system: %d equations in (s, Y1..Y4); degrees %s' % (len(lead), [max(sum(m) for m in f) for f in lead]))
scr = 'LIB "primdec.lib";\nring r = 0,(s,Y1,Y2,Y3,Y4),dp;\noption(redSB);\n'
scr += 'ideal I = %s;\n' % ',\n'.join(sing_poly(f, names) for f in lead)
scr += 'ideal G = std(I); print("leading system: dim " + string(dim(G)) + " vdim " + string(vdim(G)));\n'
scr += 'ideal J = I; ideal J2 = quotient(J, ideal(s)); while (size(reduce(J2, std(J))) != 0) { J = J2; J2 = quotient(J, ideal(s)); } J = std(J); print("escaping part I : s^infinity: dim " + string(dim(J)) + " vdim " + string(vdim(J)));\nprint(J);\n'
scr += 'ideal Bd = std(I + ideal(s)); print("boundary part s = 0: dim " + string(dim(Bd)));\n'
scr += 'list L = minAssGTZ(I); int k; for (k = 1; k <= size(L); k++) { print("component " + string(k) + ": dim " + string(dim(std(L[k])))); print(std(L[k])); }\n'
scr += 'if (dim(J) == 0) { matrix Jm = jacob(I); ideal mins = minor(Jm, 5); ideal T = std(J + mins); print("escaping roots where all 5x5 minors of the Jacobian of the leading system vanish: " + string(vdim(T)) + " (0 = every escaping root is simple)"); }\n'
scr += 'quit;\n'
out, why, sec, peak = run_sing(scr.replace('LIB "primdec.lib";', 'LIB "primdec.lib"; LIB "elim.lib";'), timeout=600)
print('Singular: killed', why, '%.1fs' % sec)
print(out[-3500:])
