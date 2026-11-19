"""Write Singular scripts for chart B mod p: point / line (t as ring var or as parameter).
usage: mksing.py mode p h g [dh dg] [rows=all|9] [task=lift|std] > out.sing
mode: point (h,g numbers); lineT (h=h+dh*t, g=g+dg*t, t a ring variable); lineP (t a parameter)"""
import sys, json
from fractions import Fraction
S = sys.argv
mode, p = S[1], int(S[2])
h, g = int(S[3]), int(S[4])
dh = dg = 0
k = 5
if mode != 'point':
    dh, dg = int(S[5]), int(S[6]); k = 7
rowsel = S[k] if len(S) > k else 'all'
task = S[k+1] if len(S) > k+1 else 'lift'
D = json.load(open(S[-1] if S[-1].endswith('.json') else '/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M53/planeB_Q.json'))
V = D['vars']
jet = [v for v in V if v not in ('h0', 'g0')]
def coef(c):
    f = Fraction(c); return f.numerator * pow(f.denominator, -1, p) % p
if mode == 'point':
    H, G = str(h % p), str(g % p)
else:
    H = '(%d+%d*t)' % (h, dh); G = '(%d+%d*t)' % (g, dg)
def poly(terms):
    out = []
    for e, c in terms.items():
        e = list(map(int, e.split(',')))
        m = []
        for v, k_ in zip(V, e):
            if k_ == 0: continue
            name = {'h0': 'HH', 'g0': 'GG'}.get(v, v)
            m.append('%s^%d' % (name, k_))
        out.append('%d%s' % (coef(c), ('*' + '*'.join(m)) if m else ''))
    return '+'.join(out) if out else '0'
rows = [r for r in D['rows'] if rowsel == 'all' or r['stage'] == int(rowsel)]
vars_ = jet + ['tt']
if mode == 'lineT':
    ring = 'ring r = %d, (%s), dp;' % (p, ','.join(['t'] + vars_))
elif mode == 'lineP':
    ring = 'ring r = (%d,t), (%s), dp;' % (p, ','.join(vars_))
else:
    ring = 'ring r = %d, (%s), dp;' % (p, ','.join(vars_))
print('option(redSB);', ring)
print('poly HH = %s; poly GG = %s;' % (H, G))
print('ideal I =')
print(',\n'.join(poly(r['terms']) for r in rows) + ',')
print('(%s)*tt-1;' % poly(D['guard']))
print('int t0 = timer; system("--ticks-per-sec",1000); t0 = timer;')
if task == 'std':
    print('ideal J = std(I); print("STD " + string(size(J)) + " " + string(J[1]) + " ms " + string(timer-t0));')
else:
    print('matrix T = lift(I, ideal(1)); print("LIFT ms " + string(timer-t0));')
    print('int i; int tot = 0; for (i=1;i<=nrows(T);i++){ tot = tot + size(T[i,1]); print("COF " + string(i) + " terms " + string(size(T[i,1])) + " deg " + string(deg(T[i,1]))); } print("TOTAL " + string(tot));')
    if mode == 'lineT':
        print('int mt = 0; int j; for (i=1;i<=nrows(T);i++){ for(j=1;j<=size(T[i,1]);j++){ if (leadexp(T[i,1][j])[1] > mt) {mt = leadexp(T[i,1][j])[1];} } } print("MAXTDEG " + string(mt));')
print('quit;')
