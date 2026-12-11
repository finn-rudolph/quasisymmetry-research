"""Find small nonnegative linear certificates. Imported only by the generator."""
from fractions import Fraction
from itertools import combinations
import sympy as sp
from geometry import initial,vector

def hull_proof(mode,extra):
    equations=[list(vector(f)) for f,rel in initial(mode)+extra if rel=='=']
    nr=len(equations)
    aug=[v+[Fraction(i==j) for j in range(nr)] for i,v in enumerate(equations)]
    pivots=[]
    for i in (2,1,0):
        r=len(pivots)
        pivot=next((j for j in range(r,nr) if aug[j][i]),None)
        if pivot is None:
            continue
        aug[r],aug[pivot]=aug[pivot],aug[r]
        aug[r]=[z/aug[r][i] for z in aug[r]]
        for j in range(nr):
            if j!=r:
                aug[j]=[a-aug[j][i]*b for a,b in zip(aug[j],aug[r])]
        pivots.append(i)
    assert all(not any(row[:4]) for row in aug[len(pivots):])
    return [[i,[[j,str(w)] for j,w in enumerate(aug[r][4:]) if w]] for r,i in enumerate(pivots)]

class Solver:
    def __init__(self,cell):
        self.cell=cell
        self.solvers=[]
        self.cache={}
        for dim in range(1,5):
            for subset in combinations(range(len(cell.prem)),dim):
                vectors=[cell.prem[i][0] for i in subset]
                for axes in combinations(range(4),dim):
                    M=sp.Matrix([[v[j] for v in vectors] for j in axes])
                    if M.det():
                        self.solvers.append((subset,axes,tuple(map(Fraction,M.inv())),vectors))
                        break

    def witness(self,goal,strict=True):
        key=(tuple(goal),strict)
        if key in self.cache:
            return self.cache[key]
        if not any(goal):
            if not strict:
                return []
            for i,(v,gt) in enumerate(self.cell.prem):
                if gt:
                    try:
                        return [[i,'1']]+self.witness(tuple(-z for z in v),False)
                    except ValueError:
                        pass
        for subset,axes,inv,vs in self.solvers:
            d=len(axes)
            weights=[sum(inv[i*d+j]*goal[k] for j,k in enumerate(axes)) for i in range(d)]
            if min(weights)<0 or (strict and not any(w and self.cell.prem[idx][1] for w,idx in zip(weights,subset))):
                continue
            if all(sum(w*v[i] for w,v in zip(weights,vs))==goal[i] for i in range(4)):
                result=[[idx,str(w)] for idx,w in zip(subset,weights) if w]
                self.cache[key]=result
                return result
        raise ValueError(f'no Farkas witness {goal}, strict={strict} from {self.cell.prem}')
