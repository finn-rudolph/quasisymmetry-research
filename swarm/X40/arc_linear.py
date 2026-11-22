# Last updated 2026-11-21 20:34 by X40
"""Small DVR Schur and saturated-image calculations for truncated F_p[a] matrices.
See moving_analysis.md for bounded-input versus saturated-output distinction.
Array entries are nmod_mat coefficients, ordered from a^0 upward.
Higher-order zero remainders alone are not a generic-rank proof.
"""
from flint import nmod_mat as Mat
from arc_witness import S,P,ORDER

def zeros(r,c):return Mat(r,c,[0]*(r*c),P)
def take(A,rows,cols):return Mat([[A[i,j] for j in cols] for i in rows],P)
def pivots(R,rank):return [next(j for j in range(R.ncols()) if R[i,j]) for i in range(rank)]
def mm(A,B,N):
    out=[]
    for n in range(N+1):
        C=zeros(A[0].nrows(),B[0].ncols())
        for j in range(n+1):
            if j<len(A) and n-j<len(B):C=C+A[j]*B[n-j]
        out.append(C)
    return out

def lists(A):
    return [[S([int(A[k][i,j]) for k in range(len(A))]) for j in range(A[0].ncols())] for i in range(A[0].nrows())]
def mats(A,N):return [Mat([[S(c).c[k] for c in row] for row in A],P) for k in range(N+1)]
def cut(c,N):return S(S(c).c[:N+1])
def val(c,N):return next((i for i in range(N+1) if S(c).c[i]),N+1)

def kernel(B,expected=None):
    """Return regular domain kernel coefficients and singular-pivot valuations.
    Valid through returned precision. Caller supplies independent upper bound
    on rank (or lower bound on kernel dimension) for an all-order conclusion.
    """
    order=len(B)-1
    R,rank=B[0].rref();J=pivots(R,rank)
    Rt,rt=B[0].transpose().rref();rr=pivots(Rt,rt)
    free=[j for j in range(B[0].ncols()) if j not in J]
    U=[take(A,rr,J) for A in B];C=[take(A,rr,free) for A in B]
    inv=U[0].inv();H=[]
    for n in range(order+1):
        rhs=C[n]
        for j in range(1,n+1):rhs=rhs+U[j]*H[n-j]
        H.append(-(inv*rhs))
    K=[]
    for n in range(order+1):
        T=zeros(B[0].ncols(),len(free))
        for i,j in enumerate(J):
            for k in range(len(free)):T[j,k]=H[n][i,k]
        if n==0:
            for k,j in enumerate(free):T[j,k]=1
        K.append(T)
    D=[row for row in lists(mm(B,K,order)) if any(row)]
    V=[[S(int(i==j)) for j in range(len(free))] for i in range(len(free))]
    precision=order;cost=0;valuations=[]
    while D and D[0]:
        opts=[(val(c,precision),i,j) for i,row in enumerate(D) for j,c in enumerate(row) if val(c,precision)<=precision]
        if not opts:break
        nu,i,j=min(opts)
        if nu:
            D=[[cut(c.shift(-nu),precision-nu) for c in row] for row in D]
            precision-=nu;cost+=nu
        pivot=D[i][j];assert pivot.c[0]
        others=[k for k in range(len(D[0])) if k!=j]
        ratios=[cut(D[i][k]/pivot,precision) for k in others]
        D=[[cut(row[k]-row[j]*r,precision) for k,r in zip(others,ratios)] for ii,row in enumerate(D) if ii!=i]
        V=[[cut(row[k]-row[j]*r,precision) for k,r in zip(others,ratios)] for row in V]
        valuations.append(cost)
    if expected is not None:assert len(V[0])==expected
    result=mm(K,mats(V,precision),precision)
    assert all(A.rank()==0 for A in mm(B,result,precision))
    assert result[0].rank()==result[0].ncols()
    return result,valuations,precision

def image(A,expected=None):
    """Saturate output image; return regular basis, pivot rows, valuations.
    Basis precision can be smaller than input precision owing to divisions.
    """
    N=len(A)-1
    cols=[([S([int(a[i,j]) for a in A]) for i in range(A[0].nrows())],N) for j in range(A[0].ncols())]
    basis=[];rows=[];vals=[]
    while cols:
        nu,j=min((min(val(f,prec) for f in col),j) for j,(col,prec) in enumerate(cols))
        col,prec=cols.pop(j)
        if nu>prec:continue
        col=[cut(f.shift(-nu),prec-nu) for f in col];prec-=nu
        row=next(i for i,f in enumerate(col) if f.c[0]);pivot=col[row]
        col=[cut(f/pivot,prec) for f in col]
        basis.append((col,prec));rows.append(row);vals.append(nu)
        updated=[]
        for old,oldprec in cols:
            coeff=old[row];cv=val(coeff,oldprec)
            newprec=min(oldprec,prec+cv)
            updated.append(([cut(f-coeff*b,newprec) for f,b in zip(old,col)],newprec))
        cols=updated
    if expected is not None:assert len(basis)==expected
    precision=min(prec for col,prec in basis)
    result=mats([[col[i] for col,prec in basis] for i in range(A[0].nrows())],precision)
    assert result[0].rank()==len(basis)
    return result,rows,vals,precision

def quotient(basis,piv,source):
    """Return b_N-H b_P on the regular saturated-image chart, with precision.
    Does not check bounded-input torsion; kernel reconstruction must do that.
    """
    N=min(len(basis),len(source))-1
    comp=[i for i in range(basis[0].nrows()) if i not in piv]
    cols=list(range(basis[0].ncols()))
    U=[take(A,piv,cols) for A in basis[:N+1]]
    bp=[take(b,piv,[0]) for b in source[:N+1]]
    inv=U[0].inv();coords=[]
    for n in range(N+1):
        rhs=bp[n]
        for j in range(1,n+1):rhs=rhs-U[j]*coords[n-j]
        coords.append(inv*rhs)
    full=mm(basis,coords,N)
    assert all(not (source[k]-full[k])[i,0] for k in range(N+1) for i in piv)
    return [take(source[i]-full[i],comp,[0]) for i in range(N+1)],comp
