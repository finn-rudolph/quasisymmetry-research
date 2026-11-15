"""Exact-Q s0_1 stage-eleven point and two-prime exported-core audits.

Run only via swarm/sw run X29. No nonlinear solver, network, or writes
outside X29. The point is built by linear harmonic/Killing recurrences.
"""
import json
import sys
import time
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import numpy as np
from flint import fmpq, fmpq_mat, nmod_mat, nmod_mpoly, nmod_mpoly_ctx
sys.path.insert(0, 'swarm/X12')
from rational import assemble
sys.path.insert(0, 'swarm/X13')
from artifacts import equations

OUT=Path('swarm/X29/runs')
start=time.time()
S,terms,linear=assemble(11)
R=S.R
free=R.harmonic_basis()[2]
q=lambda a: fmpq(str(a))
X=[fmpq(0) for _ in S.cols]
H=[[0,1,1],[1,0,0],[1,0,0]]
U=[[0,1,2],[-1,0,0],[-2,0,0]]
for j,col in enumerate(S.cols):
    if col[1]>2: continue
    if col[0]=='chi':
        mon=free[col[2]]
        if col[1]==1: X[j]=fmpq(int(mon==(0,0,1)))
        else:
            inds=[i for i in range(3) for _ in range(mon[i])]
            X[j]=fmpq(H[inds[0]][inds[1]],2 if inds[0]==inds[1] else 1)
    elif col[1]==1: X[j]=fmpq([0,1,1][col[2]])
    else: X[j]=fmpq(U[col[2]][R.mons[col[3]].index(1)])

levels=[]
for n in range(3,12):
    ci=[j for j,col in enumerate(S.cols) if col[0]=='chi' and col[1]==n
        and (free[col[2]][1]+free[col[2]][2])%2]
    ri=[j for j,row in enumerate(S.rows) if row[0]=='dot' and row[1]==n]
    cindex={j:i for i,j in enumerate(ci)}
    rindex={j:i for i,j in enumerate(ri)}
    A=[[fmpq(0) for _ in range(len(ci)+1)] for _ in ri]
    for (row,cc,uc),value in terms.items():
        if row not in rindex or not X[uc]: continue
        i=rindex[row]
        value=q(value)*X[uc]
        if cc in cindex: A[i][cindex[cc]]+=value
        elif X[cc]: A[i][-1]-=value*X[cc]
    mat,rank=fmpq_mat(A).rref()
    piv=[]
    for i in range(rank):
        js=[j for j in range(len(ci)+1) if mat[i,j]]
        assert js and js[0]<len(ci), ('inconsistent',n)
        piv.append(js[0])
        X[ci[js[0]]]=mat[i,len(ci)]
    assert len(ci)-len(piv)==1, (n,len(ci),len(piv))
    # All nonpivot chi coordinates are chosen zero. Higher u is exactly zero.
    levels.append(dict(level=n,harmonic_invariant_columns=len(ci),rank=len(piv),free=1))
    print('LINEAR LEVEL',n,'rank',len(piv),'free1',flush=True)

raw=[fmpq(0) for _ in S.rows]
for (row,cc,uc),value in terms.items():
    if X[cc] and X[uc]: raw[row]+=q(value)*X[cc]*X[uc]
for row,cc,value in linear:
    if X[cc]: raw[row]+=q(value)*X[cc]
raw[S.rows.index(('dot',1,0,R.idx[(0,0,0)]))]-=1
assert not any(raw)

