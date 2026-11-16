"""Exact pressure dG-line test with rationally reconstructed low data."""
import json
from pathlib import Path
import sys
import sympy as sp
from flint import fmpq
from line_model import WLineModel
from audit_controls_base import system,zero_unknowns

stage=int(sys.argv[sys.argv.index('--stage')+1]) if '--stage' in sys.argv else 12
M=WLineModel(stage,['1','2','1','1','2','1','3'],0,())
M.line_step(3)
fixed={'k3v0':fmpq(0),'k3v1':fmpq(225,4),'k3v4':fmpq(0),'k3v5':fmpq(178,11)}
for name,q in fixed.items():
    assert name in M.names,(name,M.names)
    M.eqs.append(M.ctx.gen(M.names.index(name))-q)
M.eliminate(3);M.compact()
print('LOW_FIXED_EQS',list(map(str,M.eqs)),flush=True)
for lev in range(4,stage+1):
    M.line_step(lev)
    if any(f.is_constant() and f for f in M.eqs):print('CONSTANT_OBSTRUCTION',lev,flush=True);break
M.export(Path(f'swarm/X36/runs/RQ_specialized_L{lev}'),True)
print('REMAINING_EQUATIONS',list(map(str,M.eqs)),flush=True)
print('FREE_COORDINATES',M.names,flush=True)
if '--audit' in sys.argv:
    assert not M.eqs and lev==stage
    S=system(stage);X=zero_unknowns(S);zero=(0,)*len(M.names)
    for i,f in enumerate(M.X):X[i]=sp.Rational(str(f.to_dict().get(zero,0)))
    fields=S.fields(X);res=S.residual(X,fields)
    assert not any(res),[(S.rows[i],str(v)) for i,v in enumerate(res) if v][:5]
    R=S.R;G=S.adv(fields['B'],fields['F']);checks=0
    reliable=R.deg<=stage-2
    g_bad=[(R.mons[i],str(q)) for i,q in enumerate(G) if reliable[i] and q]
    wedge=S.cross(S.grad(fields['F']),fields['gp'])
    wedge_bad=[(j,R.mons[i],str(q)) for j,f in enumerate(wedge) for i,q in enumerate(f) if reliable[i] and q]
    # Recover the candidate profile F=f(p) triangularly from the pure-x
    # coefficients, using p_x(0)=1. Test all bulk coefficients afterwards.
    rest=fields['F'].copy();power=R.zero();power[0]=1;profile=[]
    for n in range(stage):
        coefficient=rest[R.idx[(n,0,0)]];profile.append(str(coefficient))
        rest-=coefficient*power
        power=R.mul(power,fields['p'])
    profile_bad=[(R.mons[i],str(q)) for i,q in enumerate(rest) if R.deg[i]<=stage-1 and q]
    for j in (1,2):
        dG=R.d(G,j)
        for n in range(stage-2):
            assert dG[R.idx[(n,0,0)]]==0,(j,n,dG[R.idx[(n,0,0)]])
            checks+=1
    k0=(fields['dC'][0]-fields['D'][0])/fields['C'][0]
    raw=R.d(fields['u'][0],1)[0]+R.d(fields['u'][1],0)[0]
    normalized_t=(raw-k0*(fields['u'][0][0]*fields['gp'][1][0]+fields['u'][1][0]*fields['gp'][0][0]))/2
    assert normalized_t==3
    terms=[]
    for i,v in enumerate(X):
        if not v:continue
        kind,l,comp,mi=S.cols[i]
        terms.append(dict(name=kind,level=l,component=comp,monomial=R.mons[mi] if kind in ('p','B') else mi,value=str(v)))
    data=dict(stage=stage,full_final=True,pars=M.pars,low_fixed={k:str(v) for k,v in fixed.items()},
              remaining_free_values='all zero',original_rows=len(res),original_rows_all_zero=True,
              line_dG_coefficients=checks,normalized_strain=str(normalized_t),
              cylinder_cone=str(M.targets()['cylinder_cone']),terms=terms,
              G_valid_through_degree=stage-2,G_nonzero_valid_coefficients=len(g_bad),G_first_nonzero=g_bad[:5],
              dF_cross_dp_nonzero_valid_coefficients=len(wedge_bad),
              candidate_F_profile=profile,F_profile_valid_through_degree=stage-1,
              F_profile_nonzero_residual_coefficients=len(profile_bad),F_profile_first_nonzero=profile_bad[:5],
              scope='Exact rational finite jet; no formal or analytic field asserted.')
    Path(f'swarm/X36/runs/RQ_L{stage}_counterexample.json').write_text(json.dumps(data,indent=2)+'\n')
    print('R_EXACT_Q_COUNTEREXAMPLE_PASS',json.dumps({k:v for k,v in data.items() if k!='terms'}),flush=True)
