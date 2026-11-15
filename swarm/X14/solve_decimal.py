"""100-digit underdetermined Newton pilot for local tower zeros.
Uses an accurately evaluated Jacobian and row/column-scaled minimum-norm steps.
Residual floors are numerical claims, never an exact solution certificate.
"""
import sys,time,json,os
sys.path.insert(0,"swarm/X1")
from decimal import Decimal, getcontext
import numpy as np
import mpmath as mp
from exact_tower import Tower
from decimal_tower import DecimalTower
from operator_jacobian import operator_jacobian,differential_orders
from decimal_linear import solve as linear_solve

N,K,planar,seed,steps=map(int,sys.argv[1:6]); planar=bool(planar);digits=int(os.environ.get('X1_DIGITS','100'))
infl=os.environ.get('X1_INFL','0')=='1'
mp.mp.dps=digits;getcontext().prec=digits
tw=DecimalTower(N,K,planar,infl,digits=digits); mod=Tower(N,K,65537,planar,infl)
jac_tw=tw
if os.environ.get('X1_ARB_JAC','0')=='1':
    from arb_tower import ArbTower
    jac_tw=ArbTower(N,K,planar,infl,digits=digits+30)
xf=np.full(tw.nfull,Decimal(0),dtype=object)
source=sys.argv[6] if len(sys.argv)>6 else ''
if source.endswith('.npz'):
    dd=np.load(source); old=Tower(int(dd['N']),int(dd['K']),0,bool(dd['planar']))
    for nm,sl in old.sl.items():
        if nm in tw.sl:
            ns=tw.sl[nm];L=min(sl.stop-sl.start,ns.stop-ns.start)
            xf[ns.start:ns.start+L]=[Decimal(str(v)) for v in dd['xf'][sl.start:sl.start+L]]
elif source.endswith('.json'):
    dd=json.load(open(source));old=Tower(dd['N'],dd['K'],0,dd['planar'],dd.get('infl',False))
    for nm,sl in old.sl.items():
        if nm in tw.sl:
            ns=tw.sl[nm];L=min(sl.stop-sl.start,ns.stop-ns.start)
            xf[ns.start:ns.start+L]=[Decimal(v) for v in dd['xf'][sl.start:sl.start+L]]
else:
    rng=np.random.default_rng(seed)
    for nm,sz in tw.lay:
        sl=tw.sl[nm]
        for j in range(sz):xf[sl.start+j]=Decimal(int(rng.integers(-3,4)))/Decimal(10)**(j+1 if sz==K+1 else 1)
    xf[~tw.free]=Decimal(0);xf[tw.sl['sig'].start]=Decimal(1);xf[tw.sl['sig'].start+1]=Decimal(1)
    xf[tw.sl['kap'].start]=Decimal(1);xf[tw.sl['j1'].start]=Decimal(1);xf[tw.sl['P1'].start]=Decimal(1)
    if infl:xf[tw.sl['sig'].start+1]=Decimal(0);xf[tw.sl['sig'].start+2]=Decimal(1)
norm_slots={('sig2' if infl else 'sig1'):tw.sl['sig'].start+(2 if infl else 1),'kap0':tw.sl['kap'].start,'j1':tw.sl['j1'].start,'P1':tw.sl['P1'].start}
gauge_fixed=set()
if os.environ.get('X1_ORDER4_GAUGE','0')=='1':
    assert planar and N>=4
    sig=xf[tw.sl['sig']].copy();g0=tw.sl['g4'].start;l4=tw.sl['lam4'].start
    phase=-xf[g0]/sig[0];dilation=xf[l4]
    shifted=np.full(K+1,Decimal(0),dtype=object);shifted[1:]=sig[:-1]
    xf[tw.sl['g4']]+=phase*sig+dilation*shifted;xf[g0]=Decimal(0);xf[l4]=Decimal(0)
    if N>=5:
        xf[tw.sl['c5'].start+1]-=dilation
        xf[tw.sl['j5'].start]+=dilation*xf[tw.sl['j1'].start]
    gauge_fixed={g0,l4}
    print('ORDER4 LOCAL GAUGE g4(0)=lam4=0',flush=True)
