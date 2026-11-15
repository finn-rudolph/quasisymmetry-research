"""Guarded normalized stage-11 Newton. All mutations are confined to X11/runs.
Read-only imports from X5/M15/X7. F=b=|B|^2 and G=beta in the chart.
"""
import os,sys,time,json,argparse,gc,functools
from pathlib import Path
sys.path.insert(0,'swarm/X5')
sys.path.insert(0,'swarm/X7')
from exact_hessian import *
import exact_hessian as _eh_module
_eh_module.mk=functools.lru_cache(maxsize=8)(_eh_module.mk)
from magnetic import metrics as magnetic_metrics
OUT=Path('swarm/X11/runs')
_original_load_vec=load_vec
def load_vec(path):
    """Allow tracked decimal checkpoints as well as local NumPy caches."""
    return _original_load_vec(path) if str(path).endswith('.npy') else np.loadtxt(path)

_original_feasible=feasible_optimal
def feasible_optimal(Bk,*args,**kwargs):
    kwargs.setdefault('nb',getattr(Bk,'base_dim',8))
    return _original_feasible(Bk,*args,**kwargs)

SOURCES={
'b1':('swarm/M15/runs/nt_b1.npy',.3),
'x5':('swarm/X5/runs/b1.npy',.3),
'A':('swarm/M15/runs/cgn2_Af2.npy',.3),
'B':('swarm/M15/runs/cgn2_Bf.npy',.3),
'C':('swarm/M15/runs/cgn2_Cf.npy',.3),
'b2':('swarm/M15/runs/cgn2_b2f.npy',.3),
'M2':('swarm/M15/runs/cgn2_M2f.npy',.5),
'pin':('swarm/X5/runs/pin_a05.npy',.3),
}

def low_metrics(S,y):
    A=S.A;d=S.parts(jnp.asarray(y));X,beta,C,profD=S.unpack(jnp.asarray(y))
    xq=np.asarray(d['Xq'])[:,:,0].T;inv=np.linalg.inv(xq)
    u=np.linalg.norm(xq[:,2]);gradF=inv[1]
    gradG=np.asarray([float(A.d(beta,i)[0]) for i in range(3)])@inv
    cross=np.linalg.norm(np.cross(gradF,gradG))/u**3
    gf=np.linalg.norm(gradF)/u;gg=np.linalg.norm(gradG)/u**2
    B0=np.asarray(d['B'])[:,0]
    curvature=np.linalg.norm(np.cross(B0,gradF+2*inv[0]))/(u*float(B0@B0))
    return dict(invariant_cross=float(cross),rank_angle=float(cross/(gf*gg)),
                signed_rank_cross=float(beta[0]*A.d(beta,0)[0]/u**2),
                G_normal=float(abs(beta[0])/u),gradF_normal=float(gf),gradG_normal=float(gg),
                pressure_curvature=float(curvature))

def all_metrics(Bk,y,D):
    rec=diagnostics(Bk,y,D);rec.update(low_metrics(Bk.S,y))
    m=magnetic_metrics(y,Bk.S)
    rec.update(K4=float(m['physical'][4]['ratio']),K2=float(m['physical'][2]['ratio']),
               killing_singular_values=m['physical'][4]['sv'],
               s46_relative=float(D['cond_sv'][45]/D['cond_sv'][0]),
               m10_relative=float(D['gaps']['m10'][2]),
               condition_gap=float(D['gaps']['cond'][1]),low_gap=float(D['gaps']['lo'][1]))
    return rec

def guards(rec):
    # Explicit, similarity-invariant physical guards. Numerical conditioning
    # guards depend on the fixed rho chart and are separately identified.
    return dict(rank_cross=rec['invariant_cross']/.003,
                rank_angle=rec['rank_angle']/1e-3,
                G=rec['G_normal']/.05,
                killing=rec['K4']/.001,
                C=abs(rec['C_over_u'])/.02,
                pressure=rec['gradp_margin']/.02,
                strain=rec['strain_mod_flux']/.005,
                low_growth=30/max(rec['normal_growth_low'],1e-30),
                high_growth=40/max(rec['normal_growth'],1e-30),
                conditioning=rec['s46_relative']/1e-11,
                condition_gap=rec['condition_gap']/3,
                m10_gap=rec['gap_m10']/4,
                fiber_gap=rec['gap_fiber']/4)

def save(tag,y,rec,it):
    np.save(OUT/(tag+'.npy'),y)
    np.savetxt(OUT/(tag+'_coefficients.txt'),y,fmt='%.17e')
    if it%10==0:
        np.save(OUT/f'{tag}_{it:04d}.npy',y)
        np.savetxt(OUT/f'{tag}_{it:04d}_coefficients.txt',y,fmt='%.17e')
    (OUT/(tag+'_last.json')).write_text(json.dumps(rec,indent=2))

