"""Verify the proposed boundary series by substitution. Check the two
mixed products back in the slot ring, including the profile substitutions.
"""
from functools import lru_cache
from flint import fmpq_mat
from P_matrix import Matrix, generate, remove
from hseries import Horizon,Series
from end2 import Lift


def substitute(q,F,rows,data,rate):
    """Evaluate truncated series left to right using ordinary convolution.
    No series differentiation, linear solver, or shift of the vector field
    from the proposed recurrences is used here.
    """
    N=data.N
    one,zero=data.one,data.zero
    u=data.g
    if rate<0:
        initial={}
    else:
        initial=dict(v=1,b=2,s=-4)
    series = {j:[one*initial.get(j,0)]+arr[1:] for j,arr in data.xs.items() if j in F}
    assert set(series)==set(F)
    @lru_cache(None)
    def prod(key):
        if not key:
            return [one]+[zero]*N
        j=key[0]
        head,rest=series[j],prod(key[1:])
        return [sum((head[h]*rest[i-h] for h in range(i+1) if head[h] and rest[i-h]),zero)
                for i in range(N+1)]
    def evaluate(f):
        out=[zero]*(N+1)
        for mon,c in f.to_dict().items():
            coeff=one*c
            inds=[]
            for j,power in zip(q.names,mon):
                if not power:
                    continue
                if j in ('d','H'):
                    coeff*=u[j.lower()]**int(power)
                else:
                    inds.extend([j]*int(power))
            for i,a in enumerate(prod(tuple(inds))):
                out[i]+=coeff*a
        return out
    for nm,f in F.items():
        assert evaluate(f)==[a*rate*i for i,a in enumerate(series[nm])]
    for f,expected in rows:
        vals=evaluate(f)
        if rate>0:
            vals=[z.compose(*(data.C0 if j=='C' else u[j] for j in data.names)) for z in vals]
        assert vals==expected
    print('unshifted substitution',N,'steps, all field and residual coefficients PASS',flush=True)


def product(G,case,degree):
    m=Matrix()
    m.setup(G,case,degree)
    target=m.g['X']**(7 if case==1 else 13)*m.g['Y']**(7 if case==1 else 2)
    row=m.idx[next(iter(target.to_dict()))]
    cols,rows=m.independent({row:1})
    # Use rational matrices. Only the choice of equations and columns
    # depends on a rank test. The final test is an exact polynomial identity.
    A=fmpq_mat(len(rows),len(cols))
    rhs=fmpq_mat(len(rows),1)
    for i,r in enumerate(rows):
        rhs[i,0]=int(r==row)
        for j,c in enumerate(cols):
            A[i,j]=m.columns[c].get(r,0)
    weights=A.solve(rhs)
    mult=[{} for f in m.pol]
    for j,c in enumerate(cols):
        idx,mon,scale=m.slots[c]
        mult[idx][mon]=weights[j,0]*scale
    mult=[m.ctx.from_dict(t) for t in mult]
    diff=target-sum((h*f for h,f in zip(mult,m.pol)),m.ctx.constant(0))
    quot,rem=divmod(diff,m.pol[4])
    assert not rem
    mult[4]+=quot
    # Undo both substitutions for d. Back in the original slot ring
    # the discrepancy in case 2 must be explicitly divisible by W0.
    X,Y,B,V,A,C,W,d,h=G.ctx.gens()
    images=[d*Y*X**(3-case) if j=='d' else G.g[j] for j in m.vs]
    W0=G.extra[1]
    cofactor=G.zero
    total=G.zero
    for a,form,f in zip(mult,m.pol,G.F):
        if not a:
            continue
        a=a.compose(*images)
        difference=form.compose(*images)-f
        if case==1:
            assert not difference.subs({'V':0})
        else:
            q,rem=divmod(difference,W0)
            assert not rem
            cofactor+=a*q
        total+=a*f
    delta=total+cofactor*W0-target.compose(*images)
    assert not (delta.subs({'V':0}) if case==1 else delta)
    print('slot ring identity',target,'using',sum(bool(a) for a in mult),
          'nonzero multipliers, W0 multiplier terms',len(cofactor),'PASS',flush=True)


if __name__=='__main__':
    from flint import fmpq
    q=Horizon('x').extend()
    S=Series(q,24)
    rows=S.solve()
    substitute(q,q.field,[(q.R,rows)],S,fmpq(-1,2))
    L=Lift('u')
    L.lift()
    G=generate(10)
    substitute(L,L.FF,[(L.R0,G.red),(L.N0,G.NR)],G,2)
    remove(G)
    assert G.F==[f.compose(*(G.extra[1] if j=='W' else G.g[j] for j in G.names))
                 for f in G.red+G.NR]
    product(G,1,14)
    product(G,2,15)