if os.environ.get("X14_ALL_GAUGES","0")=="1":
    from order2_gauge import normalize_order2
    from radial_gauge import transform
    xf,_=normalize_order2(tw,xf)
    aa=-xf[tw.sl["j3"].start]/(4*xf[tw.sl["j1"].start])
    xf=transform(tw,xf,aa);xf[tw.sl["j3"].start]=Decimal(0)
    gauge_fixed={tw.sl[nm].start for nm in ("g2","g4","lam2","lam4","j3")}
    print("FIVE LOCAL GAUGES g2(0)=g4(0)=lam2=lam4=j3=0",flush=True)
if os.environ.get('X14_SCALE_NORMALIZE','0')=='1':
    assert planar and not infl
    from scale_normalization import scale
    old=xf[norm_slots['sig1']]
    sign=Decimal(1) if old>0 else Decimal(-1)
    xf=scale(tw,xf,sign/old)
    xf[norm_slots['sig1']]=sign
    gauge_fixed.add(norm_slots['sig1'])
    print('LOCAL SIMILARITY NORMALIZATION sig1',sign,flush=True)
fixed={norm_slots[nm] for nm in os.environ.get('X1_FIX',('sig2' if infl else 'sig1')+',kap0,j1,P1').split(',') if nm}|gauge_fixed
guard=Decimal(os.environ.get('X1_GUARD','0'))
_,Jm=mod.jacobian(mod.random(seed));live=set(mod.ifree[np.any(Jm,axis=0)])
linear_rows=np.any(Jm,axis=1)
idx=np.array([i for i in tw.ifree if i not in fixed and i in live]); D=np.full((tw.nfull,len(idx)),Decimal(0),dtype=object);D[idx,np.arange(len(idx))]=Decimal(1)
if 'X1_FREE_MIN' in os.environ:
    mindeg=int(os.environ['X1_FREE_MIN'])
    allowed={tw.sl[nm].start+j for nm,sz in tw.lay if sz==K+1 for j in range(mindeg,K+1)}
    idx=np.array([i for i in idx if i in allowed])
    D=np.full((tw.nfull,len(idx)),Decimal(0),dtype=object);D[idx,np.arange(len(idx))]=Decimal(1)
lookup={int(c):j for j,c in enumerate(tw.ifree)}
opcols=[lookup[int(i)] for i in idx]
# Re-evaluate structural search rows after restricting the free coordinates.
# Frozen point constraints must still pass the full residual convergence test,
# but their identically zero restricted derivative should not force a rank-
# deficient particular step when a full-row minimum-norm step is available.
linear_rows=np.any(Jm[:,opcols],axis=1)
start=time.monotonic(); rs=None
reuse=int(os.environ.get('X1_REUSE','0')); last_j=-100000; refresh=True; cached_j=None
projection_enabled=N==5 and os.environ.get('X1_ORDER4_PROJECT','0')=='1'
s4_correct=os.environ.get('X14_S4_CORRECT','0')=='1'
assert not (s4_correct and projection_enabled),'test these search changes separately'
s4_rows=np.array([i for i,label in enumerate(mod.labels) if label[0] in ('phi3','phi4','phi5')])
chord_after=Decimal(os.environ.get('X1_CHORD_AFTER','1e-20' if projection_enabled else '0'))
target=Decimal(os.environ.get('X1_TARGET','1e-65'))
out=f'swarm/X14/runs/decimal_N{N}_K{K}_pl{int(planar)}_s{seed}'+('_infl' if infl else '')+'.json'

def norm(r):return sum(v*v for v in r).sqrt()
def save(status,r):
    with open(out,'w') as f:json.dump(dict(N=N,K=K,planar=planar,infl=infl,digits=digits,seed=seed,status=status,rawmax=str(max(abs(v) for v in r)),xf=[str(v) for v in xf]),f,indent=2)
def values(x):
    if projection_enabled and rs is not None:
        assert planar and not infl and os.environ.get('X1_ORDER4_GAUGE','0')=='1' and reuse==1
        from order4_projection import project_order4
        return project_order4(jac_tw,x,rs,digits)
    if jac_tw is not tw and os.environ.get('X1_ARB_VALUES','0')=='1':
        rr,_=jac_tw.residual(x)
        return np.array([Decimal(v.mid().str(digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v)) for v in rr],dtype=object)
    return tw.residual(x)[0]

