"""Exact first and second ED variations at the sphere, in logarithmic spherical coordinates.
Usage: swarm/sw run X81 swarm/X81/sphere_exact.py K --extra 4
The prime selects pivot candidates. All kernels, spans and obstruction rows are checked over Q.
"""
import argparse
from itertools import combinations_with_replacement
from math import factorial
from time import monotonic

import sympy as sy
from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx, nmod_mat

ring = fmpq_mpoly_ctx.get(['x','y'])
X, Y = ring.gens()


def rational(a):
    return fmpq(int(sy.numer(a)),int(sy.denom(a)))


def table(seed='small'):
    """Taylor coefficients of the equations in the deformation parameter."""
    y, e = sy.symbols('y e')
    c = y+sy.Rational(1,2)
    H = 1-c*c
    if seed=='small':
        g,weight=sy.Rational(1,11),2
        base=dict(p=4*c*H,q=5*H,w=4-11*H,f=-1)
    elif seed=='p2':
        g,weight=sy.Integer(1),-3
        base=dict(p=c*H,q=0,w=sy.Rational(1,3)-c*c,f=-1)
    else:
        raise ValueError(seed)
    slots = {}
    def F(name, i=0, j=0):
        key = (name,i,j)
        s = slots.setdefault(key, sy.Symbol(f'{name}_{i}_{j}'))
        b = sy.sympify(base.get(name,0))
        return (0 if i else b.diff(y,j)) + e*s
    p,q,w,f = (F(name) for name in 'pqwf')
    tp,tq,tw,tf = [H*F(name,0,1) for name in 'pqwf']
    ell = F('ell')
    q2 = weight*q+F('q',1)
    w2 = weight*w+F('w',1)
    h = f+F('f',1)
    # In log radius x and c=z/r the normalized field direction is (k*r*T f,-k*h,1)
    # in (r,t=atanh(c),phi). Divide the t and phi rows by their metric factor.
    E = [
        2*((weight+1)*p+F('p',1))*tf - h*(tp+H*q2) + ell*p+H*w2,
        (F('p',0,1)+q2)*tf - 2*h*(p-c*q+tq) + tw+ell*q,
        g*(ell*p*F('f',0,1)+w2*tf) -g*h*(tw+ell*q)+2*(p-c*q+g*ell*w),
        (weight+3)*p+F('p',1)+tq-2*c*q+g*ell*w,
    ]
    # u(x)=r U(-k*r)/k, v(x)=r^3 V(-k*r)/k. At eta=-s/k, log eta=x+log(-f).
    sig = f+1
    u = F('u')*(1+sig)-sig*F('u',1)
    v = F('v')*(1+3*sig)-sig*F('v',1)
    gs = F('f',1)+F('f',2)+H*F('f',0,2)+u*(1+g*(h*h+H*F('f',0,1)**2))+H*v
    E.append(gs)
    syms = list(slots.values())
    result = [[],[]]
    for row,eq in enumerate(E):
        expanded = sy.Poly(eq,e)
        assert expanded.nth(0).expand()==0
        for order in (1,2):
            for powers,co in sy.Poly(expanded.nth(order),*syms).terms():
                factors = tuple(key for (key,n) in zip(slots,powers) for _ in range(n))
                assert len(factors)==order
                for (j,),val in sy.Poly(co,y).terms():
                    result[order-1].append((row,j,rational(val),factors))
    return result


def keys(K,jordan=False):
    return [(name,i,d-i) for name,top in [('p',K),('q',K),('w',K),('f',K+1)]
            for d in range(top+1) for i in range(d+1)] + [
                (name,i,0) for name in ['u','v'] for i in range(K)] + [('ell',0,0)] + (
                    [('eta',0,0),('theta',0,0)] if jordan else [])


def falling(n, k):
    if n < k:
        return 0
    return factorial(n)//factorial(n-k)


