"""Referee: the wall faces (w = 1) at h_F = 0 from the statement's rows, own engine.  Residue variables:
X, L, dL, d2L, P, dP, d2P, B (= Zbar^2, a unit at w = 1).  Writes scratch/M154review/wall_faces_h0.pkl."""
import sys, pickle, time
import sympy as sp
sys.path.insert(0, 'swarm/M154/review')
import reng
from faces_own import SYM, to_sp
t0 = time.time()
hval = 0 if (len(sys.argv) < 2 or sys.argv[1] == '0') else None
eqs, _ = reng.load_equations()
eng = reng.Engine(6, h=hval)
ser = {}
for nm in ('E1', 'E2', 'R0', 'R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7'):
    ser[nm] = eng.convert(eqs[nm])[2].normalize()
    print(nm, 'lowest T^', ser[nm].o, flush=True)
Z = SYM['Z']
def lay(s, i=0): return to_sp(s.c[i])
# pairs with proportional lowest layers -> next-layer combinations
combos = {}
names = list(ser)
for i, a in enumerate(names):
    for bnm in names[i+1:]:
        fa, fb = sp.expand(lay(ser[a])), sp.expand(lay(ser[bnm]))
        r = sp.cancel(fa / fb)
        if r.is_number:
            k = ser[a].o - ser[bnm].o
            s = (ser[a] - ser[bnm].shiftT(k).scale(reng.ONE * reng.flint.fmpq(*sp.fraction(r)) if False else reng.ONE) ) if False else None
            print(f'  lowest layers proportional: {a} = {r} * T^{k} {bnm}')
            q = sp.Rational(r)
            sc = reng.CTX.from_dict({(0,)*len(reng.COEF): reng.flint.fmpq(int(q.p), int(q.q))})
            comb = (ser[a] - ser[bnm].shiftT(k).scale(sc)).normalize()
            combos[f'{a}-{bnm}'] = comb
            print(f'    -> combination lowest T^{comb.o} (gap {comb.o - ser[a].o})')
X, L, dL, d2L, d3L, P, dP, d2P, d3P, B = sp.symbols('X L dL d2L d3L P dP d2P d3P B')
l = [SYM[f'l{j}'] for j in range(9)]; p = [SYM[f'p{j}'] for j in range(9)]
res = {SYM['x']: X, l[0]: L, l[1]: dL, l[2]: d2L, l[3]: d3L, p[0]: P, p[1]: dP, p[2]: d2P, p[3]: d3P}
faces = {}
for nm, s in list(ser.items()) + list(combos.items()):
    f = sp.expand(lay(s))
    degs = {m[0] for m in sp.Poly(f, Z).monoms()}
    odd = all(d % 2 for d in degs)
    assert odd or all(d % 2 == 0 for d in degs)
    g = sp.expand(f / Z) if odd else f
    g = sp.expand(g.xreplace(res).subs(Z**2, B))
    g = sp.expand(sp.Poly(g, Z).as_expr().subs(Z, sp.sqrt(B))) if g.has(Z) else g
    assert not g.has(Z)
    if hval == 0:
        g = sp.expand(g.subs(SYM['h'], 0))   # reng's D uses a symbolic h in D x; set it to 0 here
    faces[nm] = g
    prof = sorted(str(q) for q in g.free_symbols if str(q) in reng.PROF)
    print(f'{nm}: {"odd" if odd else "even"}, {len(sp.Add.make_args(g))} terms, jets {sorted(str(q) for q in g.free_symbols if str(q) in ("dL","d2L","d3L","dP","d2P","d3P"))}, profiles {prof}', flush=True)
pickle.dump({k: str(v) for k, v in faces.items()}, open(f'scratch/M154review/wall_faces_{"h0" if hval == 0 else "h"}.pkl', 'wb'))
print(f'done {time.time()-t0:.1f}s')
