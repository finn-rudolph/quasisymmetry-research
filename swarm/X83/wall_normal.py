"""First normal equations of the B=4 residue graph, including the T column.

Use the exact arclength derivation at the graph, with ordinary jets of the two
normal coordinates. A full-column minor at a rational X certifies full rank at
transcendental X. No local solution or residue fibre is specialized.
"""
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0, str(Path("swarm/X78/review/cont/wall").resolve()))
from own_engine import load_raw, polarized, make_face, evaluate

X,T,free,b=s.symbols("X T free b")
n=s.symbols("n0:9")           # jets D^i(l-4x/3)
v=s.symbols("v0:9")           # jets D^i(Z-A)
normal=(*n,*v,T)
r=s.Rational(4,3)
F=1-X**2
def dx(f):
    return s.expand(F*s.diff(f,X))
def linD(f):
    """D on linear forms in the conormal module, with A constant."""
    return s.expand(dx(f) - r*X*T/2*s.diff(f,T)
                    + sum(s.diff(f,z)*w for jets in (n,v) for z,w in zip(jets,jets[1:])))
def coefficients(poly, base, var, names):
    """Constant and linear terms of a FLINT polynomial at the jet graph."""
    f0=f1=s.S.Zero
    for mon,c in poly.to_dict().items():
        terms=[(key,k) for key,k in zip(names,mon) if k]
        zero=[(key,k) for key,k in terms if base[key]==0]
        if len(zero)>1 or any(k>1 for key,k in zero): continue
        if zero and var[zero[0][0]]==0: continue
        cf=s.Rational(int(c.p),int(c.q))
        product=cf*s.prod(base[key]**k for key,k in terms if base[key]!=0)
        if zero:
            f1+=product*var[zero[0][0]]
        else:
            f0+=product
            f1+=sum(cf*k*var[key]*s.prod(base[y]**(j-int(key==y)) for y,j in terms)
                    for key,k in terms if var[key]!=0)
    return s.expand(f0),s.expand(f1)

def main():
    # alpha=+/-2, b != 0. Reflection/scale need not be assumed; compute both
    # signs and retain symbolic b until removing it from the T column.
    raw=load_raw()
    pol=polarized(raw)
    ctx=make_face(N=6)
    names=ctx['R'].names()
    layers={}
    for key,items in pol.items():
        row=evaluate(ctx,raw,items)
        k=next(i for i,a in enumerate(row.c) if a)
        assert k+1<len(row.c)
        layers[key]=row.c[k:k+2]
    for A in (2,-2):
        base={key:0 for key in names}
        base.update(dict(x=X,b=b,h=1,hFF=3,hFFF=3,mFFF=free,lFF=free/3,lGG=-free/3,Z0=A))
        var={key:0 for key in names}
        for j in range(9): var[f"Z{j}"]=v[j]
        # D^j x = g_j(x)+e_j modulo the square of the normal ideal.
        g,e=X,s.S.Zero
        for j in range(9):
            base[f"l{j}"]=r*g
            var[f"l{j}"]=n[j]+r*e
            e=linD(e)+s.diff(g,X)*b*A*T
            g=dx(g)
        rows={}
        for key,(c0,c1) in layers.items():
            val,l=coefficients(c0,base,var,names)
            assert val==0,(key,val)
            forcing,_=coefficients(c1,base,dict.fromkeys(names,0),names)
            row=s.expand(l+T*forcing)
            assert not s.diff(row,T,2) and not row.subs(T,0).has(b)
            col=s.diff(row,T)
            assert s.expand(col-b*col.subs(b,1))==0
            row=row.subs(b,1)   # final T column represents bT
            rows[key]=row
        selected=[]
        tags=[]
        for key in ('C3','L4_W11','W30','W31','H30'):
            selected.append(rows[key])
            tags.append((key,0))
            if key!='W31':
                selected.append(linD(rows[key]))
                tags.append((key,1))
        cols=(*n[:3],*v[:4],T)
        matrix=[]
        for form in selected:
            # Check the claimed linear representation as a polynomial identity
            # before evaluating a single coefficient at X=2.
            linear_coeffs=[s.diff(form,k).subs(free,0) for k in cols]
            mcoeff=s.expand(s.diff(form,T)).coeff(free,1)
            model=sum(c*k for c,k in zip(linear_coeffs,cols)) + mcoeff*T*free
            assert s.expand(model-form)==0
            matrix.append(linear_coeffs+[mcoeff])
        mat=s.Matrix(matrix)
        assert mat.free_symbols<={X}
        det=mat.subs(X,2).det()
        assert det==-s.Rational(4940587520,9)
        print("A",A,"X = 2","columns",[*cols,free*T],"rows",tags,"det",det,flush=True)
    print('verified both signs')
if __name__=='__main__': main()
