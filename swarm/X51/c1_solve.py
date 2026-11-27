# Last updated 2026-11-27 15:02 by X51
"""Rank and compatibility tests after dividing the h-corner direction by h."""
import argparse
from itertools import combinations, permutations

from flint import nmod_mpoly_ctx
from c1_matrix import LANE, P, modular
from m40_red import reduce_ff
from qslib import msolve


def determinant(M):
    if not M:
        return 1
    if len(M)==1:
        return M[0][0]
    return sum((-1)**j*a*determinant([r[:j]+r[j+1:] for r in M[1:]])
               for j,a in enumerate(M[0]) if a)

def eliminate(ctx, matrix, labels, ncol, s):
    active=list(range(len(labels)))
    cols=list(range(ncol))
    chosen=[]
    while cols:
        options=[]
        for i in active:
            for j in cols:
                f=matrix[i][j]
                if len(f)==1 and all(not d or n=="ps" for n,d in zip(ctx.names(),f.degrees())):
                    options.append((len(f),sum(bool(a) for a in matrix[i]),i,j))
        if not options:
            break
        _,_,i,j=min(options)
        pivot=matrix[i][j]
        active.remove(i)
        cols.remove(j)
        chosen.append((labels[i],j))
        for k in active:
            if not (a:=matrix[k][j]):
                continue
            matrix[k]=[b*pivot-c*a for b,c in zip(matrix[k],matrix[i])]
            nonzero=[int(f.degrees()[ctx.names().index("ps")]) for f in matrix[k] if f]
            if nonzero:
                power=min(min(e[ctx.names().index("ps")] for e in f.monoms()) for f in matrix[k] if f)
                if power:
                    matrix[k]=[f/(s**power) for f in matrix[k]]
    return chosen, cols, [matrix[i] for i in active], [labels[i] for i in active]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("case",choices=["all","0","8","24","32","ell"])
    p.add_argument("--timeout",type=int,default=100)
    p.add_argument("--rank",action="store_true")
    p.add_argument("--ell",choices=["unit","zero"])
    p.add_argument("--d-unit",action="store_true")
    p.add_argument("--singular",action="store_true")
    p.add_argument("--at",type=int)
    args=p.parse_args()
    old,cols,labs,rows,k,ell=modular()
    ncol=14
    print("columns",cols[1:1+ncol],flush=True)
    names=tuple(old.names())+tuple(cols[1:1+ncol])
    ctx=nmod_mpoly_ctx.get(names,P,"degrevlex")
    v=dict(zip(names,ctx.gens()))
    s,d=v["ps"],v["e3_3"]
    image=[v[n] for n in old.names()]
    if args.case.isdigit():
        image[old.names().index("e3_3")]=ctx.constant(0 if args.case=="0" else pow(int(args.case),-1,P))
    if args.at:
        image[old.names().index("ps")]=ctx.constant(args.at)
    ell=ell.compose(*image)
    if args.ell=="zero" or args.case=="ell":
        a=old.names().index("e3_0")
        image[a]=4*image[old.names().index("e3_3")]*image[old.names().index("ps")]/3
        ell=ctx.constant(0)
    rows=[[f.compose(*image) for f in row[1:1+ncol]+row[:1]] for row in rows[:-1]]
    labs=labs[:-1]
    chosen,left,rows,labs=eliminate(ctx,rows,labs,ncol,s)
    print("unit pivots",chosen,"remaining cols",[cols[j+1] for j in left],flush=True)
    if args.rank:
        m=[([row[j] for j in left],lr) for row,lr in zip(rows,labs) if any(row[j] for j in left)]
        print("rank rows",[lr for row,lr in m],flush=True)
        for row,lr in m: print(lr,[str(f) if len(f)<=10 else len(f) for f in row],flush=True)
        fs=[]
        for comb in combinations(m,len(left)):
            D=determinant([row for row,_ in comb])
            if D:
                fs.append(D)
        fs += [r[-1] for r,lab in zip(rows,labs) if isinstance(lab,tuple) and lab[0]<=6]
    else:
        fs=[r[-1]+sum(r[j]*v[cols[j+1]] for j in left) for r in rows]
    if args.ell=="unit" or args.d_unit:
        local_ctx=nmod_mpoly_ctx.get((*names,"ie"),P,"degrevlex")
        ji=[local_ctx.gen(i) for i in range(len(names))]
        fs=[f.compose(*ji) for f in fs]+[(ell if args.ell=="unit" else d).compose(*ji)*local_ctx.gen(len(names))-1]
        names,ctx=local_ctx.names(),local_ctx
        s=ctx.gen(names.index("ps"))
    fs=[f for f in fs if f]
    red=reduce_ff(fs,ctx,units=("ps",),param_pivots=False)
    assert not red["guards"]
    fs=red["polys"]
    guards=[ctx.constant(args.at) if args.at else s]
    variables=[n for i,n in enumerate(names) if any(f.degrees()[i]>0 for f in fs+guards)]
    path=LANE/"scratch"/f"C1_{args.case}_{'rank' if args.rank else 'rows'}_{args.ell}_{args.d_unit}_{args.at}.ms"
    if args.singular:
        from qslib import singular
        # Impose the same unit patch in a separately written Singular input.
        script=singular.ring(P,variables+["invS"])+singular.ideal(fs,variables,P,name="J0")
        if args.at is None:
            script+="J0=J0,invS*ps-1;\n"
        script+="ideal J1=std(J0); print(reduce(1,J1)); print(dim(J1));"
        out=singular.run(script,timeout=args.timeout,script_path=path.with_suffix(".sing"))
        print(out.summary(),out.output.strip(),flush=True)
        if not out.ok: raise SystemExit(3)
        return
    if not fs:
        print("zero residual ideal on the unit patch",flush=True)
        return
    w=msolve.write_input(path,fs,P,variables,guards=guards)
    print("input",w.sha256,flush=True)
    run=msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=args.timeout)
    print(run.summary(),flush=True)
    if not run.answer.ok:
        raise SystemExit(3)
    print("unit",run.answer.is_unit,"vdim",run.answer.vdim(),flush=True)
    if args.rank and not run.answer.is_unit:
        for f in run.answer.basis:
            if len(str(f))<256: print(f)


if __name__=="__main__":
    main()
