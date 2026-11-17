import sys, os, time, itertools
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
guards = ['g0', 'h0', '16*h0+g0']
S = SLP(os.path.join(RUNS, 'iib_L9.json'), guards)
order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
n = S.gen['nr3']
for k in active:
    S.set_shadow(k, n)
cof = [S.cof(k) for k in active]
# all pairwise differences / combinations that are linear in (a2, n) and free of a3, a4
def islin(f):
    dg = dict(zip(S.names, f.degrees()))
    if dg['a3v'] or dg['a4v']:
        return False
    # total degree in (a2, n) <= 1
    ia, inn = S.ix['a2v'], S.ix['nr3']
    return all(m[ia] + m[inn] <= 1 for m in f.monoms())
lin = []
for i, f in enumerate(cof):
    if islin(f):
        lin.append(('f%d' % (i + 1), f))
for i in range(len(cof)):
    for j in range(i + 1, len(cof)):
        fi, fj = cof[i], cof[j]
        # same a3 coefficient?
        ci, cj = S.coef(fi, 'a3v', 1), S.coef(fj, 'a3v', 1)
        if ci.is_zero() or cj.is_zero() or S.deg(fi, 'a4v') or S.deg(fj, 'a4v'):
            continue
        gg = ci.gcd(cj)
        d = fi * divmod(cj, gg)[0] - fj * divmod(ci, gg)[0]
        if islin(d) and not d.is_zero():
            lin.append(('f%d,f%d' % (i + 1, j + 1), S.strip(d)[1]))
print('linear relations in (a2, n):', [(nm, len(f)) for nm, f in lin])
rows = []
for nm, f in lin:
    al = S.coef(f, 'a2v', 1); be = S.coef(f, 'nr3', 1); ga = S.coef(S.coef(f, 'a2v', 0), 'nr3', 0)
    rows.append((nm, al, be, ga))
    print('  %s: alpha %s | beta %s | gamma %d terms deg (%d,%d)' % (nm, al.factor(), be.factor(), len(ga), S.deg(ga, 'h0'), S.deg(ga, 'g0')))
minors = []
for (n1, a1, b1, c1), (n2, a2_, b2, c2), (n3, a3_, b3, c3) in itertools.combinations(rows, 3):
    D = a1 * (b2 * c3 - b3 * c2) - b1 * (a2_ * c3 - a3_ * c2) + c1 * (a2_ * b3 - a3_ * b2)
    d, q = S.strip(D)
    print('minor (%s | %s | %s): %d terms; stripped: %d terms, deg (%d,%d); factors %s' % (n1, n2, n3, len(D), len(q), S.deg(q, 'h0'), S.deg(q, 'g0'),
          [(len(fq), e) for fq, e in q.factor()[1]]))
    if not q.is_zero():
        minors.append(q)
scr = 'ring r = 0, (h0,g0), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\nprint("SIZE"); size(G); print("DIM"); dim(G); vdim(G); G;\n' % ',\n'.join(str(f) for f in minors)
scr += 'poly GG = g0*h0*(16*h0+g0);\nint M;\nfor (M = 1; M <= 12; M++) { if (reduce(GG^M, G) == 0) { print("POWER"); M; break; } }\nquit;\n'
print(singular(scr, 300)[:1500])
