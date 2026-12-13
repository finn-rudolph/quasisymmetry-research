"""Lift the signed N residue to ell=0 in the p=1 chart."""
from n_face import *
from end_fast import *
def liftN(q,r,f,degree=5,verbose=True):
    g=q.g
    j,x,v,b,a,y,z,c=[g[k] for k in 'J x v b a y z c'.split()]
    D=1+j*v
    G=1+v*v
    lam=a-b*v
    tab=coeff(r,f,degree)
    terms=defaultdict(lambda:q.zero)
    maxneg=0
    for (r0,s,e,L,vs),poly in tab.items():
        assert e>=0 and e+2-2*s>=0,(e,L,s)
        # c^e * m^(1-s) * k^(2L) = ell^(1-s-L) y^(1-s) c^e
        l=1-s-L
        if 2*l+e!=0:
            assert 2*l+e>0,(r0,s,e,L)
            continue
        # c^e=(ell*y*G)^(e/2); surviving y exponent L
        assert L>=0
        coeff0=q.ctx.from_dict({tuple(dict(d).get(k,0) for k in q.names):co for d,co in poly.items()})
        for d in poly:assert set(dict(d))<=set(q.names)
        terms[(vs,r0-s)]+=q.map(coeff0,**q.pdict)*y**L*G**(e//2)
        maxneg=max(maxneg,s-r0)
    print('boundary group count',len(terms),'den exponent',maxneg,flush=True)
    jet={}
    for tag,sign in [('R',1),('q',-1)]:
        h=q.one
        high=max(int(w[1:]) for vs,t in terms for w in vs if w.startswith(tag))
        for i in range(high+1):
            jet[tag+str(i)]=h
            if i<high:
                h=q.red(q.D(h)+(a+sign*j*b+i*lam)*h)
    out=q.zero
    for (vs,t),h in terms.items():
        if not h:continue
        h=q.red(h*D**(maxneg+t))
        for k in vs:h=q.red(h*jet[k])
        out+=h
    R=q.red(out)
    for _ in range(maxneg):
        # literal div over QQ[j] by expression 1+jv handled via multiplying 1-jv
        R0,rem=divmod(q.red(R*(1-j*v)),G)
        assert not rem
        assert not q.red(R0*D-R)
        R=R0
    g=q.g
    h=R.derivative(q.idx["c30"])
    R=q.red(R+(q.combo-g["H"])*h/9)
    rest=R-R.subs({k:0 for k in q.names[q.idx["b20"]:]})
    assert not rest
    print("other profiles",len(rest),rest if len(rest)<28 else rest.derivative(q.idx["b20"]),flush=True)
    print('N size',len(R),'vars',[(k,i) for k,i in zip(q.names,R.degrees()) if i>0],flush=True)
    return R
def main(N=7):
    r,F=split()
    q=End('u');q.extend()
    N0=liftN(q,r,F['N'])
    Path(__file__).with_name("n_form.txt").write_text(str(N0)+"\n")
    q.init()
    g=q.g
    j,v,b,s=[g[t] for t in 'J v b s'.split()]
    mp=dict(v=-j*(v+1),b=j*(b+2),s=j*(s-4))
    R=q.map(N0,**mp)
    print('N first',[(i,len(f),f if len(f)<16 else '-') for i,f in sorted(q.parts(R).items())[:3]],flush=True)
    S=Fast(q,N)
    S.solve(False)
    q.R=R
    T=Fast(q,N)
    T.xs=S.xs
    X,Y,B,V,A,C,W,d,h=S.ctx.gens()
    for i in range(1,N+1):
        f=T.coeff('R',i)
        f=f.compose(X,Y,B,V,A,S.C0,W,d,h)
        print('Nres',i,len(f),f if len(f)<32 else '-',flush=True)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
