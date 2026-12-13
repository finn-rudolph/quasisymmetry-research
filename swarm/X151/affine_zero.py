"""Indicial test at k=0 for T=nu*(a+b h), h=k^-2."""
from jet import export, group
import sympy as s

def byweight(r,fs):
    wt=dict(ki=1,k=-1,x=2,p=2,w=4,j=6,**{f'p{i}':2*(i+1) for i in range(3,11)},**{f'T{i}':2 for i in range(11)})
    return {name:group(r,f,**wt) for name,f in fs.items() if name in ['Q2','C32','Q3','C42','C43','Q4']}

B,A,N,D,X,Y,V,d=s.symbols("b A n D X Y V d")
J=s.I

def leading_env(a,delta):
    # delta=(X,Y,V) for perturbation, V changes T0 only
    x0,y0,t=delta
    h=B-a
    base=dict(nu=N,ni=1/N,ki=1,k=1,x=J*N*a,p=J*N*B)
    var=dict(x=J*N*x0,p=J*N*y0,T0=N*t)
    for i in range(11):
        base[f'T{i}']=(-2)**i*N*B
    q,u=B,y0
    for i,name in enumerate(['w','j']+[f'p{j}' for j in range(3,11)],1):
        q,u=h*(-2*i)*q, h*(d-2*i)*u-2*i*(y0-x0)*q
        base[name]=(J*N)**(i+1)*q
        var[name]=(J*N)**(i+1)*u
    return base,var

def simp(poly,env):
    return s.factor(s.sympify(str(poly),locals=env))

def lin(r,poly,env,var):
    return s.factor(sum(z*s.sympify(str(poly.derivative(r.idx[key])),locals=env) for key,z in var.items() if z!=0 and poly.degrees()[r.idx[key]]>0))

def main():
    r,f=export(free=True)
    parts=byweight(r,f)
    for a in [s.S.One,2*B-1]:
        print('case',a,flush=True)
        h=B-a
        env,var=leading_env(a,(2*a,h*(d-2),0))
        ind=[]
        for nm,p in parts.items():
            m=max(p)
            assert not simp(p[m],env) and (m-2 not in p or not simp(p[m-2],env))
            ind.append(s.factor(lin(r,p[m],env,var)))
            print(nm,m,'indicial',ind[-1],flush=True)
            e,v=leading_env(a,(X,Y,V))
            lm=lin(r,p[m],e,v)
            print('at two',s.factor(lm.subs(d,2)),flush=True)
            if nm=='Q2' and a!=1:
                assert s.factor(lm.subs({d:2,V:a*Y})-64*B*N**4*(B-1)**2*Y/3)==0
        polys=[f.subs(N,1) for f in ind]
        gcd=s.factor(s.gcd_list(polys))
        print("gcd",gcd)
        F,G,H=[s.cancel(f/gcd) for f in polys]
        rb=s.factor(s.gcd(s.resultant(F,G,d),s.resultant(F,H,d)))
        print("b resultant gcd",rb)
        if a==1:
            rd=s.factor(s.gcd(s.resultant(F,G,B),s.resultant(F,H,B)))
            print("d resultant gcd",rd)
            assert s.cancel(rb/((B-1)**3*(2*B+1))).is_number
            assert s.cancel(rd/((d-6)*(d-8))).is_number
            assert F.subs({B:-s.S.Half,d:8})!=0
        else:
            assert s.cancel(rb/(B-1)**5).is_number
        assert rb!=0
if __name__=='__main__':main()
