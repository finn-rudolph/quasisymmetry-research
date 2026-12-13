"""Nominal leading powers of direct disk equations after setting d=H31=0."""
from vextra import *
def chart():
    r=Disk('V',4,'b20 c30 j4',bc=1)
    r.run()
    b,h,o=r.get('b20 c30 j4')
    f={k:r.sub(v,H31=0,d=0,H40=o,H22=3*h,e=4*b) for k,v in r.rows.items()}
    return r,f
def check(r,f):
    W,b,h,R,H32=s.symbols('W b20 c30 j H32')
    m=(c-2)/2
    def project(upper):
        n=-s.S.Half if upper else m
        vals=denv((1+u)*X,X**2*(n*u-1)/2,n,n,1 if upper else c,dx=X,factor=X*u)
        F={}
        for k,v in f.items():
            if not upper and k==(4,3):continue
            v=r.sub(v,j4=0,H50=0)
            if not upper and k not in [(2,0),(3,2)]:v=r.sub(v,c30=r.g['b20']/3)
            values=[]
            for t in (rat(0),rat(1,2),rat(1)):
                groups=group(r,v,**wg((t-2)/2,t))
                values.append(max(groups))
            if not upper:assert sum(values[::2])==2*values[1],(k,values)
            f0=group(r,v,**wg(-rat(1,2) if upper else -rat(3,4),rat(1) if upper else rat(1,2)))
            z=s.Poly(coeff(r,f0[max(f0)],vals),X)
            n0=min(a[0][0] for a in z.terms())
            assert all((a-n0)%4==0 for (a,),v0 in z.terms())
            F[k]=s.factor(sum(v0*W**((a-n0)//4) for (a,),v0 in z.terms()))
            print('upper',upper,k,values,n0,len(f0[max(f0)]),F[k] if len(str(F[k]))<350 else 'degree '+str(s.total_degree(F[k])),flush=True)
        return F
    F=project(False)
    print('small',flush=True)
    A=s.groebner([v for k,v in F.items() if k!=(3,2)],H32,u,b,c,order='lex')
    print('basis',len(A.polys),s.factor(A.polys[-1].as_expr()),flush=True)
    F=project(True)
    def elim(t):
        r0=F[4,2]
        return t-t.diff(H32)*r0/r0.diff(H32)
    A=[s.expand(elim(z)) for k,z in F.items() if k!=(4,2)]
    assert all(H32 not in t.free_symbols for t in A)
    j=s.Symbol('z0')
    A.append(1-j*W*(u+2))
    print("large",flush=True)
    G=s.groebner(A,j,W,h,b,u,order='grevlex')
    print('basis',len(G.polys),G.polys[-1].as_expr() if len(G.polys)<3 else '',flush=True)
    assert len(G.polys)==1 and G.polys[0].as_expr()==1
    print("MATCHED_PASS")
if __name__=='__main__':check(*chart())
