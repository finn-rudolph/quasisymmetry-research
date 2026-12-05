"""Rate parametrization and radial derivative on the omega_F=4 intermediate half-wall."""
from critical_half_four import prepare
from critical_actual import calculate
from critical_transverse import sympy
from contextlib import redirect_stdout
from io import StringIO
import sympy as s

def main(engine):
    (r,t,chi,z,guard),cc,diag=prepare(engine)
    m=s.Matrix([[p.diff(t),p.diff(chi),p.subs({t:0,chi:0})] for p in cc])
    assert all(p.diff(t,chi)==0 for p in cc)
    T0=C0=None
    for i in range(1,m.rows):
        den=s.factor(m[0,0]*m[i,1]-m[0,1]*m[i,0])
        if den:
            T0=s.factor((m[0,1]*m[i,2]-m[i,1]*m[0,2])/den)
            C0=s.factor((m[i,0]*m[0,2]-m[0,0]*m[i,2])/den);break
    assert T0 is not None
    print('rational half-wall tau',T0,'chi',C0,flush=True)
    assert all(not s.factor(p.subs({t:T0,chi:C0})) for p in cc+diag)
    gens=[]
    for i in range(m.rows):
        for v in range(i):
            gens.append(s.factor(m[i,0]*m[v,1]-m[v,0]*m[i,1]))
    print('rank-drop gcd',s.factor(s.gcd_list(gens)),flush=True)
    with redirect_stdout(StringIO()):_,rows=calculate(engine,3,False,True)
    c,d,b,og,lg,mg,lf,hf,eta=s.symbols('c d b omG lGG mGGG lFF hF eta')
    H=s.factor(sympy(rows[2]['H30']).subs(lf,eta-hf*(og**2+lg)))
    eta0=s.factor(-H.subs({t:T0,eta:0})/H.diff(eta))
    assert eta0.diff(r)!=0
    print('eta',eta0,flush=True)
    for k in ('DH30','DDH30','H31','H32','H33','DDW30','DDW31'):
        for deg in (2,3):
            v=rows[deg][k]
            if not v.n:continue
            val=sympy(v)
            print(k,deg,'vars',sorted(map(str,val.free_symbols)),flush=True)
            # At this point r is a complex scalar and positions are independent.
            val=s.factor(val.subs(t,T0).subs(lf,eta0-hf*(og**2+lg)).subs(mg,C0/b-og**3-3*og*lg))
            if not val:print(k,deg,'vanishes',flush=True);continue
            pol=s.Poly(val.as_numer_denom()[0],c,d)
            print('coeff common factor',s.factor(s.gcd_list(pol.coeffs())),'terms',len(pol.terms()),flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1])