for it in range(steps+1):
    t=time.monotonic()
    stop_file=os.environ.get('X1_STOP_FILE','')
    if stop_file and os.path.exists(stop_file):
        stopped=values(xf);save('stopped_at_checkpoint',stopped)
        print('STOPPED AT CHECKPOINT',out,flush=True);break
    if it and jac_tw is not tw and os.environ.get('X1_ARB_VALUES','0')=='1':
        precheck=values(xf)
        if max(abs(v) for v in precheck)<target:
            confirmed,_=tw.residual(xf)
            print('DECIMAL RECHECK BEFORE JACOBIAN rawmax',f'{max(abs(v) for v in confirmed):.8E}',flush=True)
            if max(abs(v) for v in confirmed)<target:
                save('converged',confirmed);print('CONVERGED',out,flush=True);break
    fresh=refresh or not reuse or it-last_j>=reuse
    if not fresh:
        r=values(xf);J=cached_j
    elif not infl and os.environ.get('X1_OPERATOR','1')=='1':
        r,J=operator_jacobian(jac_tw,xf,include_constants='X1_FREE_MIN' not in os.environ,orders=differential_orders(jac_tw));J=J[:,opcols]
    elif infl and N==4 and os.environ.get('X1_INFL_OPERATOR','0')=='1':
        from inflection_jacobian import inflection_jacobian
        r,J=inflection_jacobian(jac_tw,xf,int(os.environ.get('X1_JAC_CHUNK','64')));J=J[:,opcols]
    elif 'X1_JAC_CHUNK' in os.environ:
        blocks=[];chunk=int(os.environ['X1_JAC_CHUNK'])
        for offset in range(0,D.shape[1],chunk):
            r,block=jac_tw.residual(xf,D[:,offset:offset+chunk]);blocks.append(block)
        J=np.concatenate(blocks,axis=1)
    else:
        r,J=jac_tw.residual(xf,D)
    if fresh and jac_tw is not tw:
        r=np.array([Decimal(v.mid().str(digits+5,radius=False,more=True)) for v in r],dtype=object)
        J=np.array([[Decimal(v.mid().str(digits+5,radius=False,more=True)) if hasattr(v,'mid') else Decimal(str(v)) for v in row] for row in J],dtype=object)
    # Decimal arithmetic throughout, including zeros that originated in unused tangent blocks.
    J=np.array([[tw.r.scalar(v) for v in row] for row in J],dtype=object)
    if fresh:cached_j=J;last_j=it;refresh=False
    if rs is None:
        Jscale=J
        if os.environ.get('X1_LSQ','0')=='1':
            cs0=np.array([max(Decimal(1),abs(xf[i])) for i in idx],dtype=object)
            Jscale=J*cs0[None,:]
        rs=np.array([Decimal(1)/max(Decimal(1),abs(v),max(abs(a) for a in row)) for v,row in zip(r,Jscale)],dtype=object)
    nr=norm(r*rs);raw=max(abs(v) for v in r)
    print('ITER',it,'scaled',f'{nr:.8E}','rawmax',f'{raw:.8E}','fresh_jac',fresh,'eval_seconds',round(time.monotonic()-t,2),'elapsed',round(time.monotonic()-start,2),flush=True)
    if any(i not in fixed for i in norm_slots.values()):
        print('UNITS',{name:f'{xf[i]:.8E}' for name,i in norm_slots.items()},flush=True)
    save('running',r)
    if raw<target:
        if jac_tw is not tw:
            r,_=tw.residual(xf);raw=max(abs(v) for v in r);nr=norm(r*rs)
            print('DECIMAL RECHECK rawmax',f'{raw:.8E}',flush=True)
        if raw<target:save('converged',r);print('CONVERGED',out,flush=True);break
    if it==steps:save('iteration_limit',r);break
    if projection_enabled and chord_after>0 and raw<chord_after:
        projection_enabled=False;reuse=int(os.environ.get('X1_CHORD_REUSE','32'))
        print('NEAR ROOT: disable affine projection and reuse Jacobian',reuse,flush=True)
    sc=np.array([max(Decimal(1),abs(xf[i])) for i in idx],dtype=object)
    if os.environ.get('X1_COL_EQUIL','0')=='1':
        norms=np.array([max(abs(v) for v in col) for col in (J*rs[:,None]).T],dtype=object)
        sc=np.array([Decimal(1)/v if v>Decimal('1e-60') else old for v,old in zip(norms,sc)],dtype=object)
        print('JACOBIAN COLUMN SCALES',f'{min(sc):.3E}',f'{max(sc):.3E}',flush=True)
    A=J*sc[None,:]
    row=rs if os.environ.get('X1_LSQ','0')=='1' else np.array([Decimal(1)/max(max(abs(v) for v in vrow),Decimal('1e-90')) for vrow in A],dtype=object)
    A=(A*row[:,None])[linear_rows];b=(r*row)[linear_rows]
    diagnostic={};threshold=Decimal(os.environ['X1_RANK_TOL']) if 'X1_RANK_TOL' in os.environ else None
    zz,linrank,pivcols=linear_solve(A,-b,return_pivots=True,threshold=threshold,diagnostics=diagnostic)
    print('PIVOT EXPONENTS',diagnostic['pivot_exponents'],flush=True)
    if projection_enabled and os.environ.get('X1_ORDER4_REDUCED','0')=='1':
        from order4_projection import columns as order4_columns
        from separable_step import separable_step
        affine=set(int(i) for i in order4_columns(tw))
        zz,separable_info=separable_step(A,b,[j for j,i in enumerate(idx) if int(i) in affine],digits)
        print('SEPARABLE LOWER-DATA STEP',separable_info,flush=True)
    elif os.environ.get('X1_LSQ','0')=='1' and linrank==len(b) and os.environ.get('X1_MIN_NORM','1')=='1':
        from flint import arb,arb_mat,ctx as actx
        actx.dps=digits+30
        aq=arb_mat([[arb(str(v)) for v in row] for row in A]);at=aq.transpose()
        qq=at*(aq*at).solve(arb_mat([[arb(str(-v))] for v in b]))
        zz=np.array([Decimal(qq[i,0].mid().str(digits+5,radius=False,more=True)) for i in range(len(sc))],dtype=object)
        print('FULL ROW MINIMUM NORM STEP',flush=True)
    elif os.environ.get('X1_LSQ','0')=='1' and linrank<len(b):
        # mpmath's Householder implementation can fail on an exact zero
        # diagonal despite independent columns. Arb verifies the Gram solve;
        # the explicit pivot cutoff prevents squaring near-roundoff modes.
        from flint import arb,arb_mat,ctx as actx
        actx.dps=digits+30
        aq=arb_mat([[arb(str(row[j])) for j in pivcols] for row in A])
        at=aq.transpose();qq=(at*aq).solve(at*arb_mat([[arb(str(-v))] for v in b]))
        zz=np.full(len(sc),Decimal(0),dtype=object)
        zz[pivcols]=[Decimal(qq[i,0].mid().str(digits+5,radius=False,more=True)) for i in range(linrank)]
    dx=zz*sc
    bn=norm(b);linres=norm(A@zz+b)/bn if bn else Decimal(0)
    print('LINEAR rank',linrank,'rows',len(b),'full_rows',len(r),'relative residual',f'{linres:.5E}',flush=True)
    if s4_correct:
        from s4_correction import right_inverse,correct
        B4=right_inverse(J,sc,rs,s4_rows,digits)
        target4=max(Decimal('1e-120'),min(nr*nr,nr/100))
    accepted=False
    trust=Decimal(os.environ.get('X1_TRUST','0'))
    trust_values=zz
    if projection_enabled and os.environ.get('X1_ORDER4_REDUCED','0')=='1':
        trust_values=[zz[j] for j,i in enumerate(idx) if int(i) not in affine]
    alpha0=min(Decimal(1),trust/max(abs(v) for v in trust_values)) if trust and any(trust_values) else Decimal(1)
    for ls in range(16):
        alpha=alpha0/(Decimal(2)**ls);trial=xf.copy();trial[idx]=xf[idx]+alpha*dx
        if guard and any(abs(trial[i])<guard for i in norm_slots.values()):continue
        rt=values(trial)
        if s4_correct:
            guard_ok=lambda z: not guard or all(abs(z[i])>=guard for i in norm_slots.values())
            trial,rt,repair_info=correct(trial,rt,idx,B4,s4_rows,rs,values,target4,guard_ok,
                int(os.environ.get('X14_S4_STEPS','6')))
            print('S4 CORRECTION',repair_info,flush=True)
        nt=norm(rt*rs)
        if nt<nr:
            xf=trial;accepted=True;print('STEP alpha',str(alpha),'scaled',f'{nt:.8E}','dxmax',f'{max(abs(v) for v in dx):.3E}',flush=True);break
    if not accepted:
        if not fresh:
            print('REFRESH AFTER NO DESCENT',flush=True);refresh=True;continue
        print('NO DESCENT',flush=True);save('no_descent',r);break
print('DONE elapsed',round(time.monotonic()-start,2),flush=True)
