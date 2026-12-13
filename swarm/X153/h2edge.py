"""At H2, exceptional y=16. Look for additional invariant branches."""
from h2odd import *
def edge(N=7):
 q=Odd();q.build(9,False)
 y=q.g['y']
 normal=['a','b','s','u','v','y']
 f=lambda h:expr(q,h.subs(dict(K=0)),{'J':sp.I})
 syms=[sp.Symbol(k) for k in normal]
 F=sp.Matrix([f(q.field[t]) for t in normal])
 M=F.jacobian(syms).subs({s:16 if s.name=='y' else 0 for s in syms})
 print('M',M,'spec',M.eigenvects(),flush=True)
 q.N=1
 W=q.matrix(list(q.iterate(N)),16)
 print('Mrows',W[:4,:],flush=True)
 V=W[:,:5]
 print('ker',V.nullspace(),flush=True)
if __name__=='__main__':edge()
