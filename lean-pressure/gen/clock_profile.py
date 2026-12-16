"""Find short polynomial column relations proving the three degree bounds.
Run from the root with SW_MEM_GB=5 swarm/sw run X273 lean-pressure/gen/clock_profile.py.
The modular nullspaces choose supports only. Every cancellation is rechecked
over the integral order in the basis 1,G before accepting any operation.
"""
import sys
from functools import reduce
from pathlib import Path
from flint import nmod_mat, fmpz_mat, fmpz
sys.path[:0] = ["swarm/X242", "swarm/X242/review"]
import unified as u
from unified import det

omits = [(20,21),(2,6),(18,21)]
tot = [37,38,36]
ht = [25,25,24]

# Integer dual weights for the assignment bound. Only the resulting entry
# inequalities, not optimality, matter. Column weights are subtracted.
tr = [3,5,5,4,4,6,5,5,4,6,5,5,5,7,7,6,5,7,6,6,6,6]
tc = [0,2,4,7,1,3,6,3,5,5,1,3,5,2,4,4,2,4,3,3]
wr = [4,6,6,6,4,6,6,6,4,7,6,6,5,8,7,7,5,8,7,7,6,6]
wc = [0,2,5,8,2,4,7,4,6,6,2,4,7,4,6,6,4,6,6,6]
zero = (0,0)
one = (1,0)

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def mul(a,b):
    x,y = a
    z,t = b
    return x*z+det.c0*y*t,x*t+y*z+det.c1*y*t

def red(a):
    return int((a[0]+a[1]*det.lift) % det.prime)

def inc(v,k,x):
    v[k]=add(v.get(k,zero),x)
    if v[k]==zero: del v[k]

def triple(a):
    v = det.coord(field,a)
    d = v[0].q.lcm(v[1].q)
    return (int(v[0]*d),int(v[1]*d)),int(d)

def problem(case):
    global field
    det.present=u.inputs
    field,eq,exc=det.setup(case)
    # Use exactly ClockProfileCells' normalization D' = dD.
    (a,ad),(b,bd)=map(triple,exc)
    d=ad*bd
    roots=[mul(a,(bd,0)),mul(b,(ad,0))]
    assert d % det.prime
    def cell(q,l):
        x,y=q.a.to_dict(),q.b.to_dict()
        out={}
        for i,j in set(x) | set(y):
            v=int(x.get((i,j),0)),int(y.get((i,j),0))
            out[i,j]=mul(v,(d**(6-i),0))
        if l==3:
            assert not set(out)-{(1,0),(0,0)}
            assert add(out.get((0,0),zero),mul(roots[1],out.get((1,0),zero)))==zero
            out={(0,0):out[1,0]} if (1,0) in out else {}
        return out
    mat=[[cell(q,l) for l,q in enumerate(row)] for row in det.coeffs(field,eq)]
    return mat,roots

def transform(p,mode,roots):
    v={}
    for (i,j),c in p.items():
        if mode=="tot":inc(v,(i,i+j),c)
        elif mode=="W":inc(v,(i,j),c)
        else:
            for _ in range(i):c=mul(c,roots[int(mode)])
            inc(v,(0,j),c)
    return v

def shape(mat,roots,k,mode,transpose):
    idx=[i for i in range(22) if i not in omits[k]]
    v=[[transform(p,mode,roots) for p in mat[i]] for i in idx]
    r,c= (tr[:],tc[:]) if mode=="tot" else (wr[:],wc[:])
    if mode=="tot":
        if k==0:c[6]=5
        if k==1:r[18]=7
    elif k==1:
        c[2],c[3],c[6],c[12]=4,7,6,6
        r[9],r[13],r[17]=6,7,7
    elif k==2:r[20]=7
    r=[r[i] for i in idx]
    if transpose:
        v=[list(col) for col in zip(*v)]
        r,c=[-i for i in c],[-i for i in r]
    return v,r,c

def degree(p):
    return max([j for i,j in p]+[-1000])

def check(v,r,c):
    for i,row in enumerate(v):
        for j,q in enumerate(row):
            assert degree(q)+c[j]<=r[i],(i,j,degree(q),c[j],r[i])

def lead(v,r,c):
    return [[{i:x for (i,j),x in p.items() if j==a-b} for p,b in zip(row,c)]
            for row,a in zip(v,r)]

def constraints(A,terms):
    out=[]
    for row in A:
        ls={}
        for h,(k,j) in enumerate(terms):
            for i,a in row[k].items():
                ls.setdefault(i+j,[zero]*len(terms))[h]=a
        out.extend(ls.values())
    return out

