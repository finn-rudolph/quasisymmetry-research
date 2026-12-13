"""H2 at d=-3/4. Restriction along u=v, c=0."""
from h2odd import *
def solve():
 q=Odd();q.build(9,True)
 g=q.g
 v,a,b,s,c,L,Y,K,I,B,J,n=[g[j] for j in 'v a b s c m y K I2 b11 J n'.split()]
 mp=dict(c=q.zero,u=v)
 ff={nm:q.map(f,**mp) for nm,f in q.field.items()}
 Q=q.map(q.R,**mp)
 assert ff['v']==ff['u']
 mp2=dict(b=a+2*v)
 N=q.map(q.D(b-a-2*v,ff),**mp2)
 print('s',N,flush=True)
 assert N.derivative(q.idx['s'])==1
 mp2['s']=s-N
 F={nm:q.map(f,**mp2) for nm,f in ff.items()}
 rem=q.map(q.D(N,ff),**mp2)
 env={}
 print('F', {nm:h for nm,h in F.items() if nm in ['a','v','m','y']},flush=True)
 print('Ds',rem,flush=True)
 q0=q.map(Q,**mp2)
 D=1+4*v
 L1=rem.derivative(q.idx['a'])
 L0=rem.subs({'a':0})
 assert L1==fmpq(-9,2)*D
 def sub(f):
    deg=int(f.degrees()[q.idx['a']]);num=2*L0/9
    return q.red(sum((q.map(h//(a**e),a=q.zero)*num**e*D**(deg-e) for e,h in q.parts(f,dict(a=1)).items()),q.zero))
 print('Drem',sub(q.D(rem,F)),flush=True)
 Q1=sub(q0);print('Q',Q1,flush=True)
 W=-4*Q1.subs(dict(K=0))/3
 print('D(W+K*D^2)',sub(q.D(Q1,F)),flush=True)
if __name__=='__main__':solve()