def run(Bk,EH,y,tag,args):
    tol=getattr(args,'tol',3e-12);accept_tol=getattr(args,'accept_tol',1e-10)
    retract_its=getattr(args,'retract_iterations',6)
    start=time.time();y,nc,D=feasible_optimal(Bk,y,tol=tol,its=retract_its)
    tr=args.tr;trace=(OUT/(tag+'.jsonl')).open('w',buffering=1)
    reason='iteration_limit';last={}
    for it in range(args.its+1):
        gc.collect()
        rec=all_metrics(Bk,y,D);gg=guards(rec)
        rec.update(it=it,obj=float(D['obj']),constraint=float(nc),seconds=time.time()-start,tr=tr,guards=gg)
        save(tag,y,rec,it)
        print(f'{tag} {it}: f={D["obj"]:.9e} c={nc:.2e} E={rec["invariant_cross"]:.5g} G={rec["G_normal"]:.5g} K4={rec["K4"]:.4g} C/u={rec["C_over_u"]:.5g} es/u4={rec["es_over_u4"]:.5g} growth={rec["normal_growth_low"]:.3g}/{rec["normal_growth"]:.3g} s46rel={rec["s46_relative"]:.3e} min_guard={min(gg,key=gg.get)}:{min(gg.values()):.3g} t={rec["seconds"]:.1f}',flush=True)
        if min(gg.values())<1 or nc>accept_tol:
            reason='initial_or_accepted_guard_violation';trace.write(json.dumps(rec)+'\n');break
        budget=getattr(args,'seconds',0)
        if it==args.its or (OUT/(tag+'.stop')).exists() or (budget and time.time()-start>budget):
            reason='iteration_limit' if it==args.its else ('stop_file' if (OUT/(tag+'.stop')).exists() else 'wall_time_limit')
            trace.write(json.dumps(rec)+'\n');break
        g,H,hi=EH(y,D);w=np.linalg.eigvalsh(H)
        rec.update(hessian_eigenvalues=w.tolist(),gradient=float(np.linalg.norm(g)),hessian_seconds=hi['seconds'],
                   unconstrained_newton_norm=float(np.linalg.norm(np.linalg.solve(H,g))) if w[0]>0 else None,
                   gradient_over_value=float(np.linalg.norm(g)/max(.5*D['obj']**2,1e-300)),
                   reduced_jacobian_singular_values=np.linalg.svd(D['Abt'],compute_uv=False).tolist(),
                   multiplier_error=float(hi['multiplier_error']),hessian_asymmetry=float(hi['asymmetry']))
        accepted=False;trials=[]
        for attempt in range(10):
            if (OUT/(tag+'.stop')).exists():break
            polish=getattr(args,'polish_strong',0)
            step=trust_step(g,H,(.8 if polish else 1.)*tr);pred=-(g@step+.5*step@H@step)
            yt=y+EH.optimal_lift@step
            try:
                if getattr(args,'predict_correction',False):
                    ft=Bk.St.F(yt)
                    before=np.hypot(np.linalg.norm(ft[Bk.rlo]),np.linalg.norm(ft[Bk.rhi]))
                    candidate,after=correct_c(Bk,yt,D,its=2,tol=tol)
                    if np.isfinite(after) and after<before:yt=candidate
                yt,nct,Dt=feasible_optimal(Bk,yt,tol=tol,its=retract_its)
                npolish=0
                if polish and nct<accept_tol:
                    for _ in range(getattr(args,'polish_rounds',2)):
                        uu,ss,vv=np.linalg.svd(Dt['Abt'],full_matrices=False)
                        kk=min(polish,len(ss))
                        zz=-vv[:kk].T@((uu[:,:kk].T@Dt['bt'])/ss[:kk])
                        zz*=min(1.,.05*tr/max(np.linalg.norm(zz),1e-300))
                        yp=base_step(Bk,yt,Dt,zz)
                        yp,cp,Dp=feasible_optimal(Bk,yp,tol=tol,its=retract_its)
                        if cp<accept_tol and Dp['obj']<Dt['obj']:
                            yt,nct,Dt=yp,cp,Dp;npolish+=1
                        else:break
                    displacement=yt[Bk.cL]-y[Bk.cL]
                    # Polishing follows the curved stiff-mode valley. Keep the
                    # original Newton prediction; re-evaluating a quadratic on
                    # its second-order bend can reject genuine within-ball descent.
                    within_tr=np.linalg.norm(displacement)<=tr*(1+1e-6)
                else:within_tr=True
                act=.5*(D['obj']**2-Dt['obj']**2);ratio=act/pred if pred>0 else -1.
                # Only compute expensive metrics for otherwise successful trials.
                if nct<accept_tol and act>0 and ratio>.03:
                    rt=all_metrics(Bk,yt,Dt);gt=guards(rt)
                    violations={k:v for k,v in gt.items() if v<1}
                else:violations={}
                okay=nct<accept_tol and act>0 and ratio>.03 and not violations and within_tr
                trials.append(dict(radius=tr,ratio=float(ratio),constraint=float(nct),objective=float(Dt['obj']),guards_violated=violations,
                                   polish_steps=npolish,within_tr=bool(within_tr)))
                print('TRIAL',tag,it,attempt,'radius',tr,'ratio',float(ratio),
                      'constraint',float(nct),'objective',float(Dt['obj']),
                      'guards',violations,'accepted',okay,flush=True)
                if okay:accepted=True;break
            except (np.linalg.LinAlgError,ValueError,FloatingPointError) as exc:
                trials.append(dict(radius=tr,error=str(exc)))
            tr/=2
        if not trials:
            reason='stop_file';trace.write(json.dumps(rec)+'\n');break
        rec.update(accepted=accepted,trials=trials,step=float(np.linalg.norm(step)))
        trace.write(json.dumps(rec)+'\n');last=rec
        print(f'  accepted={accepted} eig={w[0]:+.3e}..{w[-1]:.3e} grad={np.linalg.norm(g):.3e} trials={len(trials)} tr={tr:.3g} last={trials[-1]}',flush=True)
        if not accepted:
            reason='stop_file' if (OUT/(tag+'.stop')).exists() else 'no_accepted_step'
            break
        y,nc,D=yt,nct,Dt
        if ratio>.7 and np.linalg.norm(step)>(.7 if getattr(args,'polish_strong',0) else .8)*tr:tr=min(args.tr_max,2*tr)
        elif ratio<.2:tr/=2
        if tr<1e-7:reason='trust_radius_floor';break
    final=all_metrics(Bk,y,D);final.update(reason=reason,constraint=float(nc),iterations=it,seconds=time.time()-start)
    # Evaluate final Hessian even when the iteration budget ends.
    g,H,hi=EH(y,D);final.update(gradient=float(np.linalg.norm(g)),
        unconstrained_newton_norm=float(np.linalg.norm(np.linalg.solve(H,g))) if np.linalg.eigvalsh(H)[0]>0 else None,
        gradient_over_value=float(np.linalg.norm(g)/max(.5*D['obj']**2,1e-300)),
        hessian_eigenvalues=np.linalg.eigvalsh(H).tolist(),guards=guards(final))
    save(tag,y,final,it);trace.close()
    print('END',tag,json.dumps(final),flush=True)
    return y,final

