# Last updated 2026-11-27 12:49 by X48
"""Quadratic-pencil coefficient rank on the derivative charts of K0."""
import argparse
from functools import lru_cache,reduce
from itertools import combinations
import pickle

from qslib import msolve
from i105_exact import FREE,P,Laurent,SCRATCH
from i105_geometry import primitive,read_polys,shape
from i105_k0_chart import substitute
from i105_order2 import load_normal,normalized_direction
from i105_rank_divisor import curve_charts,generic_chart,strip
from i105_walls import descend_sign


def clear_common(column,guard):
    common=reduce(lambda f,g:f.gcd(g),column).gcd(guard)
    while common.total_degree():
        column=[f/common for f in column]
        common=reduce(lambda f,g:f.gcd(g),column).gcd(guard)
    return column


def restrict_column(column,steps,guard,ring):
    """Use the same scalar multiplier on every row of one column."""
    present=[f for f in column if f]
    if not present:
        return column
    h,s=ring.v["ph"],ring.v["ps"]
    factor=h**max(f.degrees()[2] for f in present)*s**max(f.degrees()[3] for f in present)
    column=[ring.norm(factor*f) for f in column]
    for j,num,den in steps:
        degree=max(f.degrees()[j] for f in column)
        column=[substitute(f,j,num,den,ring)*den**(degree-f.degrees()[j])
                if f else ring.zero for f in column]
        column=clear_common(column,guard)
    return column


def determinant(matrix,ring):
    """Fraction-free elimination over the polynomial ring."""
    a=[row.copy() for row in matrix]
    sign,den=1,ring.one
    for k in range(len(a)-1):
        pivot=next((j for j in range(k,len(a)) if a[j][k]),None)
        if pivot is None:
            return ring.zero
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                val=a[i][j]*pivot-a[i][k]*a[k][j]
                a[i][j]=val/den
        den=pivot
    return sign*a[-1][-1]


