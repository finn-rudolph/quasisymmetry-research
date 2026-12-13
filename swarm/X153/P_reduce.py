"""Homogeneous reductions in the mixed sector of P."""
from P_ideal import *
def transformed(G,case):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    F=G.F.copy()
    if case==1:F=[p.subs({"V":0}) for p in F]
    else:
        hc=G.extra[1].derivative(G.idx['h'])
        assert hc==-8*X**2*Y**2*V/3
        R=[]
        for f in F:
            q,r=divmod(f.derivative(G.idx['h']),hc)
            assert not r and not q.derivative(G.idx['h'])
            R.append(f-q*G.extra[1])
        F=R
    def sub(m):
        key=list(m)
        key[0]-=(2 if case==1 else 1)*key[7];key[1]-=key[7]
        assert key[0]>=0 and key[1]>=0,(m,key)
        return tuple(key)
    F=[G.ctx.from_dict({sub(m):val for m,val in f.to_dict().items()}) for f in F]
    return F
def info(G,case=1):
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    F=transformed(G,case)
    print("sector",case,flush=True)
    for i,f in enumerate(F):
        if f:
            print(i,len(f),'degrees',list(f.degrees()),flush=True)
            if len(f)<40:print(f.factor(),flush=True)
    # use homogeneous substitution L=20X+2Y+3B
    FF=[f.compose(X,Y,(B-20*X-2*Y)/3,V,A,C,W,d,h) for f in F]
    for i,f in enumerate(FF):
        if f:
            r=divmod(f,FF[4])[1]
            print('rem',i,len(r),list(r.degrees()) if r else [],flush=True)
if __name__=='__main__':
 G=remove(generate(10))
 for case in [1,2]:info(G,case)
