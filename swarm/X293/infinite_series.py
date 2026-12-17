exec(open('swarm/X293/infinite.py').read().split("wt=dict")[0])
V='a b s u v K'.split()
Z=sp.symbols(' '.join(V))
Y,H=sp.symbols('Y H')
env={}
F=[sp.expand(expr(q,f.subs(dict(y=0,c=0,m=0)))) for f in [*(F[j] for j in V),F['R']]]
zero=dict.fromkeys(Z,0)
J=sp.Matrix(F).jacobian(Z).subs(zero)
print('J',J)
M=J[:-1,:]
print('ev',M.eigenvals())
A,B,C,W,L=sp.symbols('A B C W L')
s=open('swarm/X293/edge.py').read().split('vals=[')[1].split('    data=')[0]
s="vals=["+s.split('    free=')[0]+"""    free={1:[([1,0,0,0,0,0],L)],4:[([0,1,0,0,0,0],B)],6:[([0,0,0,1,0,0],A),([0,0,0,0,1,0],C)],7:[([0,0,1,0,0,0],W)],10:[([0,0,0,0,0,1],0)]}.get(i,[])
    data="""+open('swarm/X293/edge.py').read().split('    data=')[1]
s=s.replace("sp.eye(7)","sp.eye(6)").replace("free={1:[([1,0,0,0,0,0],L)]","free={1:[([1,0,0,0,0,0],0)]")
exec(s)