def projected_pencil(columns,active,two_columns,quotient,guard,ring,chart,count):
    """Project one binary direction and divide the omitted relative kernel entry."""
    c0,c1=two_columns
    linear=[(columns[c0][i],columns[c1][i],columns[3][i]) for i in range(len(active))]

    @lru_cache(maxsize=None)
    def minor(rows):
        return determinant([list(linear[i]) for i in rows],ring)

    triples=sorted(combinations(range(len(linear)),3),key=lambda ix:sum(len(f) for i in ix for f in linear[i]))
    take=[]
    for ix in triples:
        if minor(ix):
            take.append(ix)
            if len(take)==count:
                break
    print("pencil projection triples",[tuple(active[i] for i in ix) for ix in take],flush=True)
    sets={tuple(sorted((*ix,i))) for ix in take for i in range(len(active)) if i not in ix}
    t=ring.v["e5_1"]
    q=columns[6] if chart=="infinity" else [a+2*t*b+t*t*c for a,b,c in zip(*columns[4:])]
    out=[]
    for ids in sorted(sets):
        f=sum(((-1)**i*q[j]*minor(ids[:i]+ids[i+1:]) for i,j in enumerate(ids) if q[j]),ring.zero)
        if f:
            f=strip(primitive(f,ring),guard)
            f,rem=divmod(f,quotient)
            assert not rem
            out.append(f)
    return out


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("branch",choices=["offD","0","1"])
    p.add_argument("--at",type=int,help="fix the original value of h")
    p.add_argument("--minors",type=int,default=4,help="number of row sets per pair of relative columns")
    p.add_argument("--guard-weight",type=int,default=1)
    p.add_argument("--timeout",type=int,default=90)
    p.add_argument("--generate",action="store_true")
    p.add_argument("--incidence",choices=["finite","infinity"])
    p.add_argument("--matrix",action="store_true",help="save the coherently scaled finite-pencil matrix")
    p.add_argument("--mode",choices=["g1","g2"],default="g2")
    p.add_argument("--linalg",type=int,choices=[2,44],default=2)
    args=p.parse_args()
    if args.incidence and args.branch!="offD":
        p.error("the incidence projection currently uses the off-D chart")
    if args.matrix and (args.incidence!="finite" or args.at is not None):
        p.error("--matrix needs the unrestricted finite incidence chart")
    ring=Laurent(FREE,P)
    R,n=normalized_direction()
    R=ring.reduce(R)
    n=list(map(ring.reduce,n))
    _,_,_,M,_,active,cols,*_=load_normal(ring)
    q=read_polys("i105_order2_wide.pkl",ring)
    h,s=ring.v["ph"],ring.v["ps"]
    ja,jb,jc=map(ring.names.index,FREE)
    js=ring.names.index("ps")
    a,b,c=[ring.v[nm] for nm in FREE]
    if args.branch=="offD":
        _,on_chart,guard=generic_chart(ring,R)
        den=R.derivative(jc)
        steps=[(jc,c*den-R,den)]
        j,k=jb,jc
        variables=["ph","ps","e3_1"]
    else:
        factor,on_chart,guard=list(curve_charts(ring,R))[int(args.branch)]
        da=factor.derivative(ja)
        steps=[(js,-32*h**3*(h*h+1),3*(16*h*h+1)),(ja,a*da-factor,da)]
        j,k=(jb if args.branch=="0" else jc),ja
        variables=["ph","e6_4" if j==jb else "e5_1"]
        guard*=on_chart(R.derivative(k))
    tangent=[on_chart(n[l]) for l in cols]
    G=reduce(lambda f,g:f.gcd(g),tangent)
    assert G.degrees()[j]==1
    gp=G.derivative(j)
    guard*=gp
    steps.append((j,ring.ctx.gens()[j]*gp-G,gp))
    print("rank-25 chart",args.branch,"free",variables,"affine pivots",
          [(ring.names[i],shape(den)) for i,_,den in steps],flush=True)

    db=[n[l].derivative(j) for l in cols]
    column_names=[*cols,"lambda","jj","jk","kk"]
    columns=[[M[i][l] for i in active] for l in cols]
    columns.append([ring.norm(sum((M[i][l].derivative(k)*v for l,v in zip(cols,db)),ring.zero))
                    for i in active])
    columns.extend([[q[i].derivative(j0).derivative(k0) for i in active]
                    for j0,k0 in [(j,j),(j,k),(k,k)]])
    if args.incidence:
        homogeneous=restrict_column(sum(columns[4:],[]),steps,guard,ring)
        columns[4:]=[homogeneous[i:i+len(active)] for i in range(0,len(homogeneous),len(active))]
    for l,col in enumerate(columns):
        if not args.incidence or l<4:
            columns[l]=restrict_column(col,steps,guard,ring)
        print("column",column_names[l],"terms",[len(f) for f in columns[l]],flush=True)
    if args.matrix:
        path=SCRATCH/"i105_K0Q_full_matrix.pkl"
        with path.open("wb") as out:
            pickle.dump((active,[[f.to_dict() for f in col] for col in columns]),out)
        print("wrote",path,flush=True)
        return
    if args.at is not None:
        vals=list(ring.ctx.gens())
        vals[0]=ring.ctx.constant(args.at%P)
        columns=[[f.compose(*vals) for f in col] for col in columns]
        guard=guard.compose(*vals)
        variables.remove("ph")
    scaled=[n for n in variables if n!="ph"]
    polynomials=[]
    if args.incidence:
        omitted=strip(primitive(tangent[1]/G,ring),guard)
        if args.at is not None:
            omitted=omitted.compose(*vals)
        polynomials=projected_pencil(columns,active,(0,2),omitted,guard,ring,args.incidence,args.minors)
        if args.at is None:
            polynomials=[descend_sign(f,ring,scaled) for f in polynomials]
        if args.incidence=="finite":
            variables.append("e5_1")
        print("pencil equations",[(len(f),f.total_degree()) for f in polynomials],flush=True)
    for pair in ([] if args.incidence else combinations(range(3),2)):
        used=[*pair,3,4,5,6]
        rows=[tuple(columns[l][i] for l in used) for i in range(len(active))]
        choices=sorted(combinations(range(len(rows)),6),
                       key=lambda ix:sum(len(f) for i in ix for f in rows[i]))
        n=0
        for ids in choices:
            f=determinant([list(rows[i]) for i in ids],ring)
            if not f:
                continue
            f=strip(primitive(f,ring),guard)
            if args.at is None:
                f=descend_sign(f,ring,scaled)
            polynomials.append(f)
            n+=1
            print("minor",pair,tuple(active[i] for i in ids),shape(f),flush=True)
            if n==args.minors or f.is_constant():
                break
        if polynomials and polynomials[-1].is_constant():
            break
    if args.at is None:
        guard=ring.v["ph"]*descend_sign(guard,ring,scaled)
    if args.incidence and guard:
        guard=reduce(lambda a,b:a*b,(f for f,_ in guard.factor()[1]),ring.one)
        print("squarefree incidence guard",guard,flush=True)
    tag=f"{args.branch}_{args.at}_m{args.minors}_g{args.guard_weight}"
    if args.incidence:
        tag+=f"_{args.incidence}"
    path=SCRATCH/f"i105_K0Q_{tag}.ms"
    w=msolve.write_input(path,polynomials,P,variables,guards=[guard],guard_weight=args.guard_weight)
    print("input sha256",w.sha256,flush=True)
    if args.generate:
        return
    z=msolve.run_msolve(path,timeout=args.timeout,threads=4,mode=args.mode,
                       linalg=args.linalg,max_pairs=300)
    print(z.summary(),flush=True)
    if not z.answer.ok or (args.linalg==44 and not z.answer.is_unit):
        raise SystemExit(3)
    print("vdim",z.answer.vdim(),flush=True)


if __name__=="__main__":
    main()
