"""Track the four relative sizes |x|^2, |ax|, z and rho^4 at T dominance."""
from tgraded import *
def check(N=6):
 q=Graded('v')
 g=q.g
 x,a,u,z,L,P,M=[g[k] for k in 'x a u z K H Pi'.split()]
 F={'u':4*u*u-7*u*a+8*a*a,'a':2*u*a-3*a*a,'K':-2*a*L,'H':(2*u-4*a)*P+2*a*z+u*L/2,'z':-(2*u+a)*z}
 Q4=480*u**4-1680*u**3*a+3548*u*u*a*a-3529*u*a**3+1688*a**4
 f=-5*L/2-13*P/2-5*z+M*Q4
 h=[]
 for i in range(N+1):
    h.append(f);f=q.D(f,F)
 for case in [dict(a=0,u=1),dict(a=1,K=0)]:
    cols=[j for j in ['K','H','z','Pi'] if j not in case]
    G=sp.Matrix([[expr(q,f.derivative(q.idx[j]).subs(case)) for j in cols] for f in h])
    if 'u' in case:print('a=0',G[:5,:],G.rank(),G.nullspace(),flush=True)
    else:
        print('a!=0',G[:2,:],flush=True)
        D=[G[[0,1,i],:].det() for i in range(2,N+1)]
        print('gcd',sp.factor(sp.gcd_list(D)),flush=True)
        from itertools import combinations
        allminors=[G[list(inds),:].det() for inds in combinations(range(N+1),3)]
        print('all gcd',sp.factor(sp.gcd_list(allminors)),flush=True)
if __name__=='__main__':check()
