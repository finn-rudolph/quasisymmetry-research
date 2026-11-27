# Last updated 2026-11-27 02:21 by X43
"""Test characteristic-zero lifts of the nilpotent rt corner on the homogeneous quadratic."""
import argparse
from hashlib import sha256
import sys
from pathlib import Path

from qslib import singular
from inputs import load_rows, spec, toric_setup, toric_transform, digest

parser=argparse.ArgumentParser()
parser.add_argument('src',type=Path)
parser.add_argument('--thick-curve',action='store_true')
options=parser.parse_args()
src=options.src
char,rows=load_rows(src); assert char==0
names,boundary,matrix=toric_setup(spec('rtT'))
assert names==['T','Z','Up','Vp','Q']
transformed=toric_transform(rows,names,boundary,matrix,2,['T'])
# Set Q=Z=0 in the thin rows and specialize g=6 after exact transformation.
# The thin fibre formulas give candidates for the support. The square test is a sufficient lift probe.
inputs=[]
for row in transformed:
    pol=[]
    for ((ht,gg),t,z,u,v,q),c in row.items():
        if z or q:
            continue
        value=c*6**gg
        pol.append(str(value)+''.join(f'*{x}^{k}' for x,k in zip(['h','T','Up','Vp'],[ht,t,u,v]) if k))
    inputs.append('+'.join(pol) if pol else '0')
for p in [65521,0]:
    main=f'ring S=({p},h),(T,Up,Vp),dp;minpoly=2*h^2-27*h+59;option(redSB);'
    main+='print("MINPOLY "+string(minpoly));'
    main+=f'ideal I={",".join(inputs)};ideal G=std(I+ideal(T));'
    main+='print("THIN "+string(dim(G))+" "+string(vdim(G)));print("G "+string(G));'
    main+='ideal N=std(I+ideal(T^2));print("SQUARE "+string(dim(N))+" "+string(vdim(N)));ideal B=std(quotient(N,ideal(T)));print("CORNER "+string(B));'
    r=singular.run(main.replace('+-','-'),timeout=90,max_rss_gb=1.8)
    print('PROBE',p,digest(src),r.ok,r.reason,round(r.seconds,2),[v[:800] for v in r.output.splitlines() if v.startswith(('MINPOLY','THIN','SQUARE','G ','CORNER'))],flush=True)
    if not r.ok:print(r.output[-300:]);sys.exit(3)

# On the faithfully flat b-cover set g=6*b^12 and h=t*b^12,
# and rescale the jets as in transfer.md. Check exact first-order lifts at the thin point.
from sympy import QQ, sqrt
from sympy.polys.matrices import DomainMatrix
K=QQ.algebraic_field(sqrt(257))
t=K.from_sympy((27+sqrt(257))/4)
point={'t':t,'Z':K.zero,'Up':(48*t-41)/643,'Vp':(7272*t-125488)/413449,'Q':K.zero}
variables=['t','Z','Up','Vp','Q']
weight={'T':-6,'Z':6,'Up':0,'Vp':-12,'Q':-6}
jacobian=[]
rhs=[]
quadratic=[]
for row in transformed:
    d0={12*(ht+gg)+sum(i*weight[name] for i,name in zip(ex,names))
        for ((ht,gg),*ex) in row if ex[0]==0}
    assert len(d0)==1
    d0,=d0
    F=K.zero
    grad=[K.zero]*5
    top={-12:K.zero,12:K.zero}
    q_terms=[K.zero,K.zero,K.zero]
    for ((ht,gg),*ex),coefficient in row.items():
        coeff=K.convert(coefficient)*6**gg
        powers=[ht,*ex[1:]]
        val=coeff
        for name,e in zip(variables,powers):
            val*=point[name]**e
        if ex[0]==0:
            F+=val
            zs,qs=powers[1],powers[4]
            if zs+qs==2:
                q_terms[zs]+=coeff*t**ht*point['Up']**ex[2]*point['Vp']**ex[3]
            for j,e in enumerate(powers):
                if not e: continue
                diff=coeff*e
                for i,(name,power) in enumerate(zip(variables,powers)):
                    diff*=point[name]**(power-int(i==j))
                grad[j]+=diff
        else:
            assert ex[0]==1
            d=12*(ht+gg)+sum(i*weight[name] for i,name in zip(ex,names))-d0
            assert d in top
            top[d]+=val
    assert not F
    jacobian.append(grad)
    rhs.append([top[-12],top[12]])
    quadratic.append(q_terms)
