"""The fifth-weight sums on the lower-speed branches after eliminating W."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K,c,V
from extra_angular import extra
from l_interior import branch
from l_cubic import jet3

def main(engine):
    art=extra(engine,5)
    eq=angular(engine,5,2)
    x,y=s.symbols('x y')
    for label,swap,w0,n in [('strict equal affine',{l:1,a:x*a,j:a,f:(4-o)*x*x*a},s.Rational(1,16),2),
                            ('strict equal axial',{l:1,a:x*a,j:a,f:(4-o)*x*x*a},s.Integer(0),2),
                            ('F=L affine',{l:1,j:(4-o)*a**2/f},(1-f)/16,3)]:
        W=s.expand(eq['W'].subs(swap,simultaneous=True))
        wx=branch({'W':W},w0)
        for k,v in art.items():
            unit=s.factor(v/v.subs({c:1,V:1}))
            assert unit.free_symbols<={c,V},(k,unit)
            v=v.subs({c:1,V:1})
            coeff=jet3(s.expand(v.subs(swap,simultaneous=True)),w0,wx,n)
            if label.startswith('strict'):
                res=coeff.subs(x,32 if 'axial' in label else s.Rational(256,9))
                print(label,k,n,s.factor(coeff),'at the required slope',s.factor(res),flush=True)
            else:print(label,k,n,coeff,flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
