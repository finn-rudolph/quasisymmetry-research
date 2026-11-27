# Last updated 2026-11-27 15:28 by X51
"""Divided affine high matrix at the bounded h,g corner."""
from pathlib import Path
import sys
from itertools import combinations
from fractions import Fraction

from flint import nmod_mpoly_ctx, nmod_mat

LANE=Path(__file__).resolve().parent
sys.path[:0]=[str(LANE.parent/n) for n in ("X45","M40")]
from audit import load, parts, P, PIVOTS, LAST
from m40_red import reduce_ff
from qslib import msolve


def matrix():
    names,ctx,rows,om=load()
    v,F,kap,p3,p5,dk,dl,gcoef=parts(names,ctx,rows,om)
    h,g,s=(v[n] for n in ('ph','pg','ps'))
    hi=names.index('ph')
    zero=ctx.constant(0)
    nidx={n:j for j,n in enumerate(names)}

    def at_h(f):
        return ctx.from_dict({e:c for e,c in f.to_dict().items() if not e[hi]})

    def face(f):
        return at_h(gcoef(f))

    q={"e7_5":s}
    comps=[((8,(1,3,0)),"e7_3"),((8,(3,1,0)),"e7_2"),
           ((9,(2,2,1)),"e7_0"),((9,(0,5,0)),"e8_1"),
           ((9,(2,3,0)),"e8_4"),((9,(4,1,0)),"e8_3")]
    for lab,n in comps:
        f=rows[lab]
        der=lambda k:at_h(f.derivative(nidx[k]))
        q[n],rem=divmod(-sum(c*der(k) for k,c in q.items()),der(n))
        assert not rem
    f=rows[LAST]
    q["e7_1"],rem=divmod(-sum(c*at_h(f.derivative(nidx[k])) for k,c in q.items()),30*g)
    assert not rem
    q["e8_3"]-=6*v["e3_3"]*q["e7_1"]
    print("q compensated columns", list(q))

    short=[n for _,n in PIVOTS if n!="e7_5"]
    assert len(short)==11
    e=list(n for n in names if n.startswith("e") and int(n[1])<=5)
    keep=tuple([*e,"ps"])
    high=[n for n in names if n.startswith("e") and int(n[1])>=6]
    at_base=[v[n] if n not in high else zero for n in names]
    a,d=v["e3_0"],v["e3_3"]
    ell=4*d*s-3*a
    X=v["e3_1"]*h+5*v["e3_2"]*h-18*a*s-d-g*s
    alpha=[zero,zero,ctx.constant(1200),-4800*(h+2*s)]
    labs=[l for l in rows if l[0]<10]+["F1","F2","F3","F4"]
    fs=[rows[l] for l in labs[:-4]]+F[:4]
    rows9=[]
    for k,(lab,f) in enumerate(zip(labs,fs)):
        qder=sum(c*f.derivative(nidx[n]) for n,c in q.items())
        residue_q=7680*s*ell if lab=="F4" else zero
        assert face(qder)==residue_q
        if lab in ("F1","F2","F3"):
            print("exact at_h q slope",lab,at_h(qder),flush=True)
        if k<28:
            assert not at_h(qder)
            V=ctx.constant(int(lab==LAST))
            U=gcoef(dl(f),1)
        else:
            j=k-28
            V=gcoef(dk(f),1)/30
            U=-(gcoef(kap*dk(f)-30*g*dl(f),2)+alpha[j]*X)/30
        qh=face((qder-at_h(qder))/h)
        qg=face((at_h(qder)-residue_q)/g)
        if lab=="F4":
            assert qg==-1440*s
        rows9.append([face(f.compose(*at_base)),*[face(f.derivative(nidx[n])) for n in short],
                      face(V),face(U),qh,qg,ctx.constant(7680)*s if lab=="F4" else zero])
    return names, ctx, keep, ["rhs",*short,"V","U","hEta","gEta","lEta"], labs, rows9, face(kap),ell


def modular():
    names,_,keep,cols,labs,rows,k,ell=matrix()
    ctx=nmod_mpoly_ctx.get(keep,P,"degrevlex")
    inds=[names.index(n) for n in keep]

    def convert(f):
        assert not f or all(n in keep or d<=0 for n,d in zip(names,f.degrees()))
        return ctx.from_dict({tuple(e[i] for i in inds):int(c.p)*pow(int(c.q),-1,P)%P
                              for e,c in f.to_dict().items()})

    return ctx, cols, labs, [[convert(f) for f in r] for r in rows],convert(k),convert(ell)


def main():
    ctx,cols,labs,rows,k,ell=modular()
    print("gEta face entries",[(lab,str(row[-2])) for lab,row in zip(labs,rows) if row[-2]],flush=True)
    v=dict(zip(ctx.names(),ctx.gens()))
    d,s=v["e3_3"],v["ps"]
    # Stage 5 gives kappa*s=-60*d*(8*d-1); solve the a row on s!=0.
    j=ctx.names().index("e3_0")
    R=rows[labs.index((5,(0,0,1)))][0]
    assert R.degrees()[j]==1 and R.derivative(j)==-48*s
    cases=[("ordinary",None,False),("L",None,True)]
    cases += [(str(x)+("L" if wall else ""),x,wall)
              for x in [Fraction(0),Fraction(1,8),Fraction(1,24),Fraction(1,32)] for wall in [False,True]]
    for case,value,wall in cases:
        vals={n:(i*11+9)%P for i,n in enumerate(ctx.names())}
        S=vals["ps"]
        D=vals["e3_3"] if value is None else value.numerator*pow(value.denominator,-1,P)%P
        vals["e3_3"]=D
        # k=-120(3a-c-2ds); for generic c choose a from stage 5.
        vals["e3_0"]=(2*D*S+vals["e3_2"]+D*(8*D-1)*pow(2*S,-1,P))*pow(3,-1,P)%P
        if wall:
            vals["e3_0"]=4*D*S*pow(3,-1,P)%P
            vals["e3_2"]=(3*vals["e3_0"]-2*D*S-D*(8*D-1)*pow(2*S,-1,P))%P
        point=[vals[n] for n in ctx.names()]
        assert R(*point)==0 and (ell(*point)==0)==wall
        M=[[int(f(*point)) if f else 0 for f in r[1:]] for r in rows]
        stages=[nmod_mat([r[:i] for r in M],P).rank() for i in [11,12,13,14,15,16]]
        raw_index=list(range(13))+([15] if not wall else [])
        raw=nmod_mat([[r[i] for i in raw_index] for r in M],P).rank()
        print(case,"d",D,"kappa",int(k(*point)),"short/V/U/hEta/gEta/lEta ranks",stages,"undivided rank",raw,flush=True)


if __name__=="__main__":
    main()
