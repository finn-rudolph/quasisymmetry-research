"""Parabolic bounded-speed pole, min decay order 1/2."""
import sympy as s
from alt1_zero import ZeroBoundary
from pole_series import Expansion,PARAMS

def fixed(g):
    G=g['omG']
    zero=0*G
    return dict(hF=zero,hFF=zero,hFFF=zero,hFFFF=zero,omF=zero+4,
                lFF=zero-4,mFFF=zero+8,lFG=-5*G/2,mFFG=9*G)

def initial():
    C=ZeroBoundary(6)
    fix=fixed(C.v)
    adjustments={v:(C.ring.constant(a) if isinstance(a,int) else a) for v,a in fix.items()}
    subs=[adjustments.get(k,v) for k,v in C.v.items()]
    ki=C.v['ki']
    for row,p in [('C',C.eval('C3')*ki**2),('H',C.eval('L4_H03')),('J',C.eval('L5_H04')),
                  ('W',C.eval('L4_W11')*ki)]:
        groups=C.groups(p.compose(*subs)%C.unit)
        degree=lambda e:-2*e[0]+e[1]+e[2]
        floor=min(map(degree,groups))
        X,Lam,A,B=s.symbols('X lam A B')
        vals={str(k):s.Symbol(k) for k in PARAMS}
        infs={}
        for base,amp in [('p',A/X),('r',B/(2*X))]:
            for j in range(C.order+1):
                vals[f'{base}{j}']=-s.Rational(1,2) if not j else 0
                infs[f'{base}{j}']=(-Lam/2)**(j+1)*amp
        result=0; control=0
        for key,coeff in groups.items():
            if degree(key)!=floor:continue
            kp,m,n=key
            p0=str(coeff).replace('^','**')
            var=s.sympify(p0)
            value=var.subs(vals)
            d=sum(var.diff(k).subs(vals)*df for k,df in infs.items())
            scale=X**m*(2*X)**n
            control+=scale*value
            result+=scale*((m*A/X+n*B/(2*X))*value+d)
        assert s.expand(control)==0
        if row=='C':
            assert s.expand(result+X*(2*A+B*Lam-B)/2)==0
        if row=='H':
            assert s.expand(result+X*(34*A+19*B*Lam-17*B)/24)==0
        print(row,'valuation',floor,'base',s.factor(control),'variation',s.factor(result),flush=True)

class HalfJets(Expansion):
    """t=k^(-1/2), x=t u, ell=t v, z=t Z, u(0)=1 after dilation."""
    def __init__(self,n):
        from flint import fmpq, fmpq_mpoly_ctx
        self.n=n
        names=["b","ib"]+[f'u{j}' for j in range(1,n+1)]+[f'z{j}' for j in range(n+1)]+sorted(PARAMS)
        self.ring=ring=fmpq_mpoly_ctx.get(tuple(names))
        self.vars=g=dict(zip(names,ring.gens()))
        one=ring.constant(1);zero=ring.constant(0);b=g["b"]
        u=[one]+[g[f'u{j}'] for j in range(1,n+1)]
        Z=[b*g[f'z{j}'] for j in range(n+1)]
        u2=self.product(u,u)
        v=[]
        for j in range(n+1):
            num=2*(u2[j]-(b*Z[j-1] if j else zero))
            v.append(num-sum(((1+i)*u[i]*v[j-i] for i in range(1,j+1)),zero))
        env={var:(0,[val]) for var,val in {**{name:g[name] for name in PARAMS},**fixed(g)}.items()}
        self.env=env
        for key in ("K0","Kb0","u0","ub0"):env[key]=(-1 if key.startswith("K") else 1,[one])
        for base,sign,gb in [("Q",1,"g0"),("Qb",-1,"gb0")]:
            ab=u.copy(); ab[1]+=sign*b
            env[gb]=(0,ab)
            spin=[(b if i==1 else zero)-c for i,c in enumerate(Z)]
            q=[(2*u[i]-v[i]+sign*((b if i==1 else zero)+c))/4 for i,c in enumerate(Z)]
            for j in range(7):
                e=1+j
                env[base+str(j)]=(e,q)
                der=self.product(v,[-fmpq(e+i,2)*c for i,c in enumerate(q)])
                twist=self.product(spin,q)
                q=[a+sign*c for a,c in zip(der,twist)]

def check_jets(n,swaps=None):
    from jet_ideal import compress_beta
    from triangular import eliminate
    e=HalfJets(n)
    data={}
    for name in ("C3","L4_W11","L4_H03","L4_H30","L5_H04","L5_H40","L5_W12","L5_W21"):
        data[name]=e.row(name)
    eq=[]
    for base,partner in [("C3",None),("L4_W11",None),("L4_H03","L4_H30"),("L5_H04","L5_H40"),("L5_W12","L5_W21")]:
        for k,p in data[base].items():
            for sign in ([1,-1] if partner else [0]):
                f=p+sign*data[partner][k] if partner else p
                if f:
                    parity=next(iter(f.terms()))[0][0]%2
                    eq.append((f"{base}({sign},{k})",compress_beta(f,parity,0)))
    eq.append(("beta_guard",e.vars["b"]*e.vars["ib"]-1))
    eq=eliminate(e,eq,swaps=swaps)
    for row,p in eq:
        if len(p)<80:print(row,s.factor(str(p).replace('^','**')),flush=True)
    return e,eq

if __name__=='__main__':
    initial()
    pivots=[]
    e,remaining=check_jets(7,pivots)
    assert any(p.is_constant() and p for _,p in remaining)
    for j,p in pivots:
        name=list(e.vars)[j]
        if name in ("b","u2"):
            print("pivot equation",name,"=",p,flush=True)
    print("r=1/2 parabolic pole excluded over Q.")
