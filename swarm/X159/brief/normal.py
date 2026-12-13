"""Exact two-order pilot on the generic angular graph. See BRIEF_NOTES.md."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path('swarm/X153').resolve()))
from end2 import Lift, expr, sp, fmpq


def main():
    q = Lift('u')
    q.lift(True)
    g = q.g
    # c = r, m = ell, K = W, u = U, v = t. Retain all linear terms
    # and the pure c^2 term. A factor of x, u, m or K costs weight 2.
    q.wt = dict(c=1, m=2, x=2, u=2, K=2)
    x, y, t, a, b, s, c, U = (g[k] for k in 'x y v a b s c u'.split())
    fields = dict(q.FF, u=(2-x-2*a-3*(a-b*t))*U)
    R = q.cut(q.R0+2*U, 2)
    F = {k:q.cut(f, 2) for k,f in fields.items()}
    for k, f in F.items():
        assert all(sum(m[q.idx[z]]*w for z,w in q.wt.items()) >= q.wt.get(k,0)
                   for m in f.to_dict())
    env = dict(x=0,c=0,u=0,y=4,v=fmpq(3,2),b=fmpq(-1,2),a=-1,s=-7,m=0,K=0)
    h = 2*g['J']*(g['I2']-(2-4*g['b20']+2*g['b02']-g['d'])*g['ni']/7)
    def partial(f, k):
        return f.derivative(q.idx[k])
    def first(f):
        return q.red(h*(partial(f,'b')-partial(f,'s'))+partial(f,'c'))
    rows = []
    rhs = []
    for i in range(8):
        assert not R.subs(env) and not first(R).subs(env)
        row = [expr(q,partial(R,k).subs(env)) for k in 'a b s x u K'.split()]
        assert not any(x.free_symbols for x in row)
        rows.append(row)
        # ell = -c^2/5. W is o(c^2) in this second test.
        rhs.append(q.red(first(first(R)).subs(env)/2-partial(R,'m').subs(env)/5))
        if i<7:
            R = q.cut(q.D(R,F),2)
    M = sp.Matrix(rows)
    print('Jacobian, rows R through delta^7 R, columns a b s x U W')
    print(M)
    print('first six determinant',M[:6,:].det())
    assert M[:6,:].det() != 0
    print('first-order c column cancels with h*(b-s columns), h =', h)
    P = M[:,:5]
    assert P[:5,:].det()!=0
    print('first five determinant, omitting W',P[:5,:].det())
    polys = []
    for lam in P.T.nullspace():
        polys.append(sum((f*fmpq(int(z.p),int(z.q)) for z,f in zip(lam,rhs)),q.zero))
    target = g['n']**2
    mons = sorted(set().union(*(p.to_dict() for p in polys),target.to_dict()))
    A = sp.Matrix([[sp.Rational(str(p.to_dict().get(m,0))) for p in polys+[target]] for m in mons])
    basis = A.nullspace()
    assert len(basis)==1 and basis[0][-1]
    coeffs = [-z/basis[0][-1] for z in basis[0][:-1]]
    lam = sp.Matrix.hstack(*P.T.nullspace())*sp.Matrix(coeffs)
    assert lam.T*P==sp.zeros(1,5)
    product = sum((f*fmpq(int(z.p),int(z.q)) for z,f in zip(lam,rhs)),q.zero)
    assert product==target
    print('second-order multipliers',list(lam))
    print('exact product',product)


if __name__=='__main__':
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
