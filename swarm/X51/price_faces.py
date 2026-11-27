# Last updated 2026-11-27 15:28 by X51
"""Selected generator-level boundary decompositions for D3 at 65521."""
from pathlib import Path
import hashlib
import pickle

from flint import nmod_mpoly_ctx, nmod_mat
from qslib import singular

LANE = Path(__file__).resolve().parent
P = 65521
H, S = 12345, 34567


def projections(path, is_q):
    raw = path.read_bytes()
    print(path.name, "sha256", hashlib.sha256(raw).hexdigest(), flush=True)
    data = pickle.loads(raw)
    names = data["names"]
    core = data["core_vars"] if is_q else [n for n in names if n not in data["params"]]
    params = ("ph","pg","ps") if is_q else ("t","u","v")
    indices = [names.index(n) for n in [*core,*params]]
    ctx = nmod_mpoly_ctx.get([*core,"hh","gg","ss"],P,"degrevlex")
    rows = data["core"] if is_q else data["polys"]

    def coefficient(c):
        return int(c.numerator)*pow(int(c.denominator),-1,P)%P

    return core, ctx, [
        ctx.from_dict({tuple(e[i] for i in indices):coefficient(c) for e,c in f.items()})
        for f in rows
    ]


def boundary(ctx, rows, weights, at, before=False):
    n = len(weights)
    image = list(ctx.gens()[:n])+[ctx.constant(x) if x is not None else v
                                  for x,v in zip(at,ctx.gens()[n:])]

    def top(f):
        if not f:
            return f
        exponents = f.to_dict()
        score = lambda e: sum(ej*wj for ej,wj in zip(e,weights))
        d = max(map(score,exponents))
        return ctx.from_dict({m:c for m,c in exponents.items() if score(m)==d})

    if before:
        return [a for f in rows if (a:=top(f).compose(*image))]
    return [a for f in rows if (a:=top(f.compose(*image)))]


def finite_face(ctx, rows, h, s):
    images = [*ctx.gens()[:5],ctx.constant(h),ctx.constant(0),ctx.constant(s)]
    return [a for f in rows if (a:=f.compose(*images))]


def report(tag, ctx, rows, point=None, chart=None):
    vs = ctx.names()[:5]
    if chart is not None:
        image=list(ctx.gens())
        image[chart]=ctx.constant(1)
        rows=[f.compose(*image) for f in rows]
        # Keep the fixed coordinate to record the components with their ambient labels.
        rows.append(ctx.gen(chart)-1)
    rows=[f for f in rows if f]
    script = 'LIB "primdec.lib";\n' + singular.ring(P, vs)
    script += singular.ideal(rows, vs, P, name="II")
    script += """
option(redSB);
ideal JJ=std(II);
list qq=minAssGTZ(JJ);
int i; int j;
ideal pp;
for(i=1;i<=size(qq);i++){
  pp=std(qq[i]);
  print("component "+string(i)+" dimension "+string(dim(pp))+" rows "+string(size(pp)));
  for(j=1;j<=size(pp);j++){if(size(pp[j])<12){print(pp[j]);}}
}
"""
    script += singular.emit("dimension","dim(JJ)")
    script += singular.emit("components","size(qq)")
    answer = singular.run(script, timeout=70, script_path=LANE/"scratch"/(tag+".sing"))
    print(tag, answer.summary(), flush=True)
    if not answer.ok:
        raise SystemExit(3)
    print(answer.output.strip(), flush=True)
    if point is not None:
        imgs=[ctx.constant(x) for x in [*point,0,0,0]]
        failed=sum(bool(f.compose(*imgs)) for f in rows)
        print("F-end test point", point, "violated rows", failed, flush=True)


def first_columns(ctx,rows,weights,point):
    coefficients=[]
    for f in rows:
        top=max(sum(a*b for a,b in zip(e,weights)) for e in f.monoms())
        top_form=ctx.from_dict({e:c for e,c in f.to_dict().items() if sum(a*b for a,b in zip(e,weights))==top})
        next_form=ctx.from_dict({e:c for e,c in f.to_dict().items() if sum(a*b for a,b in zip(e,weights))==top-1})
        get=lambda a:int(a(*point,H,0,S))
        coefficients.append([*[get(top_form.derivative(j)) for j in range(5)],get(next_form),get(top_form.derivative(6))])
    for j in range(5):
        if not point[j]:
            continue
        boundary=[row[:j]+row[j+1:5] for row in coefficients]
        transverse=[row+[c[5]] for row,c in zip(boundary,coefficients)]
        both=[row+[c[6]] for row,c in zip(transverse,coefficients)]
        print("incident chart",ctx.names()[j],"ranks top, +tau, +tau+g",
              [nmod_mat(m,P).rank() for m in (boundary,transverse,both)],flush=True)


def main():
    p = LANE.parent
    models = {"EC9": p/"M79/scratch/tmp/evencore_q.pkl",
              "W11": p/"M88/scratch/gen3/core3_65521.pkl"}
    for name,path in models.items():
        core,ctx,rows=projections(path,name=="EC9")
        print(name, core, flush=True)
        if name=="EC9":
            w=(1,2,1,1,3)
            point=(1,0,0,(-5*H*H*pow(3,-1,P)-1)%P,0)
        else:
            w=(2,1,3,2,2)
            point=(1,0,0,P-1,(5*H*H*pow(3,-1,P)+1)%P)
        f=boundary(ctx,rows,w,(H,0,S))
        report(name+"_B_specialized",ctx,f,point)
        if name=="W11":
            report(name+"_B_weighted_then_specialized",ctx,boundary(ctx,rows,w,(H,0,S),True),point)
            mixed=[a for f0 in rows if (a:=f0.compose(*ctx.gens()[:5],ctx.constant(H),ctx.gen(6),ctx.constant(S)))]
            first_columns(ctx,mixed,w,point)
            sum_ni=-pow(26588,-1,P)%P
            sample=(7,1,-sum_ni*pow(14243,-1,P)%P,(sum_ni-7)%P,11)
            print("B twisted chart sample",sample,flush=True)
            first_columns(ctx,mixed,w,sample)
            for j in range(5):
                report(name+"_B_chart_"+core[j],ctx,f,chart=j)
        report(name+"_C2b",ctx,boundary(ctx,rows,w,(0,0,S)))
        report(name+"_D",ctx,finite_face(ctx,rows,H,0))
        # h -> infinity, g -> 0, s fixed and finite jet. Clear h by the
        # generic h degree after fixing s, then specialize g=0.
        zero=ctx.constant(0)
        f=[f.compose(*ctx.gens()[:7],ctx.constant(S)) for f in rows]
        tips=boundary(ctx,f,(0,0,0,0,0,1,0,0),(None,0,S),True)
        tips=[value.compose(*ctx.gens()[:5],ctx.constant(1),zero,ctx.constant(S))
              for value in tips]
        report(name+"_E_hinf",ctx,tips)
        joint=boundary(ctx,f,(*w,1,0,0),(None,0,S),True)
        joint=[value.compose(*ctx.gens()[:5],ctx.constant(1),zero,ctx.constant(S)) for value in joint]
        report(name+"_E_hinf_joint",ctx,joint)


if __name__=="__main__":
    main()
