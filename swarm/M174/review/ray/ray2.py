# Ray solutions D(X) = mu*E(X) of the chart field at zero constants (weights t -2; c d a u v 1; eta 2), mu = 1.
# A ray solution with t c d != 0 gives a D-stable prime of trdeg 1 on which D moves (its scaling orbit).
import re, sys
import sympy as sp
src = open(sys.argv[1]).read()
names = ['t','c','d','a','u','v','e','ti','ci','di','dl','hF','hFF','hFFF','hFFFF','omF','omG','lFF','lFG','lGG','mFFF','mFFG','mFGG','mGGG']
S = {n: sp.Symbol(n) for n in names}
t,c,d,a,u,v,e = [S[n] for n in names[:7]]
def factors(m):
    out=[]
    while m>0:
        n=m-1; out.append(n%24); m=n//24
    return out
terms = dict(re.findall(r'def (\w+_terms\d+) : List \(ℤ × ℕ\) :=\s*\[(.*?)\]', src, re.S))
tables = {}
for name, scale, chunks in re.findall(r'def (\w+) : TermTable where\s*scale := ([^\n]*)\n\s*chunks := \[(.*?)\]', src, re.S):
    if not name.startswith('D_'): continue
    num, den = [int(x) for x in scale.split('/')]
    expr = 0
    for ch in [x.strip() for x in chunks.split(',')]:
        for cc, m in re.findall(r'\((-?\d+),\s*(\d+)\)', terms[ch]):
            mon = sp.Integer(int(cc))
            for i in factors(int(m)): mon *= S[names[i]]
            expr += mon
    tables[name] = sp.Rational(num, den) * expr
zero = {S[n]: 0 for n in names[10:]}
inv = {S['ti']: 1/t, S['ci']: 1/c, S['di']: 1/d}
F = {k: sp.expand(tables['D_'+k].subs(zero).subs(inv)) for k in ['t','c','d','a','u','v','e']}
w = {t:-2, c:1, d:1, a:1, u:1, v:1, e:2}
lam = sp.Symbol('lam', positive=True)
for k_, x in zip('tcdauve', [t,c,d,a,u,v,e]):
    diff = sp.expand(F[k_].subs({y: lam**w[y]*y for y in w}, simultaneous=True) - lam**(w[x]+1)*F[k_])
    print('weighted homogeneous', k_, diff == 0, flush=True)
mu = 1
for a0 in [0, -mu]:
    sub = {a: a0}
    sub[d] = a0 - mu - c
    sub[u] = sp.expand(mu - 2*c + 2*sub[d])
    sub[v] = sp.expand(mu + 2*c - 2*sub[d])
    sub[e] = sp.expand((mu*(sub[u]-sub[v]) + sub[u]**2 - sub[v]**2)/2)
    chk = [sp.simplify(F[k_].subs(sub) - mu*w[x]*sub.get(x, x)) for k_, x in zip('tcda', [t,c,d,a])]
    print('a0 =', a0, 'first four equations hold:', chk, flush=True)
    E1 = sp.numer(sp.together(sp.expand(F['u'].subs(sub) - mu*sub[u])))
    E2 = sp.numer(sp.together(sp.expand(F['e'].subs(sub) - 2*mu*sub[e])))
    E3 = sp.numer(sp.together(sp.expand(F['v'].subs(sub) - mu*sub[v])))
    print(' degrees', sp.Poly(E1, t, c).total_degree(), sp.Poly(E2, t, c).total_degree(), flush=True)
    R = sp.factor(sp.resultant(E1, E2, t))
    print(' resultant in c:', R, flush=True)
    for fac, _ in sp.factor_list(R)[1]:
        if fac.free_symbols != {c}: continue
        for cr in sp.Poly(fac, c).nroots(n=30):
            if abs(cr) < 1e-12: continue
            # common t roots
            p1 = sp.Poly(sp.expand(E1.subs(c, cr)), t)
            for tr in p1.nroots(n=30):
                if abs(tr) < 1e-12: continue
                r2 = complex(E2.subs({c: cr, t: tr})); r3 = complex(E3.subs({c: cr, t: tr}))
                dd = complex(sub[d].subs(c, cr))
                if abs(r2) < 1e-8 and abs(r3) < 1e-8 and abs(dd) > 1e-12:
                    print('  RAY SOLUTION: c =', complex(cr), 't =', complex(tr), 'd =', dd, flush=True)
