"""Project the forced signed rows at simultaneous large K and clock."""
from faces import *

def leading(c,faces,show=True):
    # normalize D^i p, D^i q by t^(-m(1+i)),t^(-g-m(i-1)).
    # H=R/n^2 when beta=g, else 0. ZA, ZF have one K factor.
    # Compute excess powers of K relative to k^2 jet normalization
    # and division by (B/t)^d. H = t^gamma/n², replaced here by H/K.
    out={}
    a,e,S,b,F,T=c.get("A e S b F T")
    K=c.K
    Z=-(S+e)
    for (l,r),table in sorted(faces.items()):
        for label,f in table.items():
            wt=dict(k=1,L=-1,H=-2,A=-4,F=-8,T=-10,V=-10)
            # f=K^d x jets normalized for B/t=K. Divide by K^l.
            g=group(c,f,wt)
            for j,v in g.items():
                assert j%2==0
                j=j//2-l
                if r==0:
                    assert l>=max(0,2*j)
                    aa=l-2*max(0,j)
                else:
                    assert l>=max(0,2*(r-1+j))
                    aa=l-2*(r-1+max(0,j))
                    assert aa>=0
                if aa or j<0:continue
                v=c.sub(v,k=c.one,L=c.one,V=c.z)
                if not v:continue
                # factor H=R/n² once more for each j>0. In the
                # canonical monomials that remain, extra h^2=n^-2 always there.
                tt=c.red(v*c.n**(2*j))
                v=c.red(tt*c.H**j)
                i=j+(r==0)
                k=max(0,r-1)+j
                for name in (["J"] if label in "MNAB" else ["n","h","J"]):
                    assert not c.diff(v,name),(l,r,label,j,v)
                assert not (c.diff(v,'e')-c.diff(v,'S'))
                v=c.sub(v,e=c.z,S=-c.one)
                out.setdefault((k,i),{}).setdefault(label,c.z)
                out[k,i][label]+=v
    if show:
        for tag,v in sorted(out.items()):
            print(tag)
            for label,f in v.items():print(label,len(f),f if label in 'QC' or len(f)<16 else '')
    return out

def unmixed(a,rows):
    """Check all weights before imposing any phase.

    X has degree zero. Replacing it by jn(S+1/K) only decreases K degrees.
    Check the stronger bound with no K enhancement stripped in Q,C and
    in the quadratic oscillator terms of the last two equations.
    """
    w=weights(1,1,0,x=0)
    w.update(a=1,b=1,c=3,d=3,a3=5,b3=5,c3=5,d3=5)
    w.update({'Q'+str(i):i-1 for i in range(10)})
    osc='a b c d a3 b3 c3 d3'.split()
    slope=dict.fromkeys(osc,1)
    slope.update({'Q'+str(i):1 for i in range(10)})
    degree=dict(k=1,L=-1)
    for lbl,f in rows.items():
        assert max(group(a,f,dict.fromkeys(osc,1)))<=2
        groups=group(a,f,dict(a=1,b=1,c=10,d=10,a3=100,b3=100,c3=100,d3=100))
        assert set(groups)<=dict(Q={0,1},C={0,1,10},M={0,1,2,10},N={0,1,2,10,100})[lbl]
        for idx,part in groups.items():
            enhanced=int(lbl in 'MN' and idx in (1,10))
            for wt,v in group(a,part,w).items():
                l=labels[lbl]-wt
                for r,u in group(a,v,slope).items():
                    for k,q in group(a,u,degree).items():
                        assert k%2==0
                        b=k//2+(lbl=='M')-(r==0)-enhanced
                        assert l>=2*(max(0,r-1)+max(0,b)),(lbl,l,r,b)
        print(lbl,'all-phase bounds including excess check passed')
