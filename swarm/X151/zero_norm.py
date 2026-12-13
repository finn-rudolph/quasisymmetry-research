"""General signed rows at zeros of k, except the stationary leading speed.
Exact top weight checks, indicial factors and the second residue exclusion.
"""
import sympy as sy
from signed import raw,weights,group,split
from math import factorial
m,n,d,a,b,v,D,R,Z,q,r=sy.symbols("m n d a b v D R Z q r")
J=sy.I

def coeff(ring,f,env):
    z=0
    for mon,h in f.to_dict().items():
        H=sy.Rational(int(h.p),int(h.q))
        for i,e in enumerate(mon):
            if e:
                t=ring.names[i]
                H*=env.get(t,sy.Symbol(t))**e
        z+=H
    return sy.factor(sy.expand(z).xreplace({sy.I:sy.Symbol("im")})).subs(sy.Symbol("im"),sy.I)

def init(ring,F):
    out={}
    env=dict(ring.g)
    env.update(s=ring.g['s']+2*ring.g['J']*ring.nu*ring.ki**2,J=-ring.g['J'])
    for j in range(11):
        env[f'q{j}']=2*ring.g[f'P{j}']-ring.g[f'q{j}']
    for name,w in zip(['Q2','C32','Q3'],[8,10,14]):
        f=F[name]
        assert ring.red(f.compose(*[env[t] for t in ring.names]))==f
        z,t,u=split(ring,f)
        weights0=group(ring,z,**weights())
        assert max(weights0)==w-4
        assert weights0[w-4].subs(dict(I2=0,b11=0))==0
        assert weights0[w-4].subs({f'P{i}':0 for i in range(11)})==0
        p=group(ring,f,**weights())
        assert max(p)==w
        out[name]=[p[w],weights0[w-4],weights0[w-6]]
    return out

def env0():
    return dict(J=J,nu=n,ni=1/n,k=1,ki=1)
def ycase(ring,parts,second):
    base=env0()
    l=(-m if second else m)
    base['s']=2*m*J*n if second else 0
    x=J*n*(1+m)
    y=J*n*q
    for j in range(11):
        base[f'P{j}']=x
        base[f'q{j}']=y
        x*=(-2-2*j)*J*n*l
        y*=(d-2-2*j)*J*n*l
    lin=[]
    for name,(full,z4,z6) in parts.items():
        t=split(ring,full)[1]
        L=sy.factor(coeff(ring,t,base)/q)
        print('linear',name,L,flush=True)
        lin.append(L)
    vals=[f.subs(n,1) for f in lin]
    fac=sy.factor(sy.gcd_list(vals))
    print('gcd',fac,flush=True)
    F,G,H=[sy.cancel(f/fac) for f in vals]
    rm=sy.factor(sy.gcd(sy.resultant(F,G,d),sy.resultant(F,H,d)))
    rd=sy.factor(sy.gcd(sy.resultant(F,G,m),sy.resultant(F,H,m)))
    print('resultant gcds',rm,rd,flush=True)
    if not second:
        assert fac==m*(m+1)*(d-4)
        assert sy.cancel(rm/(m**3*(2*m+3)))==sy.S.Half
        assert sy.cancel(rd/((d-6)*(d-8)))==1024
    if second:
        assert fac==m*(m+1)
        assert rm==m**5
        B,K=sy.symbols('b11 I2')
        r4=[]
        r6=[]
        for i,(name,(full,z4,z6)) in enumerate(parts.items()):
            g4=coeff(ring,z4,base)
            g6=coeff(ring,z6.subs(dict(I2=0,b11=0)),base)
            f4=sy.factor(lin[i].subs(d,4)*q+g4)
            f6=sy.factor(lin[i].subs(d,6)*q+g6)
            print('degree 4',f4,flush=True)
            print('degree 6 after K=0',f6,flush=True)
            r4.append(sy.expand(f4).subs(K**2,R+3*J*B))
            r6.append(sy.expand(f6).subs(sy.Symbol('pp'),2*sy.Symbol('b02')-4*sy.Symbol('b20')-D))
        A,y=sy.linear_eq_to_matrix(r4,[R,q])
        assert not any(y)
        print("minor",sy.factor(A[:2,:].det()))
        assert sy.factor(A[:2,:].det())==1792*m**4*n**7*(m+1)**2/3
        A,y=sy.linear_eq_to_matrix(r6,[D,q])
        print("det",sy.factor(A.row_join(y).det()))
        assert sy.factor(A.row_join(y).det())==-11776*m**6*n**11*(m+1)**3/3
def zero(ring,parts):
    env=env0()
    env.update(s=0)
    P=J*n*r
    Q=J*n*q
    for j in range(11):
        env[f'P{j}']=(P+Q)/2
        env[f'q{j}']=Q
        P*=-(a-2*j)*J*n
        Q*=-(b-2*j)*J*n
    front=[]
    for name,(full,z4,z6) in parts.items():
        z=group(ring,full,**{f"{t}{j}":1 for j in range(11) for t in ('P','q')})
        assert min(z)>=2
        h=sy.factor(coeff(ring,z[2],env)/(r*q))
        print("B0 bilinear",name,h,flush=True)
        g=sy.factor(h.subs({n:1,a:v*v-v-2,b:-v*v+2*v+2}))
        print("after Q2",g,flush=True)
        front.append(g)
    print("common",sy.factor(sy.gcd_list(front)))
    assert sy.factor(sy.gcd_list(front))==v*(v-2)

def main():
    ring,F=raw()
    parts=init(ring,F)
    for second in [False,True]:ycase(ring,parts,second)
    zero(ring,parts)
    print("EXACT_ZERO_FACES_PASS")
if __name__=='__main__':main()
