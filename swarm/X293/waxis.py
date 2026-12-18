"""Linear test along the pure angular mode through the H2 singularity."""
exec(open("swarm/X293/edge.py").read().split("zero=dict")[0])
B=sp.symbols('B')
sub=dict(zip(Z,[0,-2*B,B,0,0,0,-32*B**2]))
print([sp.factor(f.subs(sub)) for f in F])
J=sp.Matrix(F).jacobian(Z).subs(sub).applyfunc(sp.factor)
print(J)
def rows(n=9):
 m=J[-1:,:]
 M=m
 for i in range(n):
    m=(-3*B*m.diff(B)/2+m*J[:-1,:]).applyfunc(sp.expand)
    M=M.col_join(m)
 return M
M=rows()
for b in (1,2,-1):
 V=M.subs(B,b)[:,[0,2,3,4,5,6]]
 print('at',b,'det',sp.factor(V[:6,:].det()))
 print('ker',V.nullspace())
