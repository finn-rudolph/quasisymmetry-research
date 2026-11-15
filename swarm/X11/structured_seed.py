"""Extend a fixed stage9 seed to stage10 by structured target homotopy.
Uses the low/high separated constraint inverse, unlike full-J branch15.
"""
from unit_chart import *
class OffsetStage(Stage):
    def __init__(self,S):
        super().__init__(S);self.target=np.zeros(len(self.lv))
    def F(self,y):return super().F(y)-self.target
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('tag')
p.add_argument('C0',type=float);p.add_argument('u0',type=float)
p.add_argument('--seconds',type=float,default=600)
p.add_argument('--hold-es',action='store_true',help='hold normalized e_s at its stage9 value')
p.add_argument('--preproject-top',action='store_true',help='eliminate affine level10 unknowns before target homotopy')
p.add_argument('--resume',action='store_true');a=p.parse_args()
So=mk(9,.3,C0=a.C0,Xe0=a.u0);Sfree=mk(11,.3,free=True)
z=rescale(So,load_vec(a.source),Sfree)
S=sfix_chart(11,rho=.3,fix_Xe=.3,fix_C=None,fix_es=1/a.u0**4) if a.hold_es else unit_mk(11,.3)
S.chunk=64
y=similarity(Sfree,z,a.u0,S);St=OffsetStage(S);Bk=Blocks(St)
Bk.ranks=dict(lo=197+int(a.hold_es),m10=572,f=233);Bk.base_dim=8-int(a.hold_es)
F0=St.F(y)
if a.preproject_top:
    rr=np.where(St.lv==10)[0];cc=np.where(S.degy==10)[0]
    uu,ss,vv=np.linalg.svd(St.J(y)[np.ix_(rr,cc)],full_matrices=False)
    rank=int(np.sum(ss>1e-12*ss[0]))
    before=np.linalg.norm(F0[rr]);y[cc]-=vv[:rank].T@((uu[:,:rank].T@F0[rr])/ss[:rank])
    F0=St.F(y)
    print('TOP_PROJECTION',before,'->',np.linalg.norm(F0[rr]),'rank',rank,
          'gap',ss[rank-1]/max(ss[rank],1e-300) if rank<len(ss) else float('inf'),
          'stage9',np.linalg.norm(F0[St.lv<=9]),flush=True)
target=np.zeros_like(F0);target[St.lv==10]=F0[St.lv==10]
print('START',a.tag,'stage9',np.linalg.norm(F0[St.lv<=9]),'stage10',np.linalg.norm(target),flush=True)
tau,dt=0.,.1;t0=time.time();records=[];accepted=0;prior_seconds=0.
if a.resume:
    records=json.loads((OUT/(a.tag+'_homotopy.json')).read_text())
    accepted_records=[r for r in records if r.get('good')]
    previous=accepted_records[-1]
    y=load_vec(OUT/(a.tag+'_partial_coefficients.txt'))
    tau=previous['tau'];dt=min(.2,1.5*previous['dt'])
    accepted=len(accepted_records);prior_seconds=records[-1]['seconds']
    print('RESUME',a.tag,'tau',tau,'dt',dt,flush=True)
for trial in range(len(records),len(records)+90):
    tn=min(1.,tau+dt);St.target=(1-tn)*target
    try:
        yt,nc,D=feasible_optimal(Bk,y,tol=1e-12,its=8)
        good=bool(nc<1e-10 and D['gaps']['cond'][1]>3 and D['gaps']['m10'][1]>4)
        rec=dict(trial=trial,tau=tn,dt=dt,constraint=float(nc),good=good,
                 condition_gap=float(D['gaps']['cond'][1]),s46=float(D['gaps']['cond'][2]),
                 es0=float(S.A.d(S.e_series(S.parts(jnp.asarray(yt))),2)[0]),
                 C0=float(S.unpack(jnp.asarray(yt))[2][0]),
                 seconds=prior_seconds+time.time()-t0,**low_metrics(S,yt))
    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
        good=False;rec=dict(trial=trial,tau=tn,dt=dt,error=str(exc),good=False,seconds=prior_seconds+time.time()-t0)
    records.append(rec);print(json.dumps(rec),flush=True)
    (OUT/(a.tag+'_homotopy.json')).write_text(json.dumps(records,indent=2))
    if good:
        y=yt;tau=tn;accepted+=1;dt=min(.2,dt*1.5)
        np.save(OUT/(a.tag+'_partial.npy'),y)
        np.savetxt(OUT/(a.tag+'_partial_coefficients.txt'),y,fmt='%.17e')
    else:dt/=3
    if tau==1 or dt<1e-6 or time.time()-t0>a.seconds:break
St.target*=0
F=St.F(y);cn=np.linalg.norm(F[St.lv<=10]);print('FINAL',a.tag,'tau',tau,'stage10',cn,'seconds',time.time()-t0,flush=True)
if tau==1 and cn<1e-10:
    np.save(OUT/(a.tag+'_unitN10.npy'),y)
    np.savetxt(OUT/(a.tag+'_unitN10_coefficients.txt'),y,fmt='%.17e')
