# Last updated 2026-11-27 13:12 by X48
"""Jacobian of the twice-normalized I105 equations at the K0QF centres."""
import argparse
from functools import lru_cache
from itertools import combinations

from flint import fmpz_mod_poly_ctx,fq_default_ctx
from qslib import msolve
from i105_exact import FREE,P,Laurent,SCRATCH,data
from i105_k0_chart import chart
from i105_k0_finite_pencil import base_derivative
from i105_order2 import evaluate_series,load_normal,convert_terms


class Scalar:
    def __init__(self,value):
        self.value=value

    def __bool__(self):
        return not self.value.is_zero()

    def __add__(self,other):
        return Scalar(self.value+(other.value if isinstance(other,Scalar) else other))

    __radd__=__add__

    def __neg__(self):
        return Scalar(-self.value)

    def __sub__(self,other):
        return self+-other

    def __mul__(self,other):
        return Scalar(self.value*(other.value if isinstance(other,Scalar) else other))

    __rmul__=__mul__

    def __pow__(self,e):
        return Scalar(self.value**e)

    def inverse(self):
        return Scalar(self.value.inverse())


class FieldRing:
    def __init__(self,factor):
        self.field=fq_default_ctx(modulus=fmpz_mod_poly_ctx(P)(list(factor)))
        self.prime=P
        self.ctx=self
        self.zero,self.one=self.constant(0),self.constant(1)

    def constant(self,c):
        return Scalar(self.field(c))

    @staticmethod
    def norm(f):
        return f


def gaussian(rows,cols):
    """Reduce pivot columns with row swaps and report the original pivot rows."""
    rows=[row.copy() for row in rows]
    order=list(range(len(rows)))
    step=0
    for col in range(cols):
        pivot=next((i for i in range(step,len(rows)) if rows[i][col]),None)
        if pivot is None:
            continue
        rows[step],rows[pivot]=rows[pivot],rows[step]
        order[step],order[pivot]=order[pivot],order[step]
        scale=rows[step][col].inverse()
        rows[step]=[v*scale for v in rows[step]]
        for i,r in enumerate(rows):
            if i!=step and (c:=r[col]):
                rows[i]=[a-c*b for a,b in zip(r,rows[step])]
        step+=1
        if step==len(rows):
            break
    return rows,order[:step]


def invert(rows,ring):
    n=len(rows)
    aug=[row+[ring.constant(int(i==j)) for j in range(n)] for i,row in enumerate(rows)]
    reduced,chosen=gaussian(aug,n)
    assert len(chosen)==n
    return [row[n:] for row in reduced]


def direct_cubics(rows,columns,ring):
    """Independent monomial-by-monomial truncated polynomial evaluation."""
    def multiply(a,b):
        return tuple(sum((a[i]*b[k-i] for i in range(k+1) if a[i] and b[k-i]),ring.zero)
                     for k in range(4))

    one=(ring.one,ring.zero,ring.zero,ring.zero)

    @lru_cache(maxsize=None)
    def power(j,k):
        if not k:
            return one
        return multiply(power(j,k-1),columns[j])

    for f in rows:
        out=[ring.zero]*4
        for exponents,c in convert_terms(f,ring).items():
            term=(ring.constant(c),ring.zero,ring.zero,ring.zero)
            for j,e in enumerate(exponents):
                if e:
                    term=multiply(term,power(j,e))
            out=[u+v for u,v in zip(out,term)]
        yield out
    power.cache_clear()


