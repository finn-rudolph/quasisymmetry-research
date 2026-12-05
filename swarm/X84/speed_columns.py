"""First normal directions after the equal-correction affine rate x=256/9.
Here r=L/(16V-L), j=c^2 V T/L. The regularized radial equation is divided by j,
the fifth-weight H41+H42 by j^2, and w is determined by W31,W30.
"""
import sympy as s
from l_cubic import jet3
from l_interior import branch
from extra_angular import extra
from angular_system import angular,w,a,l,f,j,o,K,c,V
def main(engine):
    fs=angular(engine,5,2);art=extra(engine,5);x=s.Symbol('x')
    swap={l:1,a:a*x,j:a,f:(4-o)*x**2*a}
    of=lambda v:s.expand(v.subs(swap,simultaneous=True))
    w0=s.Rational(1,16);x0=s.Rational(256,9)
    wx=branch({'W':of(fs['W'])},w0)
    def derivative_row(v,n):
        v=of(v)
        lead=jet3(v,w0,wx,n)
        after=jet3(v,w0,wx,n+1)
        return lead,after
    def derivative_root(pair):
        return s.factor(-pair[1].subs(x,x0)/pair[0].diff(x).subs(x,x0))
    B=derivative_row(fs['B'],2)
    xb=derivative_root(B)
    print('x_j on B',xb,flush=True)
    sig=art['sum1']
    units=s.factor(sig/sig.subs({c:1,V:1}));assert units.free_symbols<={c,V}
    sig=derivative_row(sig.subs({c:1,V:1}),2)
    dx=s.factor(derivative_root(sig)-xb)
    print('x_sigma minus x_B first r',s.Rational(17920,243),'first j',dx,flush=True)
    hj=jet3(of(fs['H']),w0,wx,2).subs(x,x0) # H/j starts only at order r,j; no x contribution at r=j=0.
    # At j=0 on the true affine graph, H/j = c^2/(V L^3) * L^4 * H_T * T/j
    # = H_T / Vstar^2 at F0=0; H_T=-(r+1)^4/(16*r*(r^2+4r+1)).
    hr=-16
    print('radial H/j first r',hr,'first j',s.factor(hj),flush=True)
    print('eliminate r/j',s.factor(s.Rational(17920,243)*hj-hr*dx),flush=True)
    for k in ('431','441'):
        v=art[k];unit=s.factor(v/v.subs({c:1,V:1}));assert unit.free_symbols<={c,V}
        v=of(v.subs({c:1,V:1}))
        print(k,'j3 at x0',s.factor(jet3(v,w0,wx,3).subs(x,x0)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
