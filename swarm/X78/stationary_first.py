"""First normal equations at constant X=1 with c+d in (t), x-1 in (t)."""
from pathlib import Path
import sys
from flint import fmpq as Q
from regular_faces import polys, ROWS
from regular_transverse import Normal
from flint import fmpq_mpoly_ctx


class Stationary(Normal):
    def __init__(self):
        import itertools
        from alt1_faces import PARAMS
        names=("Y","P","b","U","v0","v1","v2","v3","v4","v5","v6","v7",
               "z0","z1","z2","z3","z4","z5","z6","z7")+tuple(sorted(PARAMS))
        self.ring=C=fmpq_mpoly_ctx.get(names)
        self.v=g=dict(zip(names,C.gens()))
        self.v["x"]=C.constant(1)
        Y,P,b,U=[g[n] for n in ("Y","P","b","U")]
        p={n:g[n] for n in PARAMS}
        p.update(hF=C.constant(1),hFF=9-p["omF"]-2*p["omG"])
        om,gg,lgg,lfg,lff=[g[n] for n in ("omF","omG","lGG","lFG","lFF")]
        trace_shift=2*(lgg+gg**2+2*lfg+(2*om-3)*gg+lff+om**2-6*om+12)*b
        self.shift=trace_shift
        self.d0 = {0:P,1:P+trace_shift,3:2*b*Y}
        self.d0.update({names.index(v+str(j)):g[v+str(j+1)] for v in ("v","z") for j in range(7)})
        self.d1={1:g["z0"]}
        # Evaluate the three radial equations to determine hFFF,mFFF,hFFFF at the stationary point.
        def subpoly(f, old):
            vv=old.names()
            # go via terms since the source and target indices differ
            result=C.constant(0)
            for e,co in f.terms():
                val=C.constant(co)
                for n,i in zip(vv,e):
                    if i:
                        val*=({"x":C.constant(1),"Y":Y,"b":b}.get(n,p.get(n,g.get(n,C.constant(0)))))**i
                result+=val
            return result
        _,old,_,_,r,_=polys("stationary")
        for key,co,f in (("hFFF",-Q(4,3),r["H30"]),("mFFF",4*b,r["W30"]-Q(35,4)*r["L4_W11"]),
                         ("hFFFF",-Q(2,3),r["H40"])):
            ff=subpoly(f,old)
            p[key]=p[key]-ff/co
        self.params=p
        zero=C.constant(0)
        self.env=env={n:(f,zero) for n,f in p.items()}
        env["x"]=(C.constant(1),U)
        for pref,sign in (("Q",1),("Qb",-1)):
            q0,q1=sign*Y*Q(1,2),g["v0"]*Q(1,2)
            for j in range(7):
                env[pref+str(j)]=(q0,q1)
                q0,q1=(self.der(q0,self.d0)-sign*2*Y*q0,
                       self.der(q1,self.d0)-2*q1+self.der(q0,self.d1)+sign*2*(b*q0-Y*q1))

    def normalrow(self,name):
        # keep x=1+tU inside every monomial
        from alt1_faces import raw
        from functools import lru_cache
        c=self.ring.constant;b=self.v["b"]
        @lru_cache(None)
        def val(vs):
            if not vs:return c(1),c(0)
            a,h=val(vs[:-1]);u,v=self.env[vs[-1]]
            return a*u,a*v+h*u
        terms=raw(name);degree=max(k[0] for k in terms)
        zero=first=c(0)
        for (kp,xp,bp,mon),q in terms.items():
            gap=degree-kp
            if gap>2:continue
            assert gap in (0,2)
            co=Q(q.numerator,q.denominator)*b**bp
            vs=["x"]*xp
            for n,e in mon:
                if n=="I":co*=(-1)**(e//2)
                else:vs.extend([n]*e)
            u,v=val(tuple(vs))
            if gap==0:
                zero+=co*u
                first+=co*v
            else:first+=co*u
        assert not zero,(name,zero)
        return first

def main():
    m=Stationary();v=m.v;C=m.ring
    rows={n:m.normalrow(n) for n in ROWS}
    # Remove the derivatives of V, Z using C3 and trace and their tangential derivatives.
    subs={}
    def sub(f):
        return f.compose(*(subs.get(n,m.v[n]) for n in C.names()))
    for n,k,order in (("C3","v",1),("L4_W11","z",0)):
        ff=sub(rows[n]); j=C.names().index(k+str(order))
        co=ff.derivative(j)
        assert co.is_constant() and co
        sol=m.v[k+str(order)]-ff/co
        for i in range(order,7):
            subs[k+str(i)]=sol
            sol=sub(m.der(sol,m.d0))
    for n,f in rows.items():
        F=sub(f)
        if not F:continue
        a=F.derivative(C.names().index("U"));b=F.derivative(C.names().index("v0"))
        other=F-a*v["U"]-b*v["v0"]
        assert not other.derivative(3) and not other.derivative(4)
        print(n,"U:",str(a)[:150], "V:",str(b)[:150], "remaining",len(other),flush=True)
        if n in ("W31","H30","H40","W30"):
            high=C.from_dict({e:q for e,q in other.terms() if e[0]+e[1]>=2})
            print(n,"quadratic and higher =",high,flush=True)
if __name__=="__main__":main()
