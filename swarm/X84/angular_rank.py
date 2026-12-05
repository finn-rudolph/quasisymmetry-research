"""Ranks at the axial/affine intersection and the exact finite F/A model."""
import sympy as s
from angular_system import angular,w,a,l,f,j,o,K

def minors(mat,n,variables):
    from itertools import combinations
    out=[]
    for ix in combinations(range(mat.rows),n):
        for jx in combinations(range(mat.cols),n):
            v=s.factor(mat.extract(ix,jx).det())
            if v:out.append(s.Poly(v,*variables).primitive()[1].as_expr())
    if not out:return []
    basis=s.groebner(out,*variables)
    return [s.factor(g) for g in basis]
def main(engine):
    fs=angular(engine,5,2)
    keys=['H','W','B','B2','Z','DH','DW','DB','DB2','DZ','DDH']
    valid=keys[1:5]+keys[6:10]
    reduced={k:v.subs({a:1,j:(4-o)*l/f}) for k,v in fs.items()}
    Z={w:0,f:-12,l:0}
    M=s.Matrix([[s.factor(reduced[k].diff(i).subs(Z)) for i in (w,f,l)] for k in keys])
    print('F=A gradients w,f,L with profile',list(zip(keys,M.tolist())),flush=True)
    print('F=A compatibility full',minors(M,3,[K,o]),flush=True)
    # Taylor at the exact A=e=0 loci; f may have any residue.
    for branch,w0 in [('axial',0),('affine',(1-f)/16)]:
        z0={w:w0,a:0,j:0,l:1}
        M=s.Matrix([[s.factor(fs[k].diff(i).subs(z0)) for i in (w,a,j)] for k in keys])
        for h in [0,1,-s.Rational(1,3),s.Rational(1,4)]:
            print('F/L',branch,h,'W,B rows etc (w,a,j)',[(k,M.row(keys.index(k)).subs(f,h).tolist()[0]) for k in valid],flush=True)
        mm=M.extract([keys.index(k) for k in valid],[0,1])
        print('F/L simple axial/affine w,a minors with j higher',branch,minors(mm,2,[f]),flush=True)
        print('F/L f=0 linear w,a,j rank locus',branch,minors(M.extract([keys.index(k) for k in valid],[0,1,2]).subs(f,0),3,[o]),flush=True)
    print('complete',flush=True)

if __name__=='__main__':
    import sys
    main(sys.argv[1])
