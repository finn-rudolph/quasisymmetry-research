"""Independent mpmath chart residual; optional stage10 iterative refinement.
This audits a saved finite jet, not existence of an analytic solution.
"""
from unit_chart import *
from chart_seed import Algebra
import mpmath as mp

def residual_mp(S,y,T):
    A=S.A;o=S.off;X=[]
    for k in range(3):
        x=T.zeros();x[S.xfree[k]]=y[o[k]:o[k+1]];X.append(x)
    if S.fix_Xe is not None:X[2][S.ie]=T.num(str(S.fix_Xe))
    be=T.zeros();be[S.bfree]=y[o[3]:o[4]]
    C=T.zeros();C[S.cfree]=y[o[4]:o[5]]
    if S.fix_C is not None:C[0]=T.num(str(S.fix_C))
    dd=T.zeros();dd[S.pfree]=y[o[5]:o[6]]
    xp,xb,xs=[[T.d(X[k],i) for k in range(3)] for i in range(3)]
    delta=T.dot(xp,T.cross(xb,xs));mu=T.inv(T.mul(be,delta))
    nu=T.mul(T.mul(be,T.mul(C,delta)-T.dot(xb,xs)),T.inv(T.dot(xs,xs)))
    B=[T.mul(be,xb[k])+T.mul(nu,xs[k]) for k in range(3)]
    ai=[T.dot(B,xq) for xq in [xp,xb,xs]]
    R1=T.dot(B,B)-T.c(1)-T.var(1);R2=mu-T.c(1)
    Rpb=T.d(ai[1],0)-T.d(ai[0],1)+T.inv(be)+T.mul(T.mul(delta,dd),nu)
    Rps=T.d(ai[2],0)-T.d(ai[0],2)-T.mul(T.mul(delta,dd),be)
    Rbs=T.d(ai[2],1)-T.d(ai[1],2)
    rows=[R1[:S.n1],R2[:S.n1],Rpb[:S.n2],Rps[:S.n2],Rbs[:S.n2]]
    if S.fix_es is not None:
        cr=T.cross(xb,xs);iv=T.inv(delta)
        ee=T.mul(T.dot(cr,cr),T.mul(iv,iv))
        rows.append([T.d(ee,2)[0]-T.num(str(S.fix_es))])
    return np.concatenate(rows)

p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('tag')
p.add_argument('--dps',type=int,default=60);p.add_argument('--refine',type=int,default=0)
p.add_argument('--rho',type=float,default=.3)
p.add_argument('--E-face',type=float,help='signed beta0*beta_p target, unit-u gauge only')
a=p.parse_args();mp.mp.dps=a.dps
if a.source.endswith('.npy'):ss=[format(v,'.17e') for v in load_vec(a.source)]
else:ss=Path(a.source).read_text().split()
y=np.array([mp.mpf(v) for v in ss],dtype=object)
S=unit_mk(11,a.rho) if len(y)==1096 else mk(11,a.rho,free=True);S.chunk=64
T=Algebra(S.A,a.dps)
if a.E_face is not None and S.fix_es is not None:
    raise ValueError('--E-face requires unit-u coefficients')
St=Stage(S) if a.E_face is None else InvariantFace(S,a.E_face)
Bk=Blocks(St);base_dim=8-int(a.E_face is not None)
ranks=dict(lo=(197 if S.fix_es is None else 198)+int(a.E_face is not None),m10=572,f=233)
norm=lambda z:mp.sqrt(sum(v*v for v in z))
start=time.time();initial=y.copy();history=[]
for it in range(a.refine+1):
    raw=residual_mp(S,y,T)
    face_error=None
    if a.E_face is not None:
        be=T.zeros();be[S.bfree]=y[S.off[3]:S.off[4]]
        face_error=be[0]*T.d(be,0)[0]-mp.mpf(str(a.E_face))
        raw=np.r_[raw,face_error]
    F=raw[St.keep];c=F[St.lv<11]
    D=structure(Bk,np.array(y,float),base_dim=base_dim,ranks=ranks)
    fn=np.array(F[Bk.rnew],float);r=fn-D['Uf']@(D['Uf'].T@fn)
    print('MP',it,'dps',a.dps,'constraint',mp.nstr(norm(c),12),
          'full_stage11',mp.nstr(norm(F[Bk.rnew]),12),'projected_float_fiber',np.linalg.norm(r),
          'elapsed',time.time()-start,flush=True)
    history.append(dict(iteration=it,constraint=mp.nstr(norm(c),a.dps),
                        full_stage11=mp.nstr(norm(F[Bk.rnew]),a.dps),
                        projected_float_fiber=float(np.linalg.norm(r))))
    if face_error is not None:
        history[-1].update(face_error=mp.nstr(face_error,a.dps),
                           chart_constraint=mp.nstr(norm(c[:-1]),a.dps))
    if it==a.refine or norm(c)<mp.mpf('1e-45'):break
    scale=max(abs(v) for v in c)
    clo=np.array(F[Bk.rlo]/scale,float);chi=np.array(F[Bk.rhi]/scale,float)
    VL,UL,SL=D['plo'];Pc,Uc,Sc=D['pc']
    dl=-VL@((UL.T@clo)/SL);rhs=chi+D['JhL']@dl
    dl-=Pc@((Uc.T@(D['U10p'].T@rhs))/Sc)
    dh=-D['V10']@((D['U10'].T@(chi+D['JhL']@dl))/D['S10v'])
    print('CORRECTION',it,'low',mp.nstr(scale*np.linalg.norm(dl),8),
          'high',mp.nstr(scale*np.linalg.norm(dh),8),flush=True)
    for ii,v in zip(Bk.cL,dl):y[ii]+=scale*mp.mpf(float(v))
    for ii,v in zip(Bk.cH,dh):y[ii]+=scale*mp.mpf(float(v))
(OUT/(a.tag+'_mp_coefficients.txt')).write_text('\n'.join(mp.nstr(v,a.dps) for v in y)+'\n')
np.save(OUT/(a.tag+'.npy'),np.array(y,float))
history.append(dict(total_low_shift=mp.nstr(norm((y-initial)[Bk.cL]),a.dps),
                    total_shift=mp.nstr(norm(y-initial),a.dps)))
(OUT/(a.tag+'_mp.json')).write_text(json.dumps(history,indent=2))
print('DONE',flush=True)
