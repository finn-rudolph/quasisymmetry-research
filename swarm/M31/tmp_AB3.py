import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
guards = ['g0', 'h0', '16*h0+g0']
S = SLP(os.path.join(RUNS, 'iib_L9.json'), guards, extra_names=['tt'])
order = ['s1v', 's2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
n = S.gen['nr3']
for k in active:
    S.set_shadow(k, n)
for k in active:
    f = S.cof(k)
    print(len(f), 'terms; coefficient of n:', S.coef(f, 'nr3', 1).factor() if S.deg(f, 'nr3') == 1 and len(S.coef(f, 'nr3', 1)) < 6 else S.deg(f, 'nr3'),
          '; a3:', S.coef(f, 'a3v', 1).factor() if S.deg(f, 'a3v') == 1 and len(S.coef(f, 'a3v', 1)) < 6 else S.deg(f, 'a3v'),
          '; a4:', S.coef(f, 'a4v', 1).factor() if S.deg(f, 'a4v') == 1 and len(S.coef(f, 'a4v', 1)) < 6 else S.deg(f, 'a4v'))
# eliminate n, a3, a4 with guard pivots
act2, piv2 = linear_elim(S, active, ['nr3', 'a3v', 'a4v'])
print('after (n, a3, a4): %d elements; cofactor terms %s; degrees in a2 %s' % (len(act2), [len(S.cof(k)) for k in act2], [S.deg(S.cof(k), 'a2v') for k in act2]))
cof = [S.cof(k) for k in act2]
for f in cof:
    assert all(dd == 0 or S.names[i] in ('h0', 'g0', 'a2v') for i, dd in enumerate(f.degrees()))
t0 = time.time()
scr = 'ring r = 0, (a2v,h0,g0), dp;\noption(redSB);\nideal I = %s;\nideal G = std(I);\nprint("SIZE"); size(G); print("DIM"); dim(G); vdim(G);\n' % ',\n'.join(str(f) for f in cof)
scr += 'poly GG = g0*h0*(16*h0+g0);\nint M;\nfor (M = 1; M <= 12; M++) { if (reduce(GG^M, G) == 0) { print("POWER"); M; break; } }\n'
scr += 'ideal Gs = std(G); G;\nquit;\n'
out = singular(scr, 600)
print(out[:3000], '%.1fs' % (time.time() - t0))
