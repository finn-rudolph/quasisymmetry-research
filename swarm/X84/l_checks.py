"""Small exact eliminants on the singular-speed and separated F/L faces."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K
from l_cubic import jet3
from l_interior import branch

def main(engine):
    fs=angular(engine,5,2)
    x=s.symbols('x')
    rows={k:s.expand(v.subs({l:1,a:x*a,j:a,f:(4-o)*x**2*a},simultaneous=True))
          for k,v in fs.items() if k in ['W','B','DW','DB','DB2','Z','DH','H']}
    wx=branch(rows,0)
    def val(k,n):return jet3(rows[k],0,wx,n)
    dx=s.factor(-val('DW',2).subs(x,32)/val('DW',1).diff(x))
    vals=[s.factor((val(k,2)+dx*val(k,1).diff(x)).subs(x,32)) for k in ('B','DB','DB2','Z')]
    print('pure L axial after solving DW and x=32, second coefficients',vals,flush=True)
    print('ideal',s.groebner(vals,o),flush=True)
    rows={k:s.expand(fs[k].subs({l:1,K:0,j:(4-o)*a**2/f})) for k in ('W','B','DW','H')}
    w0=(1-f)/16;wx=branch(rows,w0)
    vals=[jet3(rows[k],w0,wx,n).as_numer_denom()[0] for k,n in [('H',2),('B',3),('DW',3)]]
    z=s.Symbol('z')
    gb=s.groebner(vals+[z*f*(f-1)*(3*f+1)*(4*f-1)-1],z,o,f,order='lex')
    print('generic F/L affine cubic using just H,B,DW',gb,flush=True)
    r1,r2=[s.factor(s.resultant(vals[0],v,o)) for v in vals[1:]]
    print('resultant gcd',s.factor(s.gcd(r1,r2)),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
