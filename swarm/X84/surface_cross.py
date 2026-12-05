"""X78's twice divided C7 identity on a surface with one moving position."""
from collections import defaultdict
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X78'))
from critical_axis_certificate import Two,ROWS,PROFILE,DEFICIT,read_vector,relations,HERE
from flint import fmpq as Q

def work(branch,model,rows,ws,coeff,ncols):
    c,ic,d,id_,x,U,V,Z,beta=model.r.gens()[:9]
    idx=0 if branch=='axial' else 1
    gs=list(model.r.gens())
    if not idx:gs[4:8]=[-6*d,(c+d)*id_/8,model.zero,(c+d)*id_**2/64]
    else:gs[4:8]=[-6*c,model.zero,(c+d)*ic/8,model.zero]
    r=sp.Symbol('r')
    # A nonzero stationary position can be used as the length unit here.
    # Instead keep every distinct profile monomial and power of the stationary
    # position as its own unknown. Its exponent is determined by the profile.
    def group(f,w,profile=()):
        acc=defaultdict(lambda:defaultdict(lambda:sp.S.Zero))
        for e,co in f.terms():
            cp=int(e[0]-e[1]);dp=int(e[2]-e[3])
            # h/c^(w+4) or q/c^(w+4-deficit) after the two divisions.
            cp-=int(w)
            ps=tuple((k,int(z)+dict(profile).get(k,0)) for k,z in zip(model.r.names()[8:],e[8:])
                     if z or k in dict(profile))
            term=sp.Rational(int(co.numerator),int(co.denominator))
            # axial d=h, c=h/r. Reflected c=h, d=h*r.
            acc[ps,cp+dp][dp if idx else -cp]+=term
        return {k:sum(q*r**p for p,q in v.items()) for k,v in acc.items()}
    layers={}
    for i,(p,q,h) in enumerate(rows.values()):
        q,h=(model.red(f.compose(*gs)) for f in (q,h))
        layers['Cvec',i]=1,group(h,ws[i]+4)
        for j,pr in enumerate(PROFILE):
            # Q_j at the physical scale is multiplied by profile/c^deficit.
            # q here is the FULL first Taylor coefficient of this row.
            layers['H'+str(j),i]=-1,group(q,ws[i]+2+DEFICIT[j],pr)
    for col in range(ncols):
        ans=defaultdict(list)
        for (k,i),(sign,groups) in layers.items():
            v=coeff.get((branch,k,i,col),0)
            if v:
                for ex,z in groups.items():ans[ex].append(sign*v*z)
        ans={k:sp.cancel(sum(z)) for k,z in ans.items()}
        ans={k:v for k,v in ans.items() if v}
        den=sp.lcm([sp.denom(v) for v in ans.values()])
        terms={k:sp.Poly(sp.cancel(den*v),r) for k,v in ans.items()}
        gd=sp.gcd_list([v.as_expr() for v in terms.values()])
        terms={k:sp.Poly(sp.cancel(f.as_expr()/gd),r) for k,f in terms.items()}
        keys=list(terms)
        one=((),0)
        print(branch,'columns',keys,flush=True)
        mat=sp.Matrix([[terms[k].nth(j) for k in keys] for j in range(max(v.degree() for v in terms.values())+1)])
        print('rank',mat.rank(),'without column 1',mat[:,[i for i,k in enumerate(keys) if k!=one]].rank(),flush=True)
        # Normalize by the stationary position and use homogeneity for actual profiles.
        h=sp.Symbol('h',nonzero=True)
        mons=[sp.prod(sp.Symbol(k)**j for k,j in ps)*h**pw for ps,pw in keys]
        eqs=[sp.factor(z) for z in mat*sp.Matrix(mons)]
        print('coefficients after stationarity',eqs,flush=True)
        return eqs

def main():
    m=Two();rows=m.second(ROWS)
    vec=read_vector(HERE/'critical_axis_vector.txt',[1])
    ws,co=relations(m,rows,vec,1)
    for b in ('axial','reflected'):work(b,m,rows,ws,co,1)
    print('complete')
if __name__=='__main__':main()