D=DomainMatrix(jacobian,(23,5),K)
aug=DomainMatrix([a+b for a,b in zip(jacobian,rhs)],(23,7),K)
print('DUAL Q rank',D.rank(),'augmented rank',aug.rank(), 'each',[
    DomainMatrix([a+[b[i]] for a,b in zip(jacobian,rhs)],(23,6),K).rank() for i in range(2)])
for z,q in [(0,1),(1,0),(1,1),(1,-1)]:
    if any(a[1]*z+a[4]*q for a in jacobian):
        continue
    curvature=[q*q*c[0]+z*q*c[1]+z*z*c[2] for c in quadratic]
    base=DomainMatrix([a+[c] for a,c in zip(jacobian,curvature)],(23,6),K)
    extension=DomainMatrix([a+[c]+b for a,c,b in zip(jacobian,curvature,rhs)],(23,8),K)
    print('SECOND Q direction',z,q,'ranks',base.rank(),extension.rank())
    if base.rank()==extension.rank():
        ref,pivots=extension.rref()
        matrices=ref.to_list()
        if 5 in pivots:
            print('SECOND curvature coefficient -B',*[K.to_sympy(matrices[pivots.index(5)][j]) for j in (6,7)])

if options.thick_curve:
    # Retain the full T-linear chart on the exact quadratic. After a unit
    # rescaling of T the only additional parameter is rho=(g/6)^2.
    normalized=[]
    for row in transformed:
        d0,={12*(ht+gg)+sum(i*weight[name] for i,name in zip(ex,names))
             for ((ht,gg),*ex) in row if ex[0]==0}
        terms=[]
        for ((ht,gg),*ex),coefficient in row.items():
            rho=(12*(ht+gg)+sum(i*weight[name] for i,name in zip(ex,names))-d0+12)//24 if ex[0] else 0
            terms.append(str(coefficient*6**gg)+''.join(f'*{v}^{i}' for v,i in
                         zip(['t',*names,'rho'],[ht,*ex,rho]) if i))
        normalized.append('+'.join(terms).replace('+-','-'))
    print('NORMALIZED_ROWS',sha256(','.join(normalized).encode()).hexdigest(),flush=True)
    for p in [65521,0]:
        code=f'ring s=({p},t),(T,Z,Up,Vp,Q,rho),(dp(5),dp(1));minpoly=2*t^2-27*t+59;'
        code+=f'ideal I={",".join(normalized)},T^2,T*Z;ideal G=std(I);'
        code+='print("N "+string(size(G)));print("T_MEMBER "+string(reduce(T,G)==0));'
        code+='ideal B=std(quotient(G,ideal(T))); ideal C=std(eliminate(B,T*Z*Up*Vp*Q));print("ELIM "+string(C));'
        code+='ideal L=std(ideal(T,Z,Q,643*Up-48*t+41,413449*Vp-7272*t+125488));'
        code+='print("GRAPH "+string(size(reduce(B,L))==0));'
        r=singular.run(code,timeout=90,max_rss_gb=2.2)
        print('THICK_CURVE',p,r.ok,r.reason,round(r.seconds,2),r.peak_rss_kb,
              [v[:500] for v in r.output.splitlines() if v.startswith(('N ','T_MEMBER','ELIM','GRAPH'))],flush=True)
        if not r.ok:
            print(r.output[-300:])
