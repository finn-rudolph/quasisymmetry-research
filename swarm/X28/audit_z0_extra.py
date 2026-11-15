"""A second quadratic augmented minor on z=0; exact gcd exclusion."""
import pickle,sympy as s,time
z,k2,t2,nu=s.symbols('z k2 t2 nu')
data=pickle.load(open('swarm/X28/runs/audit_z0_quadratic.pkl','rb'))
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n4.pkl','rb'))
sub=data['sub'];M0=data['matrix'];num0,den0=s.fraction(data['det']);start=time.time()
for n,rs in raw['constraints']:
    if n!=4:continue
    for key,c in sorted(rs.items()):
        if key[2:]!=(2,2):continue
        expr=s.expand(c/s.I if c.has(s.I) else c).subs(z,0)
        poly=s.Poly(expr,k2,t2)
        assert poly.total_degree()<=1
        row=[s.factor(s.cancel(poly.coeff_monomial(v).subs(sub,simultaneous=True))) for v in (k2,t2,1)]
        print('new row',key,'seconds',time.time()-start,flush=True)
        M=s.Matrix([list(M0.row(0)),list(M0.row(1)),row])
        det=s.factor(M.det());num,den=s.fraction(det)
        print('Second augmented determinant',det,flush=True)
        gcd=s.gcd(s.Poly(num0,nu),s.Poly(num,nu))
        print('Exact numerator gcd:',gcd.as_expr(),'seconds',time.time()-start,flush=True)
        pickle.dump({'first':data,'matrix':M,'key':key,'det':det,'gcd':gcd},open('swarm/X28/runs/audit_z0_extra.pkl','wb'))
        if gcd.degree()==0:
            print('PASS: no finite nonzero real nu satisfying both minors; excluded pressure denominator handled separately.',flush=True)
            raise SystemExit(0)
