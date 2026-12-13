"""Exceptional W branch x=Y=0 test for a full normal rank."""
from end2 import *
def check():
    q=Lift('u');q.lift()
    g=q.g
    t=g['v'];z=g['z']
    q.rules.append(z*t+z-1)
    mp=dict(x=q.zero,v=t,y=q.zero,a=2*z*(t-1),b=4*z,s=-16*z*z*(t-1)-8*z,K=-832*(t-1)**3*z/3)
    Dt=4*(t-1)
    for k,f in q.FF.items():
        h=q.red(q.map(f,**mp)-Dt*(mp[k].derivative(q.idx['v'])-z*z*mp[k].derivative(q.idx['z'])))
        assert not h,(k,h)
    for f in [q.R0,q.N0]:assert not q.map(f,**mp)
    print('extra branch pass',flush=True)
    q.wt={k:1 for k in q.vars if k!='v'}
    F=q.FF
    mp1={k:u+g[k] if k!='v' else u for k,u in mp.items()}
    FF=dict(v=q.cut(q.map(F['v'],**mp1),1))
    FF['z']=q.cut(q.red(-z*z*FF['v']),1)
    for k in q.wt:
        FF[k]=q.cut(q.map(F[k],**mp1)-q.D(mp[k],FF),1)
        assert not FF[k].subs({k:0 for k in q.wt})
    forms=[]
    for R in [q.R0,q.N0]:
        f=q.cut(q.map(R,**mp1),1)
        for i in range(8):
            forms.append(f)
            f=q.cut(q.D(f,FF),1)
    for a in [0,2,3]:
        env=dict(v=a,z=fmpq(1,a+1))
        M=sp.Matrix([[expr(q,h.derivative(q.idx[k]).subs(env)) for k in q.wt] for h in forms])
        print('rank R,N,all',a,M[:8,:].rank(),M[8:,:].rank(),M.rank(),'ker', [list(u) for u in M.nullspace()],flush=True)
        inds=M.T.rref()[1]
        if len(inds)==6:print('minor',inds,M[inds,:].det(),flush=True)
        if a==2:
            assert M[:6,:].det()==-sp.Rational(320731811953906810880,81)
if __name__=='__main__':check()
