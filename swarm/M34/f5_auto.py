"""Automatic staircase elimination of the linearised (L13) table (pickle of f0_fuchs.py).

Rows are processed by increasing absolute X-offset (R1 first, then T11_im, T11_re, D11_re, D11_im at the same offset);
each row is reduced with the relations found so far and, if non-zero, solved for its newest unknown (highest index; sig
before nr before ni).  Prints every pivot (factored) and the final relations.  Usage: f5_auto.py pickle [maxoff]"""
import sys
import sympy as sp
from f0lib import load, Stair
fn = sys.argv[1]
sd, rows, extra = load(fn)
maxoff = int(sys.argv[2]) if len(sys.argv) > 2 else 99
eqs = ['R1_im', 'T11_im', 'T11_re', 'D11_re', 'D11_im']
offs = sorted(set(o for (_, o) in rows))
St = Stair(sd, rows)
print('g series:', [str(sp.factor(x)) for x in extra['g'][:extra['M'] + 2]])
def rank(u):
    kind = {'s': 2, 'n': 1}[u[0]]
    if u.startswith('ni'):
        kind = 0
    idx = int(u[3:]) if u.startswith('sig') else int(u[2:])
    return (idx, kind)
C = extra['C']
shift = dict(zip(eqs, [int(x) for x in (sys.argv[3].split(',') if len(sys.argv) > 3 else '0,0,0,0,1'.split(','))]))
order = sorted(((o + shift[nm], eqs.index(nm), nm, o) for (nm, o) in rows), key=lambda t: t[:2])
for _, _, nm, o in order:
    if o + shift[nm] > maxoff:
        break
    if True:
        lf = St.row(nm, o)
        if not lf:
            print('%-7s[j%+d]: 0' % (nm, o)); continue
        u = max(lf, key=rank)
        if rank(u)[0] > C - 1:
            continue                      # too close to the truncation
        piv = sp.factor(lf[u])
        St.solve(lf, u, '%s[j%+d]' % (nm, o))
        rel = St.sub[u]
        s = St.show(rel, cut=200)
        print('%-7s[j%+d]: solve %-5s pivot %s\n      %s = %s' % (nm, o, u, str(piv)[:400], u, s))
print('\nforced to vanish:', sorted(u for u, r in St.sub.items() if not r))