def matrix(linear,K,jordan=False,seed='small'):
    mons=[(i,d-i) for d in range(K) for i in range(d+1)]
    rows = {(r,i,j):r*len(mons)+h for r in range(5) for h,(i,j) in enumerate(mons)}
    cols = keys(K,jordan)
    M = fmpq_mat(len(rows),len(cols))
    for row,dy,co,((name,dx0,dy0),) in linear:
        for col,(field,i,j) in enumerate(cols):
            if name!=field or i<dx0 or j<dy0:
                continue
            rr=rows.get((row,i-dx0,j-dy0+dy))
            if rr is not None:
                M[rr,col] += co*falling(i,dx0)*falling(j,dy0)
    if jordan:
        # Scaled axial translation has projected angular derivatives
        # (eta*c,eta,0)*exp(-3x); axial rotation contributes theta*exp(-2x).
        wt,g=(2,fmpq(1,11)) if seed=='small' else (-3,1)
        for row,ydeg,co,rate,col in [(0,0,fmpq(1,2),-wt-1,-2),(0,1,1,-wt-1,-2),
                                     (1,0,1,-wt-1,-2),(2,0,g,-wt-1,-2),
                                     (2,0,2,-wt,-1),(3,0,1,-wt,-1)]:
            for i in range(K-ydeg):
                M[rows[row,i,ydeg],len(cols)+col]=co*fmpq(rate**i,factorial(i))
    return M


def select(M,rows,cols):
    return fmpq_mat(len(rows),len(cols),[M[i,j] for i in rows for j in cols])


def pivots(M):
    rr,r=M.rref()
    return [next(j for j in range(M.ncols()) if rr[i,j]) for i in range(r)]


def mod(M,p=40009):
    inv = {}
    def val(i,j):
        v = M[i,j]
        den = int(v.q)%p
        if den not in inv:
            inv[den]=pow(den,-1,p)
        return int(v.p)%p*inv[den]%p
    return nmod_mat([[val(i,j) for j in range(M.ncols())] for i in range(M.nrows())],p)


class Span:
    def __init__(self,M):
        m = mod(M)
        J,I = pivots(m),pivots(m.transpose())
        self.allrows=range(M.nrows())
        self.I,self.J=I,J
        self.A=select(M,I,J)
        self.C=select(M,self.allrows,J)
        free=sorted(set(range(M.ncols()))-set(J))
        self.sol=self.A.solve(select(M,I,free),algorithm='dixon')
        assert self.C*self.sol==select(M,self.allrows,free)
        H=fmpq_mat(M.ncols(),len(free))
        for i,a in enumerate(J):
            for j in range(len(free)):
                H[a,j]=-self.sol[i,j]
        for i,a in enumerate(free):
            H[a,i]=1
        self.kernel=H
        print('verified shape, rank',M.nrows(),M.ncols(),len(J),flush=True)

    def remainder(self,Q):
        B=select(Q,self.I,range(Q.ncols()))
        return Q-self.C*self.A.solve(B,algorithm='dixon')


def lowbasis(ker,ks,K,seed='small'):
    # Only those entries can enter a quadratic through spatial degree K-1.
    used=[j for j,(name,i,h) in enumerate(ks) if i+h<=K]
    sub=select(ker,used,range(ker.ncols()))
    cols=pivots(mod(sub))
    P=select(ker,range(ker.nrows()),cols)
    assert sub.rank()==len(cols)
    # Put profile entries first. Complete to dual coordinates for the low projection.
    profile=[ks.index((name,i,0)) for name in ['u','v'] for i in range(2)]
    if seed=='p2':
        profile+=[i for i in used if ks[i][0] in ('u','v') and i not in profile]
    ordered=profile+[i for i in used if i not in profile]
    rid=pivots(mod(select(P,ordered,range(P.ncols()))).transpose())
    coords=[ordered[i] for i in rid]
    P=P*select(P,coords,range(P.ncols())).inv()
    if seed=='small':assert coords[:4]==profile
    assert all(ker[ks.index(('ell',0,0)),j]==0 for j in range(ker.ncols()))
    print('low projection and its coordinates',len(coords),[ks[i] for i in coords],flush=True)
    return P,coords


def jets(H,ks):
    vals=[]
    for col in range(H.ncols()):
        byname={name:{} for name,_,_ in ks}
        for j,(name,i,h) in enumerate(ks):
            if H[j,col]:
                byname[name][(i,h)]=H[j,col]
        vals.append({name:ring.from_dict(v) for name,v in byname.items()})
    return vals