# Independent polynomial dictionary differentiation of the full witness.
chi={}
for j,col in enumerate(S.cols):
    if col[0]!='chi' or not X[j]: continue
    a,b,c=free[col[2]]
    for i in range(a//2+1):
        for k in range(b//2+1):
            mon=(a-2*i,b-2*k,c+2*(i+k))
            fac=fmpq((-1)**(i+k)*comb(i+k,i)*factorial(a)*factorial(b)*factorial(c),
                     factorial(mon[0])*factorial(mon[1])*factorial(mon[2]))
            chi[mon]=chi.get(mon,fmpq(0))+fac*X[j]
chi={m:v for m,v in chi.items() if v}
def add(*polys):
    out={}
    for pol in polys:
        for m,v in pol.items(): out[m]=out.get(m,fmpq(0))+v
    return {m:v for m,v in out.items() if v}
def scale(pol,c): return {m:c*v for m,v in pol.items() if c*v}
def deriv(pol,j):
    out={}
    for m,v in pol.items():
        if m[j]:
            mm=list(m);mm[j]-=1;out[tuple(mm)]=v*m[j]
    return out
def mul(A,B):
    out={}
    for m,a in A.items():
        for n,b in B.items():
            k=tuple(m[i]+n[i] for i in range(3));out[k]=out.get(k,fmpq(0))+a*b
    return {m:v for m,v in out.items() if v}
def trunc(pol,d): return {m:v for m,v in pol.items() if sum(m)<=d}
u=[{(0,1,0):fmpq(1),(0,0,1):fmpq(2)},
   {(0,0,0):fmpq(1),(1,0,0):fmpq(-1)},
   {(0,0,0):fmpq(1),(1,0,0):fmpq(-2)}]
B=[deriv(chi,j) for j in range(3)]
assert not add(*(deriv(B[j],j) for j in range(3)))
assert not add(*(deriv(u[j],j) for j in range(3)))
dot=add(*(mul(u[j],B[j]) for j in range(3)),{(0,0,0):fmpq(-1)})
assert not trunc(dot,10)
for i in range(3):
    br=add(*(mul(u[j],deriv(B[i],j)) for j in range(3)),
           *(scale(mul(B[j],deriv(u[i],j)),-1) for j in range(3)))
    assert not trunc(br,9)
assert all((m[1]+m[2])%2==1 for m in chi)
F=add(*(mul(b,b) for b in B))
G=add(*(mul(B[j],deriv(F,j)) for j in range(3)))
gradF=[deriv(F,j).get((0,0,0),fmpq(0)) for j in range(3)]
gradG=[deriv(G,j).get((0,0,0),fmpq(0)) for j in range(3)]
W=gradF[0]*gradG[1]-gradF[1]*gradG[0]
assert W
print('EXACT Q RAW ROWS',len(raw),'PASS W',W,flush=True)

point=dict(stage=11,second_jet=[1,1,1,1,-1],W=str(W),
           chi_terms=[dict(monomial=list(m),coefficient=str(v)) for m,v in sorted(chi.items())],
           original_jet=[dict(column=j,descriptor=list(S.cols[j]),value=str(v))
                         for j,v in enumerate(X) if v],
           affine_u=['y+2*z','1-x','1-2*x'],gradF=list(map(str,gradF)),gradG=list(map(str,gradG)),
           all_original_rows_zero=True,original_row_count=len(raw),
           independent_polynomial_derivative_check=True,
           parity=True,levels=levels,
           scope='Exact finite jet; affine Killing witness; analytic continuation follows Theorem B')
(OUT/'s0_1_rational_point.json').write_text(json.dumps(point,indent=2))

modchecks=[]
for prime in (32003,32009):
    path=OUT/f's0_1_p{prime}_L11.json'
    d=json.loads(path.read_text())
    rawvalues={ent['name']:X[ent['column']] for group in d['kernel_coordinates'].values() for ent in group}
    rawvalues['rankW']=W;rawvalues['iv_rankW']=1/W
    names=d['variables']
    values=[rawvalues[name] for name in names]
    residues=[int(v.numerator)*pow(int(v.denominator),-1,prime)%prime for v in values]
    ctx=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
    eqs=[nmod_mpoly(e,ctx) for e in equations(d)]
    ev=[int(f(*residues)) for f in eqs]
    assert not any(ev), (prime,[(i,e) for i,e in enumerate(ev) if e][:5])
    jac=[[int(f.derivative(j)(*residues)) for j in range(len(names))] for f in eqs]
    rank=nmod_mat(jac,prime).rank()
    descriptors={ent['name']:ent['descriptor'] for group in d['kernel_coordinates'].values() for ent in group}
    killed=[j for j,name in enumerate(names) if name in descriptors and descriptors[name][0]=='u']
    iw=names.index('rankW'); ii=names.index('iv_rankW')
    for eq in eqs:
        specialized={}
        for mon,coef in eq.to_dict().items():
            if any(mon[j] for j in killed): continue
            mm=list(mon);cancel=min(mm[iw],mm[ii]);mm[iw]-=cancel;mm[ii]-=cancel
            mon=tuple(mm);specialized[mon]=(specialized.get(mon,0)+int(coef))%prime
        assert not any(specialized.values()), 'Killing coordinate family check failed'
    # Independent full raw Jacobian with every invariant level>=3 column.
    columns=[j for j,col in enumerate(S.cols) if col[1]>=3 and
             (((free[col[2]][1]+free[col[2]][2])%2==1) if col[0]=='chi' else
              ((R.mons[col[3]][1]+R.mons[col[3]][2])%2==(1 if col[2]==0 else 0)))]
    idx={col:j for j,col in enumerate(columns)}
    rx=[int(v.numerator)*pow(int(v.denominator),-1,prime)%prime for v in X]
    rr=[[0]*len(columns) for _ in S.rows]
    coeffcache={}
    def modcoef(value):
        if value not in coeffcache:
            v=Fraction(value);coeffcache[value]=v.numerator*pow(v.denominator,-1,prime)%prime
        return coeffcache[value]
    for (row,cc,uc),value in terms.items():
        if cc in idx and rx[uc]: rr[row][idx[cc]]=(rr[row][idx[cc]]+modcoef(value)*rx[uc])%prime
        if uc in idx and rx[cc]: rr[row][idx[uc]]=(rr[row][idx[uc]]+modcoef(value)*rx[cc])%prime
    for row,col,value in linear:
        if col in idx: rr[row][idx[col]]=(rr[row][idx[col]]+modcoef(value))%prime
    row_ids=[i for i,row in enumerate(rr) if any(row)]
    rr=[rr[i] for i in row_ids]
    rawmat=nmod_mat(rr,prime)
    rawrank=rawmat.rank()
    reduced,checkrank=rawmat.rref()
    assert checkrank==rawrank
    pivot_cols=[next(j for j in range(len(columns)) if reduced[i,j]) for i in range(rawrank)]
    transpose=nmod_mat([[rr[i][j] for i in range(len(rr))] for j in pivot_cols],prime)
    reduced_t,checkrank=transpose.rref()
    assert checkrank==rawrank
    pivot_rows=[next(j for j in range(len(rr)) if reduced_t[i,j]) for i in range(rawrank)]
    minor=nmod_mat([[rr[i][j] for j in pivot_cols] for i in pivot_rows],prime)
    determinant=int(minor.det())
    assert determinant
    print('RAW JACOBIAN',prime,'columns',len(columns),'rank',rawrank,'nullity',len(columns)-rawrank,flush=True)
    rec=dict(prime=prime,model=str(path),variables=names,
             rational_values={name:str(value) for name,value in zip(names,values)},
             field_values=residues,equations=len(eqs),all_exported_equations_zero=True,
             jacobian_rank=rank,tangent_dimension=len(names)-rank,
             killing_coordinate_family_zero_variables=[names[j] for j in killed],
             killing_coordinate_family_dimension=len(names)-len(killed)-1,
             entire_killing_coordinate_family_verified=True,
             raw_invariant_columns=len(columns),raw_nonzero_rows=len(rr),raw_jacobian_rank=rawrank,
             raw_tangent_dimension=len(columns)-rawrank,
             nonzero_raw_minor=dict(size=rawrank,determinant_mod_prime=determinant,
                                   original_rows=[row_ids[i] for i in pivot_rows],
                                   original_columns=[columns[j] for j in pivot_cols]),
             dimension_warning='Tangent dimension at one point, not global component dimension; free tails omitted')
    modchecks.append(rec)
    print('EXPORTED CORE',prime,'PASS','eqs',len(eqs),'vars',len(names),'Jrank',rank,
          'tangent',len(names)-rank,flush=True)
report=dict(point=str(OUT/'s0_1_rational_point.json'),arithmetic='exact rational raw rows and exact finite-field exported rows',
            modular_checks=modchecks,elapsed_seconds=time.time()-start,
            no_nonKilling_germ_claim=True)
(OUT/'s0_1_point_audit.json').write_text(json.dumps(report,indent=2))
print('FINISHED',time.time()-start,flush=True)
