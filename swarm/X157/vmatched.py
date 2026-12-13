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
            assert values[-1]=={0:1,2:2,3:rat(5,2)}[k[1]]
            if not upper:assert values[0]==(0 if k[1]==0 else 2)
            f0=group(r,v,**wg(-rat(1,2) if upper else -rat(3,4),rat(1) if upper else rat(1,2)))
            z=s.Poly(coeff(r,f0[max(f0)],vals),X)
            n0=min(a[0][0] for a in z.terms())
            assert n0=={0:2,2:0,3:3}[k[1]]
            assert all((a-n0)%4==0 for (a,),v0 in z.terms())
            F[k]=s.factor(sum(v0*W**((a-n0)//4) for (a,),v0 in z.terms()))
            print('upper',upper,k,values,n0,len(f0[max(f0)]),F[k] if len(str(F[k]))<350 else 'degree '+str(s.total_degree(F[k])),flush=True)
        return F
    F=project(False)
    print('small',flush=True)
    assert F[3,2]==-2*(b-3*h) or not s.expand(F[3,2]+2*(b-3*h))
    assert F[4,2]==6*H32
    small=[v for k,v in F.items() if k!=(3,2)]
    assert all(v.free_symbols<={H32,u,b,c} for v in small)
    A=s.groebner(small,H32,u,b,c,order='lex',domain=s.QQ)
    assert not s.expand(A.polys[-1].as_expr()*81-c*(81*c**5-11*c**4+301*c**3+225*c**2+52*c+4))
    print('basis',len(A.polys),s.factor(A.polys[-1].as_expr()),flush=True)
    F=project(True)
    assert F[4,2].diff(H32)==6
    assert all(t.free_symbols<={H32,u,b,h,W} for t in F.values())
    def elim(t):
        r0=F[4,2]
        return t-t.diff(H32)*r0/r0.diff(H32)
    A=[s.expand(elim(z)) for k,z in F.items() if k!=(4,2)]
    assert all(H32 not in t.free_symbols for t in A)
    j=s.Symbol('z0')
    A.append(1-j*W*(u+2))
    print("large",flush=True)
    G=s.groebner(A,j,W,h,b,u,order='grevlex',domain=s.QQ)
    print('basis',len(G.polys),G.polys[-1].as_expr() if len(G.polys)<3 else '',flush=True)
    assert len(G.polys)==1 and G.polys[0].as_expr()==1
    print("MATCHED_PASS")
if __name__=='__main__':check(*chart())