def exact(A,terms):
    a=constraints(A,terms)
    if not a:return [one]*len(terms)
    # Expand equations in both integral basis coordinates.
    system=[]
    for row in a:
        system.append([v for x,y in row for v in (x,det.c0*y)])
        system.append([v for x,y in row for v in (y,x+det.c1*y)])
    ns,t=fmpz_mat(system).nullspace()
    if not t:return None
    raw=[ns[i,0] for i in range(2*len(terms))]
    g=reduce(fmpz.gcd,raw)
    return [(int(a//g),int(b//g)) for a,b in zip(raw[::2],raw[1::2])]

def pick(A,c,mode,blocked):
    for u in (range(-max(c),10) if mode=='tot' else range(0,8 if mode=='W' else 1)):
        terms=[(k,d) for k in range(20) if k not in blocked
               for d in range(1+u+(c[k] if mode=='tot' else 0))]
        if not terms:continue
        system=constraints(A,terms)
        if not system:continue
        ns,t=nmod_mat([[red(v) for v in row] for row in system],det.prime).nullspace()
        candidates=[[terms[i] for i in range(len(terms)) if ns[i,j]] for j in range(t)]
        for sup in sorted(candidates,key=len):
            vals=exact(A,sup)
            if vals is None:continue
            yield u if mode=='tot' else -min(c[k] for k,d in sup),list(zip(sup,vals))

def lower(v,r,c,mode,blocked):
    A=lead(v,r,c)
    u,sp=next(pick(A,c,mode,blocked))
    # A pivot in exactly one term makes the lower bound immediate.
    seen=[k for (k,i),x in sp if x!=zero]
    j=next((k for k in seen if seen.count(k)==1),seen[0])
    op=[(k,i,u+c[k],x) for (k,i),x in sp if x!=zero]
    for row in v:
        q={}
        for k,i,jj,x in op:
            assert jj>=0
            for (p,l),y in row[k].items():inc(q,(p+i,l+jj),mul(x,y))
        row[j]=q
    delta=u+c[j]
    c[j]=1-u
    check(v,r,c)
    return (j,delta,op)

def plan(mat,roots,k,mode,transpose):
    v,r,c=shape(mat,roots,k,mode,transpose)
    check(v,r,c)
    target=tot[k] if mode=='tot' else ht[k]-(mode!='W')
    n=sum(r)-sum(c)-target
    steps=[]
    blocked=[]
    for _ in range(n):
        try:op=lower(v,r,c,mode,blocked)
        except StopIteration:
            op=lower(v,r,c,mode,[])
        steps.append(op)
        blocked.append(op[0])
    assert sum(r)-sum(c)-sum(d for j,d,l in steps)==target
    return r,c,steps

def integer(n):
    if n < 0:
        return f"Int.negSucc (nat_lit {-n-1})"
    return f"Int.ofNat (nat_lit {n})"


def operation(op):
    j, delta, entries = op
    # An individual nonzero coefficient witnesses the degree lower bound
    # on the factor multiplying the determinant in this replacement.
    assert len(set((k,a,b) for k,a,b,_ in entries)) == len(entries)
    i = next(a for k,a,b,t in entries if k == j and b == delta and t != zero)
    pieces = [[] for _ in range(20)]
    for k,a,b,(x,y) in entries:
        pieces[k].append(f"({a},{b},⟨{integer(x)},{integer(y)}⟩)")
    vector = ",\n    ".join("[" + ",\n      ".join(cell) + "]" for cell in pieces)
    return f"⟨{j},{i},{delta},![\n    {vector}]⟩"


def weights(coeffs):
    # A common offset keeps both dual variables natural numbers.
    assert len(coeffs) == 20 and min(coeffs) >= -16
    return "![" + ",".join(str(16+i) for i in coeffs) + "]"


def emit():
    out = ["""module

public import QS.Lib.ClockProfileBounds
public import Mathlib.LinearAlgebra.Matrix.Notation

/-! Generated by lean-pressure/gen/clock_profile.py. Short column
operations on the original or transposed matrix for total degree,
W-degree and the two specializations, in that order. The proof via
Trials.sound checks every operation on the input matrix. -/

@[expose] public section

namespace QS.ClockProfile.Leading
"""]
    for case, kind in [(3,"fast"), (1,"linear")]:
        mat,roots=problem(case)
        for k,letter in enumerate("fhk"):
            base = kind + "_" + letter
            ids = []
            for mode,name in zip(("tot","W","0","1"), ("total","height","alpha","beta")):
                transpose = mode != "tot" and k != 1
                r,c,steps=plan(mat,roots,k,mode,transpose)
                print(kind,letter,name,len(steps),"replacements,",
                      sum(len(op) for j,d,op in steps),"terms",flush=True)
                key = base + "_" + name
                ids.append(key)
                operations = ",\n   ".join(map(operation,steps))
                out.append(f"""def {key} : Plan .{kind} :=
  ⟨{str(transpose).lower()},
   [{operations}],
   {weights(r)},
   {weights(c)}⟩
""")
            out.append(f"def {base} : Trials .{kind} :=\n  ⟨{','.join(ids)}⟩\n")
    out.append("end QS.ClockProfile.Leading\n")
    path = Path("lean-pressure/QS/Data/ClockProfileLeading.lean")
    path.write_text("\n".join(out))
    print("verified entry bounds for all six minors and wrote", path)


if __name__ == "__main__":
    emit()