def p2_obstructions(rows,rank,mons,dilation):
    """Report rationally checkable restrictions on the simple profile weights."""
    D=sy.Matrix(dilation.nrows(),dilation.ncols(),lambda i,j:sy.Rational(str(dilation[i,j])))
    roots=[sy.Integer(10),sy.Integer(-4),sy.Integer(-2),(19+sy.sqrt(697))/2]
    for weight in roots:
        eig=(D-weight*sy.eye(D.rows)).nullspace()
        assert len(eig)==1
        vec=eig[0]
        assert any(vec[i]!=0 for i in range(6))
        # All coefficients lie in the same simple number field. Reduce once
        # per monomial and do the row contractions over Q.
        quad=[sy.expand(vec[a]*vec[b]) for a,b in mons]
        irr=sy.sqrt(697)
        coeff=fmpq_mat(len(mons),2)
        for i,term in enumerate(quad):
            t=term.coeff(irr)
            coeff[i,0]=rational(term-t*irr)
            coeff[i,1]=rational(t)
        rem=select(rows,range(rank),range(len(mons)))*coeff
        ok=rem==fmpq_mat(rank,2)
        print('pure dilation eigenvector',weight,'second-order compatible',ok,flush=True)
        if weight==10:assert ok


def compute(K,extra,jordan,seed,linear_only=False):
    ts = monotonic()
    lin,quad=table(seed)
    hi=Span(matrix(lin,K+extra,jordan,seed)).kernel
    ks=keys(K+extra,jordan)
    if jordan:
        for name in ('eta','theta'):
            assert all(hi[ks.index((name,0,0)),j]==0 for j in range(hi.ncols()))
        print('first-order Jordan sources both zero',flush=True)
    H,coords=lowbasis(hi,ks,K,seed)
    fields=jets(H,ks)
    # Project the radial generator to profile coordinates (ordinary Taylor coefficients).
    pc=[i for i in coords if ks[i][0] in ('u','v')]
    did=[ks.index((ks[i][0],ks[i][1]+1,0)) for i in pc]
    dil=select(H,did,range(len(pc)))
    assert select(H,did,range(len(pc),H.ncols()))==fmpq_mat(len(pc),H.ncols()-len(pc))
    for i,ic in enumerate(pc):
        for j in range(len(pc)):
            dil[i,j]*=ks[ic][1]+1
    print('profile dilation',dil,'characteristic polynomial',dil.charpoly().factor(),flush=True)
    ds=[ks.index((ks[i][0],ks[i][1]+1,ks[i][2])) for i in coords]
    full=select(H,ds,range(len(coords)))
    for i,ic in enumerate(coords):
        for j in range(len(coords)):full[i,j]*=ks[ic][1]+1
    print('full dilation characteristic polynomial',full.charpoly().factor(),flush=True)
    if linear_only:
        print('PASS linear only',flush=True)
        return
    span=Span(matrix(lin,K,jordan,seed))
    mons=list(combinations_with_replacement(range(len(coords)),2))
    n=K*(K+1)//2
    QQ=fmpq_mat(5*n,len(mons))
    der={}
    for ff,jj in enumerate(fields):
        for row,j,co,fac in quad:
            for key in fac:
                if (ff,key) in der: continue
                name,i,h=key
                a=jj[name]
                for _ in range(i): a=a.derivative(0)
                for _ in range(h): a=a.derivative(1)
                der[ff,key]=a
    for h,(a,b) in enumerate(mons):
        eq=[ring.constant(0) for _ in range(5)]
        for row,j,co,(v,w) in quad:
            term=der[a,v]*der[b,w]
            if a!=b:
                term+=der[b,v]*der[a,w]
            eq[row]+=co*Y**j*term
        for rr,e in enumerate(eq):
            for (i,j),co in e.to_dict().items():
                d=i+j
                if d<K:
                    QQ[rr*n+d*(d+1)//2+i,h]=co
    rr,r=span.remainder(QQ).rref()
    print('quadratic rank',r,'on',len(mons),'monomials',flush=True)
    if seed=='p2':
        p2_obstructions(rr,r,mons,full)
    else:
        for i in range(r):
            terms=[(mons[j],str(rr[i,j])) for j in range(len(mons)) if rr[i,j]]
            print('obstruction',terms,flush=True)
    print('PASS seconds',round(monotonic()-ts,2),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('K',type=int)
    ap.add_argument('--extra',type=int,default=4)
    ap.add_argument('--jordan',action='store_true')
    ap.add_argument('--seed',choices=['small','p2'],default='small')
    ap.add_argument('--linear-only',action='store_true')
    a=ap.parse_args()
    compute(a.K,a.extra,a.jordan,a.seed,a.linear_only)
