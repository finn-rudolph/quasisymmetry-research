from crit_face import *
from crit_conic import red
def subst(r,h,**kw):
    env=dict(r.g)
    env.update({j:r.ctx.constant(v) if isinstance(v,(int,fmpq)) else v for j,v in kw.items()})
    return r.red(h.compose(*[env[s] for s in r.names]))
def torque(r,F):
    g=r.g
    sub=dict(b11=0,c=g['I2']**2,d=3)
    h=subst(r,angular(r,F),**sub)
    # D m uses c, so substitute after each operation. c only in m derivative? unit.
    q=subst(r,r.D(h),**sub,w=h)
    v=subst(r,r.D(q),**sub,w=h)
    Z=subst(r,F['C'],**sub,w=h,w1=q,w2=v)
    print('sub',len(h),len(q),len(v),len(Z),flush=True)
    for F0 in (Z,subst(r,Z,f=fmpq(-3,2))):
        for i,e in group(r,F0,x=1).items():
            group0=group(r,e,k=1,ki=-1,p=1,T=1,m=-2)
            j=max(group0)
            a=red(coeff(r,group0[j],dict(m=-4,ki=1,k=1,nu=n,ni=1/n,x=1)))
            print(i,j,sy.factor(a),flush=True)
def powers(r,F):
    for key in ('C','M'):
        z={}
        for term in F[key].to_dict():
            e=lambda s:int(term[r.idx[s]])
            b=e('k')-e('ki')-2*e('m')+e('p')+e('T')
            A=tuple(e(i) for i in ('w','w1','w2','x'))
            z[A]=max(z.get(A,-100),b)
        print(key,sorted(z.items()),flush=True)
if __name__=='__main__':
    r,F=load_free()
    powers(r,F)
    torque(r,F)
