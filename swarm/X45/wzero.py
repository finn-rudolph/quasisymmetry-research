# Last updated 2026-11-26 22:41 by X45
"""Read W's first two symmetry-line coefficients directly from the M40 field jet."""
from rows_q import calculate, gradient_component as d, add_product
from audit import load,parts

def truncated_product(a,b,cap):
    out={}
    for m,c in a.items():
        for n,r in b.items():
            e=tuple(x+y for x,y in zip(m,n))
            if sum(e)<=cap:
                out[e]=out.get(e,0)+c*r
    return out

def inner(a,b,cap):
    out={}
    for x,y in zip(a,b):
        for e,c in truncated_product(x,y,cap).items():
            out[e]=out.get(e,0)+c
    return out

def coefficients():
    names,b=calculate(low_field_only=True)
    B=[{(0,0,0):int(i==2)} for i in range(3)]
    for l,Bi in b.items():
        for x,y in zip(B,Bi):
            x.update(y)
    F=inner(B,B,4)
    Fd=[d(F,i) for i in range(3)]
    G=inner(B,Fd,3)
    Gd=[d(G,i) for i in range(3)]
    X=[]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        p=truncated_product(Fd[j],Gd[k],2)
        for m,c in truncated_product(Fd[k],Gd[j],2).items():
            p[m]=p.get(m,0)-c
        X.append(p)
    W=inner(B,X,2)
    return [W[i,0,0] for i in range(3)]


if __name__=='__main__':
    W=coefficients()
    names,ctx,rs,om=load()
    v,F,k,p3,p5,k0dg,k1d,cf=parts(names,ctx,rs,om)
    assert W[0]==2*v['pg'] and 15*cf(W[1])==k
    w2=cf(W[2])
    print('W2 terms',len(w2),'variables',[n for n,d in zip(names,w2.degrees()) if d])
    # Reduce the second derivative on the first consistency equations and kappa=0, with hs invertible.
    import sympy as sp
    keys=['ph','ps']+[n for n in names if n.startswith('e') and int(n[1])<6]
    vs=sp.symbols(' '.join(keys))
    def sym(f):
        return sp.sympify(str(f).replace('^','**'),locals=dict(zip(keys,vs)))
    order=[x for n,x in zip(keys,vs) if n not in ('ph','ps')]
    gb=sp.groebner([sym(cf(r)) for (n,m),r in rs.items() if n<=5]+[sym(k)],*order,domain=sp.QQ.frac_field(*vs[:2]))
    a=gb.reduce(sym(w2))[1]; b=gb.reduce(sym(p5))[1]
    print('P5 remainder',sp.factor(b)); print('W2 remainder',sp.factor(a))
    print('ratio',sp.factor(a/b) if b else 'undefined')
