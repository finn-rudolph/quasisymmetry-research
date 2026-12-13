"""Invariant isotropic slice of H2 at d=-3/4."""
from h2odd import *
def curve():
 q=Odd();q.build(6,True)
 g=q.g
 v,a,b,s,c,L,Y,K,I,B=[g[j] for j in 'v a b s c m y K I2 b11'.split()]
 mp=dict(c=q.zero,u=v,I2=q.one,b11=q.zero)
 ff={nm:q.map(f,**mp) for nm,f in q.field.items()}
 Q=q.map(q.R,**mp)
 assert ff['v']==ff['u']
 mp2=dict(b=a+2*v)
 # solve s so b=a+2v is tangent
 N=q.map(q.D(b-a-2*v,ff),**mp2)
 print('s',N,flush=True)
 assert N.derivative(q.idx['s'])==1
 mp2['s']=s-N
 F={nm:q.map(f,**mp2) for nm,f in ff.items()}
 rem=q.map(q.D(N,ff),**mp2)
 env={}
 print('F', {nm:h for nm,h in F.items() if nm in ['a','v','m','y']},flush=True)
 print('Ds',sp.factor(expr(q,rem,env)),flush=True)
 q0=q.map(Q,**mp2)
 print('R',sp.factor(expr(q,q0,env)),flush=True)
 U=q.map(q.D(q0,F),K=K+4*q0/3)
 print('DR',sp.factor(expr(q,U,env)),flush=True)
if __name__=='__main__':curve()