def main():
    p=argparse.ArgumentParser();p.add_argument('--names',default='b1,x5,A,B,C,b2,M2,pin')
    p.add_argument('--audit',action='store_true');p.add_argument('--its',type=int,default=20)
    p.add_argument('--tr',type=float,default=.03);p.add_argument('--tr-max',type=float,default=.3)
    p.add_argument('--prefix',default='n');p.add_argument('--start');p.add_argument('--rho',type=float,default=.3)
    p.add_argument('--input-stage',type=int,default=11)
    p.add_argument('--input-C0',type=float,default=.7);p.add_argument('--input-u0',type=float,default=1.)
    p.add_argument('--fixed-input',action='store_true')
    p.add_argument('--predict-correction',action='store_true')
    p.add_argument('--tol',type=float,default=3e-12);p.add_argument('--accept-tol',type=float,default=1e-10)
    p.add_argument('--polish-strong',type=int,default=0)
    p.add_argument('--seconds',type=float,default=0)
    args=p.parse_args();S=mk(11,args.rho,free=True);S.chunk=64;Bk=Blocks(NormalizedStage(S));EH=ExactHessian(Bk)
    results=[];t0=time.time()
    for name in args.names.split(','):
        path,rho=SOURCES[name] if args.start is None else (args.start,args.rho)
        z=load_vec(path)
        So=mk(args.input_stage,rho,free=(not args.fixed_input if args.start else len(z)==1097),C0=args.input_C0,Xe0=args.input_u0)
        y=rescale(So,z,S)
        if args.audit:
            y,nc,D=feasible_optimal(Bk,y,tol=3e-12,its=6);rec=all_metrics(Bk,y,D)
            g,H,hi=EH(y,D);rec.update(name=name,source=path,constraint=float(nc),
                    gradient=float(np.linalg.norm(g)),hessian_eigenvalues=np.linalg.eigvalsh(H).tolist(),guards=guards(rec))
            save('audit_'+name,y,rec,0);results.append(rec)
            print('AUDIT',name,json.dumps(rec),flush=True)
            (OUT/'baseline.json').write_text(json.dumps(results,indent=2))
        else:run(Bk,EH,y,args.prefix+'_'+name,args)
    print('ALL_DONE seconds',time.time()-t0,flush=True)
if __name__=='__main__':main()
