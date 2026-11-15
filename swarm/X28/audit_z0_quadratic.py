"""Exact z=0 high-profile solve and third-order quadratic minor."""
import pickle,sympy as s,time
z,b20,b2c,b31,b33,b40,b42,b44,j,P2,I4,k2,t2,nu,P=s.symbols('z b20 b2c b31 b33 b40 b42 b44 j P2 I4 k2 t2 nu P')
data=pickle.load(open('swarm/X28/runs/audit_z0_stage4.pkl','rb'))
sub=data['sub3'];A=data['A4'];rhs=data['r4']
start=time.time();solution=A.inv()*rhs
sub.update({v:s.factor(c) for v,c in zip([b40,b42,b44,P2,j],solution)})
sub={v:s.factor(c.subs(j,sub[j])) for v,c in sub.items()}
print('j=',sub[j],flush=True)
for e in data['E'][2]+data['E'][3]+data['E'][4]:
    assert s.cancel(e.subs(sub,simultaneous=True))==0
print('All eleven base/linear equations vanish identically in Q(nu)',time.time()-start,flush=True)
raw=pickle.load(open('swarm/X28/runs/circular_parametric_nuP_e2_n3.pkl','rb'))
matrix=[];labels=[]
for n,rs in raw['constraints']:
    for key,c in sorted(rs.items()):
        if key[2:]!=(2,2):continue
        expr=s.expand(c/s.I if c.has(s.I) else c).subs(z,0)
        poly=s.Poly(expr,k2,t2)
        assert poly.total_degree()<=1
        row=[s.factor(s.cancel(poly.coeff_monomial(v).subs(sub,simultaneous=True))) for v in (k2,t2,1)]
        matrix.append(row);labels.append((n,key))
        print('matrix row complete',n,key,'seconds',time.time()-start,flush=True)
M=s.Matrix(matrix)
det=s.factor(M.det());print('Augmented determinant=',det,flush=True)
num,den=s.fraction(det)
print('Numerator factors',s.factor_list(num),flush=True)
print('Denominator factors',s.factor_list(den),flush=True)
pickle.dump({'sub':sub,'matrix':M,'labels':labels,'det':det},open('swarm/X28/runs/audit_z0_quadratic.pkl','wb'))
