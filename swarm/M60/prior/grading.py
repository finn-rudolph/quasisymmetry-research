import sys
sys.path.insert(0,'swarm/M46')
import m46lib, sympy
core = m46lib.load_core('stage10')
rows=[]
for f in core:
    mons=[tuple(e)+tuple(a) for e,v in f.items() for a in v]
    b=mons[0]
    for m in mons[1:]:
        rows.append([x-y for x,y in zip(m,b)])
M=sympy.Matrix(rows)
print('vars', m46lib.X+m46lib.PARS, 'rank of difference matrix', M.rank(), 'of', M.shape[1])
print('nullspace', M.nullspace())
# stage 9 only
rows=[]
for f in core[:5]:
    mons=[tuple(e)+tuple(a) for e,v in f.items() for a in v]
    b=mons[0]
    for m in mons[1:]:
        rows.append([x-y for x,y in zip(m,b)])
M=sympy.Matrix(rows); print('stage9 rank', M.rank(), M.nullspace())
