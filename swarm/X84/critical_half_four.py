"""The free centre/speed ratio on the ordinary intermediate F0=0 half-wall."""
from critical_actual import calculate
from critical_transverse import sympy
from contextlib import redirect_stdout
from io import StringIO
import sympy as s

def prepare(engine):
    with redirect_stdout(StringIO()):_,rows=calculate(engine,3,False)
    r,c,d,tau,o,chi,e,b,g,lg,mg,lff,hf=s.symbols('r c d tau o chi eta b omG lGG mGGG lFF hF')
    z=s.Symbol('zi')
    guard=r*(r-1)*(r+1)*(r*r+4*r+1)*tau
    def strip(v):
        pp=s.cancel(v).as_numer_denom()[0]
        if not pp:return pp
        p=s.Poly(pp,chi,tau,r,domain='QQ').clear_denoms()[1].primitive()[1]
        for v in [r,r-1,r+1,r*r+4*r+1,tau]:
            t=s.Poly(v,chi,tau,r,domain='QQ')
            while not p.rem(t):p=p.exquo(t)
        return p.as_expr()
    cc=[];diag=[]
    for k,y in rows[3].items():
        if k in ('H30','W30','W31') or not y.n:continue
        v=sympy(y);new=s.factor(v.subs({b:1,g:0,lg:0,mg:chi}))
        assert not s.cancel(v-new.subs(chi,b*(g**3+3*g*lg+mg)))
        poly=s.Poly(new.as_numer_denom()[0],c,d)
        assert len({sum(x) for x,cf in poly.terms()})==1
        for cf in poly.coeffs():
            val=strip(cf)
            if val and val not in cc and -val not in cc:cc.append(val)
        val=strip(new.subs({c:1,d:1/r}))
        if val and val not in diag and -val not in diag:diag.append(val)
    H=sympy(rows[2]['H30']).subs(lff,e-hf*(g**2+lg))
    print('H2',s.factor(H),flush=True)
    return (r,tau,chi,z,guard),cc,diag

def main(engine):
    (r,tau,chi,z,guard),cc,diag=prepare(engine)
    for title,eq in [('coefficient',cc),('diagonal',diag)]:
        gb=s.groebner(eq+[z*guard-1],z,chi,tau,r,order='lex')
        print(title,[(s.factor(v) if len(str(v))<1800 else 'length '+str(len(str(v)))) for v in gb],flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
