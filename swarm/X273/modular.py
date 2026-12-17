"""X274 inputs. Run SW_MEM_GB=2 swarm/sw run X273 swarm/X273/modular.py.

Use the actual integral normalization of ClockProfileCells.lean, the minor
indices from ClockProfileMatrix.lean and the two prime maps. This is a
cross-check and supplies reproducible data for the remaining modular tests.
"""
import sys
sys.path.insert(0,"lean-pressure/gen")
from clock_profile import problem, red, det, omits, tot, ht
from flint import nmod_mat, nmod_poly
from projection import newton, sylvester


def minors(case):
    mat,roots=problem(case)
    p=det.prime
    x=nmod_poly([0,1],p)
    alpha,beta=map(red,roots)
    b=(x-alpha)*(x-beta)
    print("case",case,"prime",p,"scaled roots",alpha,beta,"factor",b,flush=True)
    # Interpolate D first and W second with the integral row scales
    # already included. Use sum-of-row bounds, independent of the plans.
    rows=[[[ (i,j,red(t)) for (i,j),t in cell.items()] for cell in row] for row in mat]
    def minor(k):
        a=[row for i,row in enumerate(rows) if i not in omits[k]]
        bd,bw=[sum(max(t[j] for cell in row for t in cell) for row in a) for j in (0,1)]
        def at(w):
            def univ(cell):
                values=[0]*(1+max([-1]+[i for i,j,c in cell]))
                for i,j,c in cell:values[i]+=c*w**j
                return nmod_poly([v%p for v in values],p)
            tab=[[univ(cell) for cell in row] for row in a]
            def sample(d):
                return nmod_mat([[int(z(d)) for z in row] for row in tab],p).det()
            h=newton([sample(d) for d in range(bd+1)],p)
            assert h(-1)==sample(-1)
            return h
        values=[at(w) for w in range(bw+1)]
        slots=[]
        for i in range(bd+1):
            h=newton([row[i] for row in values],p)
            assert h.degree()<=ht[k] and (not h or h.degree()+i<=tot[k])
            slots.append(h)
        # In Lean order f.coeff j gives a polynomial in the integral D variable.
        f=[nmod_poly([int(h[j]) for h in slots],p) for j in range(ht[k]+1)]
        assert f[-1] and not f[-1]%b
        assert max(i+t.degree() for i,t in enumerate(f) if t)==tot[k]
        print("omit",omits[k],"total",tot[k],"W",ht[k],
              "at (1,1)",sum(int(t(1)) for t in f)%p,flush=True)
        return f
    return p,b,*[minor(k) for k in range(3)]


def check(case):
    p,b,f,h,k=minors(case)
    u=sylvester(f,h,1248,p,b)
    v=sylvester(f,k,1186,p,b)
    assert u.degree()==1248 and u.gcd(v).degree()==0
    print("scaled Sylvesters",u.degree(),v.degree(),"gcd",u.gcd(v),flush=True)


if __name__=="__main__":
    for case in (3,1):check(case)
