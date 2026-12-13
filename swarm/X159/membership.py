"""Exact weighted identity on the P section. Mod primes select pivots only."""
from positive import Positive,boundary,fmpq
from P_matrix import monoms,pivots,primitive,nmod_mat,fmpz_mat

def check(T,prime):
    y,b,t,a,v,w=T.ctx.gens()
    # W is an unused variable. The fourth/fifth slots are a,V.
    wt=(1,1,2,2,3,100)
    rows=monoms(15,wt)
    idx={m:i for i,m in enumerate(rows)}
    columns=[]; slots=[]
    for i,lst in enumerate(T.by,1):
        for f in lst:
            if not f:continue
            raw,scale=primitive(f)
            assert {sum(q*r for q,r in zip(m,wt)) for m in raw}=={i}
            for e in monoms(15-i,wt):
                columns.append({idx[tuple(q+r for q,r in zip(m,e))]:h for m,h in raw.items()})
                slots.append((f,e,scale))
    m,n=len(rows),len(columns)
    target=54*v**5+y**3*v**4
    print('pivot prime',prime,'weight 15 shape',m,n)
    M=nmod_mat(m,n,prime)
    for i,c in enumerate(columns):
        for j,z in c.items():M[j,i]=z%prime
    P=pivots(M); del M
    N=nmod_mat(len(P),m,prime)
    for j,s in enumerate(P):
        for i,z in columns[s].items():N[j,i]=z%prime
    Q=pivots(N); del N
    assert len(P)==len(Q)
    n=len(P)
    qi={i:j for j,i in enumerate(Q)}
    A=fmpz_mat(n,n); bvec=fmpz_mat(n,1)
    for j,s in enumerate(P):
        for i,z in columns[s].items():
            if i in qi:A[qi[i],j]=z
    for mo,k in target.to_dict().items():
        if idx[mo] in qi:bvec[qi[idx[mo]],0]=int(k)
    print('exact solve',n)
    sols=A.solve(bvec)
    prod=T.zero
    for l,j in enumerate(P):
        f,e,scale=slots[j]
        prod+=T.ctx.from_dict({e:sols[l,0]*scale})*f
    assert prod==target
    print('full original product PASS',prod)
def main():
    T=Positive(boundary(),'P',12).solve()
    for prime in (65521,65519):
        check(T,prime)
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback; traceback.print_exc(); raise SystemExit(3)
