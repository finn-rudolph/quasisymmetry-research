"""M44 corner: is check_euler.py discriminating?  Same residuals, but (a) with v2 left symbolic, (b) with v2 = V2
inserted and f'''' left free.  Expect: the force and W1 residuals reproduce exactly the conditions E2, C3 and
f'''' = Phi (non-zero otherwise)."""
import sympy as sp, pickle
exec(open('check_euler.py').read().split("print('div B1:')")[0])
v2s = J.syms['v2']
def raw(ser, k):
    return sp.expand(sp.expand(sp.expand(ser[k]).subs(rep)).subs(repw3))
E2 = raw(Fr, 2); 
for name, ser, k in (('Fr', Fr, 2), ('Fz', Fz, 3), ('Fphi', Fp, 2), ('W1', W1, 2), ('W1', W1, 4)):
    e = raw(ser, k)
    print(f'(a) {name} r^{k} with v2 symbolic: symbols', sorted(map(str, e.free_symbols)), '| zero:', e == 0)
# (b) v2 = V2 with f_4, f_5.. free
v2free = {}; cur = V2
for k in range(0, 5):
    v2free[v2s[k]] = cur; cur = sp.cancel(J.D(cur))
for name, ser, k in (('Fr', Fr, 2), ('Fz', Fz, 3), ('Fphi', Fp, 2), ('W1', W1, 2), ('W1', W1, 4)):
    e = sp.cancel(raw(ser, k).subs(v2free))
    n, d = sp.fraction(e)
    print(f'(b) {name} r^{k} with v2 = V2, f_4 free:', 'zero' if n == 0 else ('factors: ' + str([sp.factor(fa) if len(sp.Add.make_args(sp.expand(fa))) < 8 else f'<{len(sp.Add.make_args(sp.expand(fa)))} terms, f_4-degree {sp.degree(fa, f4)}>' for fa, m in sp.factor_list(n)[1]])))
cn = sp.fraction(sp.cancel(f4 - Phi))[0]
print('f_4 - Phi numerator has', len(sp.Add.make_args(sp.expand(cn))), 'terms')