def run_orbit(orbit,root,R,n,G,top,den,normal_data,source,rows,control=False):
    ring=FieldRing(orbit.factor)
    names,graph,normal,M,pivots,active,cols,*_=normal_data
    J0=[source.names().index(nm) for nm in normal]
    gcol=source.names().index("pg")
    h,S,A,t=[ring.constant(list(orbit.coordinates[k])) for k in ["hh","ps","e3_1","e5_1"]]
    assert t
    s=h*S
    ja,jb,jc=map(root.names.index,FREE)
    point=[h,s,h.inverse(),s.inverse(),h*A,ring.zero,ring.zero]
    zeros=[ring.zero]*len(point)

    def at(f):
        return evaluate_series(f,ring,point,zeros,0)[0]

    point[jc]=at(top)*at(den).inverse()
    point[jb]=-at(G)*at(G.derivative(jb)).inverse()
    assert not any(at(f) for f in [R,*n])
    nb=[at(f.derivative(jb)) for f in n]
    nc=[at(f.derivative(jc)) for f in n]
    dt=at(R.derivative(jc))*t
    V=[(a+t*b)*dt.inverse() for a,b in zip(nb,nc)]
    X=[at(f) for f in graph]
    Y=[ring.zero]*len(names)
    for j,v in zip(J0,V):
        Y[j]=v
    Y[gcol]=ring.one
    J=[[evaluate_series(f.derivative(j),ring,X,[ring.zero]*len(X),0)[0] for j in J0] for f in rows]

    def square(direction):
        return [evaluate_series(f,ring,X,direction,2)[2] for f in rows]

    q=square(Y)
    for i,f in enumerate(rows):
        assert not any(evaluate_series(f,ring,X,Y,1)),i
    base_indices=[0,1,ja,jb,jc]
    derivatives={}
    for k in base_indices:
        dx=[at(base_derivative(f,k,root)) for f in graph]
        derivatives[k]=[a-b-c for a,b,c in zip(square([u+v for u,v in zip(Y,dx)]),q,square(dx))]
    for ell in cols:
        if not nb[ell]:
            continue
        others=[j for j in cols if j!=ell]
        ri=next(((i,j) for i,j in combinations(active,2)
                 if (at(M[i][others[0]])*at(M[j][others[1]])
                     -at(M[i][others[1]])*at(M[j][others[0]]))),None)
        if ri:
            break
    else:
        raise ValueError("no normal pivot")
    chosen=[i for i,_ in pivots]+list(ri)
    independent=[j for j in range(len(normal)) if j!=ell]
    K=[[row[j] for j in independent] for row in J]
    inverse=invert([K[i] for i in chosen],ring)

    def times(matrix,v):
        return [sum((a*b for a,b in zip(row,v)),ring.zero) for row in matrix]

    shift=times(inverse,[derivatives[jc][i] for i in chosen])
    left=[i for i in range(len(rows)) if i not in chosen]
    changes=[u-v for u,v in zip(derivatives[jc],times(K,shift))]
    extra=next(i for i in left if changes[i])
    chosen.append(extra)
    left.remove(extra)
    block=[row+[dc] for row,dc in zip(K,derivatives[jc])]
    inverse=invert([block[i] for i in chosen],ring)

    def correction(v):
        return times(inverse,[v[i] for i in chosen])

    def quotient(v):
        full=times(block,correction(v))
        return [v[i]-full[i] for i in left]

    def tangent(v,key=None):
        assert not any(quotient(v))
        solution=[-a for a in correction(v)]
        dx=[ring.zero]*len(point)
        dv=[ring.zero]*len(V)
        for j,u in zip(independent,solution):
            dv[j]=u
        dx[jc]=solution[-1]
        if key=="zeta":
            dv[ell]=ring.one
        elif key is not None:
            dx[key]=ring.one
        return dx,dv

    tangent_g=tangent(q)
    free=[tangent(derivatives[j],j) for j in base_indices if j!=jc]
    free.append(tangent([row[ell] for row in J],"zeta"))
    print("orbit",orbit.factor,"normal pivot rows",ri,extra,"relative parameter",normal[ell],flush=True)

    def plane(gdir,other=None,multiplier=1):
        if other is None:
            dx,dv=[v.copy() for v in gdir]
        else:
            dx,dv=[[u+multiplier*v for u,v in zip(a,b)] for a,b in zip(gdir,other)]
        dq=[ring.zero]*len(point)
        dr=[ring.zero]*len(point)
        for i in (0,1):
            z=dx[i]*point[i+2]
            dx[i+2]=-z*point[i+2]
            dq[i+2]=z*z*point[i+2]
            dr[i+2]=-z*z*z*point[i+2]
        X0,X1,X2,X3=map(list,zip(*(evaluate_series(f,ring,point,dx,3,dq,dr) for f in graph)))
        for j,v,w in zip(J0,V,dv):
            X1[j]+=v
            X2[j]+=w
        X1[gcol]=ring.one
        jet=[]
        values=(direct_cubics(rows,list(zip(X0,X1,X2,X3)),ring) if control else
                (evaluate_series(f,ring,X0,X1,3,X2,X3) for f in rows))
        for aa,bb,cc,dd in values:
            assert not (aa or bb or cc)
            jet.append(dd)
        return quotient(jet)

    gg=plane(tangent_g)
    half=ring.constant((P+1)//2)
    hh=[]
    for direction in free:
        plus,minus=plane(tangent_g,direction),plane(tangent_g,direction,-1)
        hh.append([(a-b)*half for a,b in zip(plus,minus)])
    matrix=[list(r) for r in zip(*hh,gg)]
    _,selected=gaussian(matrix,6)
    print("Jacobian rank",len(selected),"residual rows",[left[j] for j in selected],flush=True)
    return len(selected)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control",action="store_true",help="direct coefficient extraction on the first orbit")
    args=parser.parse_args()
    root,R,n,_,_,top,den,_,G=chart(P)
    normal_data=load_normal(root)
    src,_,rows,*_=data()
    path=SCRATCH/"i105_K0Q_centres.ms"
    answer=msolve.read_answer(path.with_suffix(".ms.out"),mode="solve")
    parsed=msolve.parse_input(path.read_text())
    assert answer.ok and answer.dimension==0
    orbits=msolve.galois_orbits(answer.parametrization(),check=parsed.polys,variables=parsed.variables)
    if args.control:
        orbits=orbits[:1]
    ranks=[run_orbit(o,root,R,n,G,top,den,normal_data,src,rows,args.control) for o in orbits]
    print("full normalized Jacobian ranks",ranks,flush=True)


if __name__=="__main__":
    main()
