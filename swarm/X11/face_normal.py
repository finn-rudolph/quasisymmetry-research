"""Audit the unrestricted derivative normal to a fixed-E level set.

Numerical diagnostic only. Both the full eight-dimensional gradient and
small corrected changes in E are recorded; a face minimum is not a full
minimum. All coefficient inputs and outputs belong to X11.
"""
from unit_chart import *

p=argparse.ArgumentParser()
p.add_argument('source');p.add_argument('tag')
p.add_argument('--equilibrate-rows',action='store_true')
p.add_argument('--delta',type=float,default=1e-5)
a=p.parse_args()
from scaled_structure import structure as eq_structure
search._eh_module.structure=functools.partial(eq_structure,row_equilibrate=a.equilibrate_rows)
S=unit_mk(11,.3);St=Stage(S);Bk=Blocks(St)
Bk.ranks=dict(lo=197,m10=572,f=233);Bk.base_dim=8
EH=ExactHessian(Bk)
y=load_vec(a.source)
y,nc,D=feasible_optimal(Bk,y,tol=3e-12,its=12)
g,H,hi=EH(y,D)

def signed_E(v):
    be=S.unpack(v)[1]
    return be[0]*S.A.d(be,0)[0]

dE=np.asarray(jax.grad(signed_E)(jnp.asarray(y)))[Bk.cL]@D['B6']
den=float(dE@dE)
if den<=1e-30:raise ValueError('The E differential is numerically singular')
normal=dE/np.sqrt(den)
tangent=g-(g@normal)*normal
base=unit_metrics(Bk,y,D)
base.update(constraint=float(nc),gradient=float(np.linalg.norm(g)),
            gradient_over_value=float(np.linalg.norm(g)/(.5*D['obj']**2)),
            tangent_gradient=float(np.linalg.norm(tangent)),
            tangent_fraction=float(np.linalg.norm(tangent)/max(np.linalg.norm(g),1e-300)),
            dV_dE=float(g@dE/den),E_differential_norm=float(np.sqrt(den)),
            hessian_eigenvalues=np.linalg.eigvalsh(H).tolist())
print('NORMAL_BASE',json.dumps(base),flush=True)
records=[]
lift=EH.optimal_lift.copy()
for delta in [a.delta,a.delta/4]:
    pair=[]
    for sign in [1,-1]:
        step=sign*delta*dE/den
        yp,cp,Dp=feasible_optimal(Bk,y+lift@step,tol=3e-12,its=12)
        rec=unit_metrics(Bk,yp,Dp)
        rec.update(delta=sign*delta,constraint=float(cp),
                   energy=.5*Dp['obj']**2,guards=search.guards(rec))
        pair.append(rec);records.append(rec)
        print('NORMAL_TRIAL',json.dumps({k:rec[k] for k in
              ['delta','normal_objective','constraint','signed_rank_cross','K4','guards']}),flush=True)
    derivative=(pair[0]['energy']-pair[1]['energy'])/(pair[0]['signed_rank_cross']-pair[1]['signed_rank_cross'])
    print('NORMAL_FD',delta,'dV_dE',derivative,'AD',base['dV_dE'],flush=True)
result=dict(source=a.source,row_equilibrated=a.equilibrate_rows,base=base,trials=records)
(OUT/(a.tag+'.json')).write_text(json.dumps(result,indent=2))
print('DONE',flush=True)
