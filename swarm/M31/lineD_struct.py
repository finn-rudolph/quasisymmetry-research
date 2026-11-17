"""Line D (g0 = -16 h0), target s1, structured elimination with bookkeeping (SLP):
   18 polys in (a2, n, s1; h) -> reduce modulo E1 (quadratic in a2, leading coefficient 144 s1: a guard for this target)
   to polys linear in a2 -> cross-determinants and resultants in Q[n, s1, h] -> Singular in three variables.
usage: lineD_struct.py [explore|cert]"""
import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iib_cert import *
mode = sys.argv[1] if len(sys.argv) > 1 else 'explore'
S = SLP(os.path.join(RUNS, 'iib_A_L10.json'), ['h0', 's1v'], extra_names=['tt'])
order = ['s2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6', 's6v', 'ni7', 'nr7']
S.note('line D of (AX)(ii-b): g0 = -16 h0, stage 10, target s1 (guards h0, s1v)')
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
act2, piv2 = linear_elim(S, active, ['a3v', 'a4v', 'a5v', 'a6v'], pars=('h0', 's1v'), verbose=False)
info = sorted((S.stage[k], len(S.el[k]), S.deg(S.el[k], 'a2v'), k) for k in act2)
kE1 = info[0][3]
assert S.deg(S.el[kE1], 'a2v') == 2 and len(S.el[kE1]) == 18
def red_mod_E1(k):
    """reduce the a2-degree of element k below 2 using E1 (pseudo-division; multiplier lc(E1) = 144 s1 is a guard)"""
    E1 = S.el[kE1]
    lc = S.coef(E1, 'a2v', 2)
    a2 = S.gen['a2v']
    while k is not None and S.deg(S.el[k], 'a2v') >= 2:
        f = S.el[k]; d = S.deg(f, 'a2v')
        cf = S.coef(f, 'a2v', d)
        k = S.step([(k, lc), (kE1, -cf * a2 ** (d - 2))])
    return k
lin = []
for st, nt, dg, k in info[1:]:
    k2 = red_mod_E1(k)
    if k2 is not None and S.deg(S.el[k2], 'a2v') == 1:
        lin.append(k2)
    elif k2 is not None:
        print('   element without a2 after reduction: %d terms' % len(S.el[k2]))
lin = dedupe(S, lin)
print('%d polys linear in a2 after reduction mod E1: terms %s' % (len(lin), [len(S.el[k]) for k in lin]), flush=True)
lin.sort(key=lambda k: len(S.el[k]))
# cross-determinants with the smallest few, and the resultant of E1 with the smallest
G = []
base = lin[:3]
for i, ki in enumerate(base):
    Ai, Bi = S.coef(S.el[ki], 'a2v', 1), S.coef(S.el[ki], 'a2v', 0)
    for kj in lin:
        if kj == ki or (kj in base and base.index(kj) < i):
            continue
        Aj = S.coef(S.el[kj], 'a2v', 1)
        kd = S.step([(kj, Ai), (ki, -Aj)])
        if kd is not None:
            assert S.deg(S.el[kd], 'a2v') == 0
            G.append(kd)
    kr = S.psub(kE1, ki, 'a2v')          # Ai^2 E1(a2 = -Bi/Ai)
    if kr is not None:
        G.append(kr)
G = dedupe(S, G)
polys = [S.el[k] for k in G]
print('%d elements in Q[n, s1, h]: terms %s; degrees (n, s1, h) %s' % (len(G), [len(f) for f in polys], [(S.deg(f, 'nr3'), S.deg(f, 's1v'), S.deg(f, 'h0')) for f in polys]), flush=True)
t0 = time.time()
scr = 'ring r = 0, (nr3,s1v,h0), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\nprint("STD size " + string(size(G)) + " dim " + string(dim(G)));\nint i; for (i = 1; i <= size(G); i++) { if (size(G[i]) < 4) { print(G[i]); } }\n' % ',\n'.join(str(f) for f in polys)
scr += 'int M; int N; for (N = 0; N <= 10; N++) { for (M = 0; M <= 10; M++) { if (reduce(s1v^N*h0^M, G) == 0) { print("IN: s1^" + string(N) + " h^" + string(M)); M = 100; N = 100; } } }\nquit;\n'
if mode == 'explore':
    out = singular(scr, 900)
    print(out[-600:], '(%.1fs)' % (time.time() - t0))
