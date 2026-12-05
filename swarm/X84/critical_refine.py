"""First full transverse columns (rate, T/A^2, A) beyond the quartic intermediate rates."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from critical_actual import calculate
import sympy as s

def main(engine,half=False):
    with redirect_stdout(StringIO()):_,mixed=calculate(engine,3,False,half)
    with redirect_stdout(StringIO()):_,pure=calculate(engine,4,not half,half)
    R,c,d,tau,b,og,lg,mg,lf,hf=s.symbols('r c d tau b omG lGG mGGG lFF hF')
    q4=9*R**4-192*R**3+806*R**2-192*R+9
    chi=-(3204*R**3-67029*R**2+261916*R-9111)/13200
    eta=-(3*R**4+385*R**3+1532*R**2+385*R+3)/(96*R*(R**2+4*R+1))
    t0=0
    if half:
        q4=81*R**6-1041*R**5-2425*R**4+5010*R**3-2425*R**2-1041*R+81
        t0=-(9*R**4-192*R**3+806*R**2-192*R+9)/((R-1)**2*(23*R**2+42*R+23))
        chi=-(R+1)**3*(81*R**6-438*R**5-20057*R**4+32028*R**3-20057*R**2-438*R+81)/(512*R**2*(R-1)**3*(23*R**2+42*R+23))
        eta=-(111*R**6+17710*R**5-4063*R**4-31036*R**3-4063*R**2+17710*R+111)/(192*R*(R-1)**2*(23*R**2+42*R+23))
    assert s.gcd(q4,chi.as_numer_denom()[0])==1
    def rem(p):return s.rem(p,q4,R)
    def red(p):
        n,d0=s.cancel(p).as_numer_denom()
        # Denominators consist only of units in r and (if present) a power of b.
        return s.factor(rem(rem(n)*s.invert(rem(d0),q4,R)))
    t0=red(t0);chi=red(chi);eta=red(eta)
    profile={mg:chi/b-og**3-3*og*lg,lf:eta-hf*(og**2+lg)}
    def value(y,cp,dp):
        loc={k:s.Symbol(k) for k in y.n.context().names()}
        def pp(v):return s.sympify(str(v.subs({'c':cp,'d':dp})).replace('^','**'),locals=loc)
        return s.factor(pp(y.n)/pp(y.d))
    keys=['H30','H41','H42','H43','H44','DW30','DW31','DH41','DH42','DH43','DH44']
    if half:keys+=['DH30']
    accum=[]
    for cp,dp in ((2,3),(3,5),(2,5)):
        mat={}
        for k in keys:
            h=2 if k=='H30' else 3
            y=value(mixed[h][k],cp,dp)
            base=red(y.subs(tau,t0).subs(profile,simultaneous=True))
            assert not base,(k,base)
            slope=red(y.diff(R).subs(tau,t0).subs(profile,simultaneous=True))
            inertia=red(y.diff(tau).subs(tau,t0).subs(profile,simultaneous=True))
            centre=red(value(pure[h+1][k],cp,dp).subs(tau,t0).subs(profile,simultaneous=True))
            mat[k]=[slope,inertia,centre]
        # The rate and inertia columns have a guaranteed pivot from the previous test.
        pivot=None
        for k1,k2 in combinations(keys,2):
            u,v=mat[k1],mat[k2]
            de=red(u[0]*v[1]-v[0]*u[1])
            if de and s.gcd(de.as_numer_denom()[0],q4)==1:
                pivot=k1,k2,de
                break
        assert pivot
        k1,k2,de=pivot;u,v=mat[k1],mat[k2]
        print('positions',cp,dp,'rate-inertia pivot',k1,k2,flush=True)
        for k,row in mat.items():
            if k in (k1,k2):continue
            val=red(de*row[2]+row[0]*(u[1]*v[2]-v[1]*u[2])+row[1]*(v[0]*u[2]-u[0]*v[2]))
            if val:
                pp=val.as_numer_denom()[0]
                fac=s.factor_list(pp)[1]
                unit=[(p,m) for p,m in fac if p.free_symbols<={R} or p==b]
                oth=[(p,m) for p,m in fac if (p,m) not in unit]
                assert all(p==b or s.gcd(p,q4)==1 for p,m in unit)
                res=s.prod(p**m for p,m in oth)
                print(k,'vars',sorted(map(str,res.free_symbols-{R})),'terms',len(s.expand(res).as_ordered_terms()),flush=True)
                if res not in accum:accum.append(res)
                if res==1:
                    print('unit determinant at every quartic root and every compatible profile',flush=True)
                    print('complete',flush=True);return
        if half and accum:
            vars0=sorted(set.union(*(v.free_symbols for v in accum))-{R},key=str)
            if len(vars0)<=5 and list(s.groebner(accum+[q4],*vars0,R,order='grevlex'))==[1]:
                print('rate and profile ideal [1]',flush=True)
                print('complete',flush=True);return
    sy=sorted(set.union(*(v.free_symbols for v in accum))-{R},key=str)
    print('remaining variables',sy,flush=True)
    if len(sy)<=5:
        gb=s.groebner(accum+[q4],*sy,R,order='grevlex')
        print('basis',str(gb)[:1600],flush=True)
    print('complete',flush=True)
if __name__=='__main__':
    import sys
    main(sys.argv[1],len(sys.argv)>2 and sys.argv[2]=='half')
