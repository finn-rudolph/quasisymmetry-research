"""Exact differential faces of the bounded-position speed-two / square-root spin corner."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys

from flint import fmpq as Q, fmpq_mpoly_ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from alt1_faces import raw, PARAMS


def build(fast):
    names = ["x","b","r"] + [f"l{j}" for j in range(7)] + [f"z{j}" for j in range(7)] + sorted(PARAMS)
    ring=fmpq_mpoly_ctx.get(tuple(names))
    g=dict(zip(names,ring.gens()))
    zero=ring.constant(0)
    x,b,l,z=(g[k] for k in ("x","b","l0","z0"))
    # T=1/sqrt(k), E=T D/DT, D=-(ell/2)E.
    # In the fast calculation z_j = E^j(T z_physical), otherwise E^j(z_physical).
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
        q={0:(2*x-l)/4,2:sign*b/4}
        add(q,-int(fast),sign*z/4)
        spin = {-int(fast):-sign*z,2:sign*b}
        for j in range(6):
            env[stem+str(j)] = q
            qq=product(q,spin)
            for i,coef in q.items():
                x_der=coef.derivative(0)
                Dqx = (g["hF"]-x**2)*x_der
                E = i*coef + sum((coef.derivative(n)*rhs for n,rhs in e_rhs.items()),zero)
                add(qq,i,Dqx-l*E/2)
                add(qq,i+2-int(fast),b*z*x_der)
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
        assert minpower==-base-(fast and row in {"L4_W11","W30"})
    return ring,g,forms


def subs(f,g,d):
    return f.compose(*(d.get(k,v) for k,v in g.items()))


def bounded_faces():
    ring,g,forms=build(False)
    one=ring.constant(1)
    zero=ring.constant(0)
    r=g["r"]
    index=list(g).index
    for row in ("C3","W31"):
        assert all(not forms[row].derivative(index(f"z{i}")) for i in range(7))
    for speed in (1,2):
        fix={"x":one,"hF":one,**{f"l{j}":zero for j in range(7)},"l0":speed*one}
        def variation(row,symbol):
            return sum((r**j*subs(forms[row].derivative(index(f"{symbol}{j}")),g,fix)
                        for j in range(7)),zero)
        A=variation("C3","l"); B=variation("W31","l")
        V=variation("L4_W11","z"); W=variation("W30","z")
        if speed==1:
            assert (A,B,V,W)==(-(r-6)/4,(r*r-8)/8,-r*r/4,-(35*r*r+16)/16)
        else:
            assert (A,B,V,W)==(-(r-3)/2,r*(r-1)/2,-r*(r+1),-35*r*(r+1)/4)
            trace=subs(forms["L4_W11"],g,fix)
            remainder=trace+g["z1"]+g["z2"]
            assert all(not remainder.derivative(index(f"z{j}")) for j in range(7))
        print("R",speed,"C3 and mixed difference on ell",A,B,"trace and mixed sum on spin",V,W)
    print("The bounded-spin C3 and mixed difference have no spin jets. At R=2 the trace is -z''-z'+constant.")


def fast_corner():
    ring,g,forms=build(True)
    b,o,gam=(g[k] for k in ("b","omF","omG"))
    fix={k:ring.constant(v) for k,v in {"x":1,"hF":1}.items()}
    fix["hFF"]=9-o-2*gam
    for name,f in forms.items():
        forms[name]=subs(f,g,fix)
        assert all(not forms[name].derivative(list(g).index(p)) for p in {"b",*PARAMS})
    zero=ring.constant(0)
    one=ring.constant(1)
    r=g["r"]
    fix={**{f"l{j}":zero for j in range(7)},**{f"z{j}":zero for j in range(7)},"l0":2*one}
    index=list(g).index
    def variation(row,k):
        return sum((r**j*subs(forms[row].derivative(index(f"{k}{j}")),g,fix)
                    for j in range(7)),zero)
    assert variation("C3","l")==(3-r)/2 and not variation("C3","z")
    assert not variation("L4_W11","l") and variation("L4_W11","z")==r*(1-r)
    assert variation("W30","z")==Q(35,4)*r*(1-r)
    # The trace is odd in the z_j, C3 even. Hence with ell=2+O(z^2),
    # the nonlinear trace starts in degree 3, including terms with derivatives.
    for name,parity in (("L4_W11",1),("W30",1),("C3",0)):
        assert all(sum(e[index("z0"):index("z6")+1])%2==parity for e,v in forms[name].terms())
    fix["z0"]=r
    def coefficient(row,n):
        exponents=[0]*len(g)
        exponents[index("r")]=n
        return dict(subs(row,g,fix).terms()).get(tuple(exponents),Q(0))
    assert coefficient(forms["C3"],2)==-Q(9,4)
    fix["l0"]=2+Q(3,2)*r**2
    assert coefficient(forms["L4_W11"],3)==Q(15,4)
    assert coefficient(forms["W30"]-Q(35,4)*forms["L4_W11"],3)==-3
    print("Fast C3 linearizes as (3-E) d(ell)/2; the pure spin square gives -9/4.")
    print("Fast trace linearizes as E(1-E) dZ. At ell=2+3 Z^2/2 its pure cubic is 15/4.")
    print("At that substitution the mixed sum minus 35/4 trace has pure cubic -3.")


def main():
    bounded_faces()
    fast_corner()
    print("EXIT 0")


if __name__=="__main__":
    main()
