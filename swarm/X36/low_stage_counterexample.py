"""Exact-Q rank-two line-strain jet at stage six with nonzero v''.
Run only via swarm/sw run X36; all output X36.
"""
import json
import sys
from pathlib import Path
import numpy as np
import sympy as sp
from flint import fmpq
from line_model import LineModel
from audit_controls_base import system,zero_unknowns

OUT=Path('swarm/X36/runs')

def value(f,values):
    total=fmpq(0)
    for mon,c in f.to_dict().items():
        term=c
        for q,n in zip(values,mon):
            if n:term*=q**n
        total+=term
    return total

def main():
    stage=int(sys.argv[sys.argv.index('--stage')+1]) if '--stage' in sys.argv else (7 if '--stage7' in sys.argv else 6)
    M=LineModel(stage,['1','0','1','0','0','0','0'],0,())
    for lev in range(3,7):M.line_step(lev)
    if stage>=7:
        fixed={n:fmpq(63 if n=='k3v1' else 0) for n in M.names if n.startswith('k3')}
        M.eqs += [M.ctx.gen(M.names.index(n))-q for n,q in fixed.items()]
        M.eliminate(6);M.compact()
        for lev in range(7,stage+1):M.line_step(lev)
        assert not M.eqs
    vals=[fmpq(0) for _ in M.names]
    if stage==6:
        vals[M.names.index('k3v1')]=fmpq(63)
        j=M.names.index('k4v3');ones=list(vals);ones[j]=1
        roots=[]
        for f in M.eqs:
            assert f.degrees()[j]<=1
            f0=value(f,vals);coef=value(f,ones)-f0
            if coef:roots.append(-f0/coef)
            else:assert not f0
        assert roots and len(set(map(str,roots)))==1
        vals[j]=roots[0]
    assert not any(value(f,vals) for f in M.eqs)
    S=system(stage);X=zero_unknowns(S)
    for i,f in enumerate(M.X):X[i]=sp.Rational(str(value(f,vals)))
    fields=S.fields(X);res=S.residual(X,fields)
    assert not any(res),[(S.rows[i],str(v)) for i,v in enumerate(res) if v][:5]
    # Independent original-series normalized strain, without using (1).
    R=S.R
    kappa=R.mul(fields['dC']-fields['D'],R.inverse(fields['C']))
    checks=0
    for i,jj in ((0,1),(0,2)):
        corr=R.mul(kappa,R.mul(fields['u'][i],fields['gp'][jj])+R.mul(fields['u'][jj],fields['gp'][i]))
        H=R.d(fields['u'][i],jj)+R.d(fields['u'][jj],i)-corr
        for n in range(stage-1):
            assert H[R.idx[(n,0,0)]]==0,(i,jj,n,H[R.idx[(n,0,0)]])
            checks+=1
    targets={k:str(value(f,vals)) for k,f in M.targets().items()}
    assert targets==dict(vyxx='-120',vzxx='6'),targets
    # Independently construct the degree-two jet of 1/a as a function of p.
    # Since p_x(0)=1, d_x kappa(0)=kappa_p(0).
    k0=kappa[0];kp=R.d(kappa,0)[0]
    ainv=R.zero();ainv[0]=1
    ainv-=k0*fields['p']
    ainv+=(k0*k0-kp)*R.mul(fields['p'],fields['p'])/2
    v=[R.mul(ainv,u) for u in fields['u']]
    actual=[sp.simplify(2*v[j][R.idx[(2,0,0)]]) for j in (1,2)]
    assert actual==[-120,6],actual
    W=value(M.W(),vals);assert W==24
    terms=[]
    for i,v in enumerate(X):
        if not v:continue
        kind,lev,comp,mi=S.cols[i]
        terms.append(dict(name=kind,level=lev,component=comp,
                          monomial=S.R.mons[mi] if kind in ('p','B') else mi,value=str(v)))
    data=dict(stage=stage,pars=M.pars,free_assignment={n:str(v) for n,v in zip(M.names,vals)},
              original_rows=len(res),original_rows_all_zero=True,line_strain_coefficients=checks,
              normalized_witness_second_derivative=targets,W=str(W),terms=terms,
              scope='Exact rational finite jet; not a field or formal germ.')
    (OUT/f'Bbasic_Q_L{stage}_counterexample.json').write_text(json.dumps(data,indent=2)+'\n')
    print('EXACT_Q_COUNTEREXAMPLE_PASS',json.dumps({k:v for k,v in data.items() if k!='terms'}),flush=True)

if __name__=='__main__':main()
