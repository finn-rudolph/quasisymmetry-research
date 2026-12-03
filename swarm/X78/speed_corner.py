"""Exact differential faces of the bounded-position speed-two / square-root spin corner."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

from flint import fmpq as Q, fmpq_mpoly_ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from alt1_faces import raw, PARAMS


def build():
    names = ["x","b"] + [f"l{j}" for j in range(7)] + [f"z{j}" for j in range(7)] + sorted(PARAMS)
    ring=fmpq_mpoly_ctx.get(tuple(names))
    g=dict(zip(names,ring.gens()))
    zero=ring.constant(0)
    x,b,l,z=(g[k] for k in ("x","b","l0","z0"))
    # T=1/sqrt(k), E=T D/DT, D=-(ell/2)E. z_j = E^j(T z_physical).
    e_rhs = {names.index(k+str(j)):g[k+str(j+1)] for k in ("l","z") for j in range(6)}
    def add(result, power, coeff):
        result[power] = result.get(power,zero) + coeff
    def product(f,a):
        result = {}
        for i,y in f.items():
            for j,v in a.items():
                add(result,i+j,y*v)
        return {i:y for i,y in result.items() if y}
    env={}
    for stem, sign in (("Q",1),("Qb",-1)):
        q={-1:sign*z/4,0:(2*x-l)/4,2:sign*b/4}
        spin = {-1:-sign*z,2:sign*b}
        for j in range(6):
            env[stem+str(j)] = q
            qq=product(q,spin)
            for i,coef in q.items():
                x_der=coef.derivative(0)
                Dqx = (g["hF"]-x**2)*x_der
                E = i*coef + sum((coef.derivative(n)*rhs for n,rhs in e_rhs.items()),zero)
                add(qq,i,Dqx-l*E/2)
                add(qq,i+1,b*z*x_der)
            q={i:a for i,a in qq.items() if a}
    @lru_cache(None)
    def qprod(keys):
        if not keys:return {0:ring.constant(1)}
        return product(qprod(keys[:-1]),env[keys[-1]])
    forms={}
    for row in ["C3","L4_W11","W30","W31"]:
        terms=defaultdict(lambda:zero)
        for (kp,xp,bp,mon),c in raw(row).items():
            pref=Q(c.numerator,c.denominator)*x**xp*b**bp
            qq=[]
            for v,e in mon:
                if v=="I":pref*=(-1)**(e//2)
                elif v in PARAMS:pref*=g[v]**e
                else:qq.extend([v]*e)
            terms[kp,tuple(sorted(qq))]+=pref
        powers={}
        for (kp,qq),p in terms.items():
            for j,a in qprod(qq).items():
                if j-kp<=0:
                    add(powers,j-kp,p*a)
        minpower=min(i for i,a in powers.items() if a)
        forms[row]=powers[minpower]
        base=max(key[0] for key in raw(row))
        print("T minimum", row,minpower,"bounded-spin degree",-base,"terms",len(forms[row]),flush=True)
        assert minpower==-base-(row in {"L4_W11","W30"})
    return ring,g,forms


def subs(f,g,d):
    return f.compose(*(d.get(k,v) for k,v in g.items()))


def main():
    ring,g,forms=build()
    x,b,o,gam=(g[k] for k in ("x","b","omF","omG"))
    fix={k:ring.constant(v) for k,v in {"x":1,"hF":1}.items()}
    fix["hFF"]=9-o-2*gam
    for name,f in forms.items():
        forms[name]=subs(f,g,fix)
        print("face",name,forms[name])
    print("EXIT 0")


if __name__=="__main__":
    main()
