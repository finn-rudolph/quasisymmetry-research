"""Linear principal equations near a bounded-tilt, fast-speed curvature pole."""
import sympy as sp

from boozer import Geometry,Sources
from spin_faces import converted_rows


def principal(r,p):
    def wt(m):
        return m[r.idx["k"]]-m[r.idx["ki"]]+sum(m[j] for n,j in r.idx.items() if n.startswith("l") and n[1:].isdigit())
    terms=p.to_dict()
    w=max(map(wt,terms))
    return w,r.ctx.from_dict({m:c for m,c in terms.items() if wt(m)==w})


def linear(r,rs):
    g=r.g
    env=dict(g)
    Y=r.ni*g["J"]/2
    env.update(k=r.one,ki=r.one)
    d,J,n=sp.symbols("d J nu")
    for s in r.names:
        if s.startswith("l") and s[1:].isdigit():
            env[s]=Y
        if s.startswith("z") and s[1:].isdigit() and s!="z0":
            env[s]=r.zero
    def val(p):
        q=r.red(p.compose(*[env[s] for s in r.names]))
        return sp.sympify(str(q).replace("^","**")).subs(sp.Symbol("ni"),1/n)
    out={}
    for nm,p in rs.items():
        w,top=principal(r,p)
        cols=[val(top.derivative(r.idx["x0"]))]
        for s,exp in [("l",1-d),("z",-d)]:
            cols.append(sp.factor(sum(val(top.derivative(i))*exp**int(key[1:])
                                       for key,i in r.idx.items() if key.startswith(s) and key[1:].isdigit())))
        assert val(top)==0
        print(nm,"k weight",w,"value",val(top),"indicial",cols,flush=True)
        out[nm]=(w,cols)
    return out


if __name__=="__main__":
    r,jets,conv=converted_rows()
    geo=Geometry(r,Sources(r))
    rows=geo.level(2)
    result=linear(r,{**rows,**conv})
    d,J,n,Z=sp.symbols("d J nu z0")
    expected={
        "Q2":(4,[0,-J*n*(d-2)*(d-1)/3,0]),
        "C32r":(7,[0,-Z*(d-2)*(d**2-8*d+4)/(32*n),
                   -J*d*(d-3)*(d-2)/(128*n**2)]),
        "C32i":(8,[0,J*(d-6)*(d-2)*(d-1)/(128*n**2),0]),
    }
    for nm,(weight,columns) in expected.items():
        got,v=result[nm]
        assert got==weight and all(sp.factor(a-b)==0 for a,b in zip(v,columns))
    print("FAST_ARCLENGTH_INDICIAL_CERTIFIED")
