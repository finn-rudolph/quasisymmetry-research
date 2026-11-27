# Last updated 2026-11-27 00:30 by X47
"""Exact left relations over Q[s]. Together with one nonzero modular determinant these are a Cramer circuit for the K65 line."""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
from collections import Counter
from fractions import Fraction
from flint import fmpq,fmpq_poly,nmod_mat
sys.path.insert(0,'swarm/M55')
import cert_line as cl

ZERO=fmpq_poly([]);ONE=fmpq_poly([1])
def prepare(folder,probe):
    S,fs=cl.load_system(str(folder/'system.json'))
    st=json.loads((folder/'struct.json').read_text())
    sp=json.loads((folder/'support.json').read_text())
    L=cl.Linear(fs,sp['support'],st['order'],cl.load_rhs(S))
    relations=[(r,sorted(map(int,c.keys()))) for r,c in json.loads(Path(probe).read_text())]
    piv_cols=set(st['pivots']);piv_rows=set(st['pivot_rows'])
    assert {r for r,_ in relations}==set(range(len(L.rows)))-piv_rows
    assert len(piv_cols)==len(piv_rows)==st['rank']
    assert all(set(s)<=piv_rows for _,s in relations)
    coefficients={}
    touched={i for r,s in relations for i in s+[r]}
    A={r:{} for r in touched}
    for r,c,d in L.entries:
        if r not in touched or c not in piv_cols:continue
        key=id(d)
        if key not in coefficients:
            coeff=[fmpq(0)]*(max(d)+1)
            for e,v in d.items():coeff[e]=fmpq(v.numerator,v.denominator)
            coefficients[key]=fmpq_poly(coeff)
        A[r][c]=coefficients[key]
    return L,st,A,relations

def scalar(q):
    return fmpq_poly([q])
def simplify(num,den):
    if not num:return ZERO,ONE
    if den.is_one():return num,den
    g=num.gcd(den)
    num=num//g;den=den//g
    lc=den.leading_coefficient()
    return num/lc,den/lc
def verify(A,r,supp,sol,rhs):
    common=ONE
    for n,d in sol.values():common=common*(d//common.gcd(d))
    co={i:n*(common//d) for i,(n,d) in sol.items()}
    S={j:-f*common for j,f in A[r].items()}
    for i,v in co.items():
        for j,f in A[i].items():S[j]=S.get(j,ZERO)+v*f
    assert all(not q for q in S.values()),('left row failed',r)
    assert sum((q*rhs.get(i,0).numerator for i,q in co.items()),ZERO)==common*rhs.get(r,0).numerator
    return common,co

def solve(A,r,supp,p,at,degree=lambda f:f.degree(),evaluate=None):
    # Choose the sparsest exact column equations forming a square nonsingular system at the price point.
    eq={}
    for i in supp:
        for j,f in A[i].items():eq.setdefault(j,{})[i]=f
    cols=sorted(eq,key=lambda j:(len(eq[j]),max(degree(f) for f in eq[j].values()),j))
    def val(f):
        q=f(at) if evaluate is None else evaluate(f);return int(q.p)*pow(int(q.q),-1,p)%p
    m=nmod_mat([[val(eq[j][i]) if i in eq[j] else 0 for j in cols] for i in supp],p)
    R,rank=m.rref();assert rank==len(supp)
    chosen=[];k=0
    for j,c in enumerate(cols):
        if k<rank and R[k,j]:
            chosen.append(c);k+=1
    equations={j:(dict(eq[j]),A[r].get(j,ZERO)) for j in chosen}
    piv=[]
    while equations:
        occ=Counter(i for C,_ in equations.values() for i in C)
        _,j,i=min(((len(C)-1)*(occ[i]-1),j,i) for j,(C,b) in equations.items() for i in C)
        base,rhs=equations.pop(j);v=base.pop(i);piv.append((i,v,base,rhs))
        for k,(C,b) in list(equations.items()):
            u=C.pop(i,None)
            if u is None:continue
            div=u.gcd(v);a=v//div;e=u//div
            D={c:a*q for c,q in C.items()}
            for c,q in base.items():D[c]=D.get(c,ZERO)-e*q
            D={c:q for c,q in D.items() if q}
            br=a*b-e*rhs
            # Primitive parts prevent growth in Q[s] during fraction-free elimination.
            if not D:raise ArithmeticError('singular selected minor')
            div=br
            for q in D.values():
                div=div.gcd(q)
                if degree(div)==0:break
            if degree(div)>0:
                D={c:q//div for c,q in D.items()};br=br//div
            lc=next(iter(D.values())).leading_coefficient()
            equations[k]=({c:q/lc for c,q in D.items()},br/lc)
    sol={}
    for i,v,C,b in reversed(piv):
        common=ONE
        for c in C:
            d=sol[c][1];common=common*(d//common.gcd(d))
        num=b*common
        for c,u in C.items():
            n,d=sol[c];num-=u*n*(common//d)
        sol[i]=simplify(num,v*common)
    return sol

def main(a):
    L,st,A,rels=prepare(a.folder,a.probe);start=time.monotonic()
    cert=[]
    if a.only is not None:rels=[v for v in rels if v[0]==a.only]
    for r,supp in sorted(rels,key=lambda v:len(v[1])):
        sol=solve(A,r,supp,2147483647,177)
        D,co=verify(A,r,supp,sol,L.rhs)
        def poly(q):return [str(v) for v in q.coeffs()]
        cert.append([r,poly(D),[[i,poly(q)] for i,q in sorted(co.items())]])
        print('verified row',r,'support',len(supp),'degrees',D.degree(),max(q.degree() for q in co.values()),'elapsed',round(time.monotonic()-start,1),flush=True)
    a.out.write_text(json.dumps(cert,separators=(',',':')))
    print('relations',len(cert),'content',cl.sha256_file(str(a.out)),flush=True)
    if a.only is None:
        p=st['P'];at=st['tstar']
        A=L.dense_modp(at,p,rows=st['pivot_rows'],cols=st['pivots'])
        det=int(nmod_mat(A,p).det())
        assert det
        print('determinant witness at',at,'mod',p,det,'rank',len(A),flush=True)
        print('VERIFIED exact Cramer certificate D(s)*g^2 on h=3, degree bound',len(A)*L.kmax,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder',type=Path);ap.add_argument('probe');ap.add_argument('out',type=Path);ap.add_argument('--only',type=int)
    main(ap.parse_args())
