"""Derivatives of h at (F,G)=(1,0) from the divergence condition (D): h_G = G*l_F + h*l_G, l = log w.
Independent check of the lane's list (result.md Sec. 5)."""
import sympy as sp
F, G = sp.symbols('F G')
h = sp.Function('h')(F, G)
l = sp.Function('l')(F, G)
D = sp.Eq(sp.diff(h, G), G*sp.diff(l, F) + h*sp.diff(l, G))
rhs = G*sp.diff(l, F) + h*sp.diff(l, G)
# constants at the axis point
hF, hFF, hFFF, omF, omG, lFF, lFG, lGG = sp.symbols('hF hFF hFFF omF omG lFF lFG lGG')
at = {F: 1, G: 0}
def ev(e, known):
    # evaluate derivative expression at (1,0) replacing known derivative values
    e = e.subs(at) if False else e
    return e
# Build values: we treat derivatives of h, l at (1,0) as symbols
vals = {}
def dsym(f, nF, nG):
    return sp.Symbol(f"{f}_{'F'*nF}{'G'*nG}")
def at_point(expr):
    # replace Derivative(h,F..G..) and h itself by symbols, then G->0, F->1
    rep = {}
    for d in expr.atoms(sp.Derivative):
        f = d.expr.func.__name__
        nF = sum(c for v, c in d.variable_count if v == F)
        nG = sum(c for v, c in d.variable_count if v == G)
        rep[d] = dsym(f, nF, nG)
    expr = expr.xreplace(rep)
    expr = expr.xreplace({h: dsym('h', 0, 0), l: dsym('l', 0, 0)})
    return expr.subs({G: 0, F: 1})
base = {dsym('h',0,0): 0, dsym('h',1,0): hF, dsym('h',2,0): hFF, dsym('h',3,0): hFFF,
        dsym('l',1,0): omF, dsym('l',0,1): omG, dsym('l',2,0): lFF, dsym('l',1,1): lFG, dsym('l',0,2): lGG}
res = {}
# order 1: h_G
eq = at_point(sp.diff(h, G) - rhs).subs(base)
res[dsym('h',0,1)] = sp.solve(eq, dsym('h',0,1))[0]
base.update(res)
targets = [(1,1,(F,)), (0,2,(G,)), (2,1,(F,F)), (1,2,(F,G)), (0,3,(G,G))]
for nF, nG, ops in targets:
    e = sp.diff(h, G) - rhs
    for v in ops: e = sp.diff(e, v)
    e = at_point(e).subs(base)
    s = dsym('h', nF, nG)
    val = sp.solve(e, s)
    assert len(val) == 1, (s, e)
    base[s] = sp.expand(val[0]); print(s, '=', base[s])
lane = {dsym('h',1,1): hF*omG, dsym('h',0,2): omF, dsym('h',2,1): hFF*omG + 2*hF*lFG,
        dsym('h',1,2): lFF + hF*omG*omG + hF*lGG, dsym('h',0,3): 2*lFG + omF*omG}
for k, v in lane.items():
    print(k, 'lane:', v, ' AGREES' if sp.expand(base[k] - v) == 0 else ' DIFFERS')
