"""Branch B, one surface, C*b_t != 0: eliminate l by Cod_a; then E_tt -> U_tt, E_st -> U_st, and Gauss, Cod_b become
two FIRST-ORDER relations R1, R2 in (U, U_s, U_t).  Print their structure (degrees), save as jet polynomials."""
import sympy as sp, pickle, time
from branchB_surface import system, s, t, C, C1, C2, P, P1
t0 = time.time()
Uf = sp.Function('U')(s, t); lf = sp.Function('l')(s, t)
prof = {k: sp.Function(k)(t) for k in ['a', 'b', 'c', 'a1', 'c1']}
S = system(Uf, lf, *[prof[k] for k in ['a', 'b', 'c', 'a1', 'c1']])
def jet(e):
    rep = {}
    for d in e.atoms(sp.Derivative):
        f = d.expr; cnt = {s: 0, t: 0}
        for v, k in d.variable_count: cnt[v] += k
        nm = f.func.__name__
        rep[d] = sp.Symbol(nm + '_%d%d' % (cnt[s], cnt[t])) if nm in ('U', 'l') else sp.Symbol(nm + '_%d' % cnt[t])
    e = e.xreplace(rep)
    rep2 = {Uf: sp.Symbol('U_00'), lf: sp.Symbol('l_00')}; rep2.update({prof[k]: sp.Symbol(k + '_0') for k in prof})
    return e.xreplace(rep2)
if __name__ == "__main__":
    # l from Cod_a
    la = sp.solve(S['cod_a'], lf)
    assert len(la) == 1
    la = sp.together(la[0])
    print('l from Cod_a: numerator terms', len(sp.expand(sp.numer(jet(la))).args), ' denominator:', sp.factor(sp.denom(jet(la))))
    out = {'l': jet(la)}
    for k in ['e_tt', 'e_st', 'gauss', 'cod_b']:
        e = S[k].subs(lf, la).doit()
        e = sp.numer(sp.together(jet(e)))
        e = sp.expand(e)
        syms = sorted([str(x) for x in e.free_symbols if str(x).startswith('U_')])
        Uss, Ust, Utt, Us, Ut = sp.symbols('U_20 U_11 U_02 U_10 U_01')
        print(k, 'terms', len(e.args), 'U-jets', syms, 'deg(Uss,Ust,Utt,Us,Ut)=', [sp.degree(e, v) for v in (Uss, Ust, Utt, Us, Ut)], round(time.time() - t0, 1), flush=True)
        out[k] = e
    pickle.dump(out, open('swarm/C6/branchB_rel.pkl', 'wb'))

