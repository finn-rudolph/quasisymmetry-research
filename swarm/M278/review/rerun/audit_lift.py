"""M278. X158 Lemma L Sec. 4 (divergent spin at a logarithmic place) with the shear j2 = H n kept symbolic.
A copy of X158/logarithmic.py lift() with env j2 = H*n and with the final assertions replaced by prints.
Question: do the order-one obstructions (5) [ratio -3/4] and (6) [ratio -1, third harmonic] survive shear?"""
import sys
sys.path.insert(0, "swarm/X158"); sys.path.insert(0, "swarm/X151")
import sympy as sy
import logarithmic as L
from pole7 import coeff, J, n, t, r, b20, b02, c30, c03, c21, B, fac, rat
R, X, V, U, P, pp, d, c12 = L.R, L.X, L.V, L.U, L.P, L.pp, L.d, L.c12
H = sy.Symbol('H')


def lift(a, F, val, rho):
    r0 = rho
    root = rat(-11, 8) if rho != -1 else t*t
    def canonical(f):
        if rho == -1: return fac(f)
        terms = []
        for h in sy.Add.make_args(sy.expand(f)):
            i = int(h.as_powers_dict().get(t, 0))
            z = h/t**i
            assert not z.has(t)
            terms.append(z*root**(i//2)*t**(i % 2))
        return fac(sy.Add(*terms))
    b = 0 if rho != -1 else B
    b2 = b20+J*b+r0+rat(1, 2)+root*(1+4*r0)
    c = c21 if rho != -1 else c03
    c3 = canonical(val.subs({c03: c, r: r0}))
    print('ratio', r0, 't^2', root, 'c30', c3, flush=True)
    env = dict(nu=n, ni=1/n, k=1, ki=1, x=J*n, j2=H*n, b11=b, b02=b2, c03=c, c30=c3, pp=2-4*b20+2*b2-d)
    var = dict(x=J*n*X)
    for name, w, h, dh in [('P', 0, J*n*(1+r0), J*n*V), ('T', 1, t, t*U)]:
        for i in range(9):
            env[name+str(i)] = h
            var[name+str(i)] = dh
            h, dh = J*n*r0*w*h, J*n*(r0*(w-R)*dh+w*(V-X)*h)
    ind, out = {}, {}
    for j, (f, k) in F.items():
        if j == 'A' and r0 == -1: continue
        y, dy = L.pair(a, f, env, var)
        if j in ('Q', 'C', 'M'):
            print('   leading', j, '=', canonical(y))
        low, _ = L.pair(a, k, env, {})
        if r0 != -1 and j in ('Q', 'C'): ind[j] = canonical(dy.subs(X, 0))
        a1 = dy.subs({X: 2/(2+r0), R: 1})
        if r0 == -1: a1 = a1.subs({V: P, U: P})
        out[j] = canonical(a1+low*n/t)
    if r0 != -1:
        q, c_ = (ind[j] for j in ('Q', 'C'))
        det = canonical(q.diff(U)*c_.diff(V)-q.diff(V)*c_.diff(U))
        print('   Q,C indicial determinant', det, ' has H:', det.has(H))
        pivots = [('Q', V), ('C', U), ('M', b20)]
    else:
        pivots = [('Q', d), ('M', b20)]
    for j, v in pivots:
        z = out[j]
        w = canonical(z.diff(v))
        assert not w.has(v) and w != 0
        print('   pivot', j, v, w, flush=True)
        sol = canonical(v-z/w)
        assert not sol.has(v)
        out = {i: canonical(f.subs(v, sol)) for i, f in out.items()}
        assert out[j] == 0
    if r0 != -1:
        z = canonical(out['A']+3*J*out['N'])
        print('   order one A+3iN =', z, flush=True)
    else:
        print('   order one C =', out['C'])
        print('   order one N - 12 J n t C/5 =', fac(sy.expand(out['N']-12*J*n*t*out['C']/5)), flush=True)
    return out


a, F = L.rows()
val = L.leading(a, F)
lift(a, F, val, rat(-3, 4))
lift(a, F, val, sy.Integer(-1))
