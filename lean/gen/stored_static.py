"""Replay M152's static algebraic reductions starting from the frozen weighted forms.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_static.py
Proposition 3 gives its printed identity on a=1. Lift it homogeneously and carry
that target from the root through the pivot, keep and normalization.
"""
import json
import math

import certfmt
from stored_closings import module_name, reader
from stored_io import ROOT, Modules, ls
from stored_series import packed


def emit(source):
    data=json.loads(source.read_text())
    cls=reader(source)
    ck=cls(source)
    ck.load_inputs()
    ck.make_ring()
    ck.chart_static(data["chart"])
    eqs=ck.residuals()
    base=module_name(source)
    mod=base+"Reduction"
    ns="QS.Cert.Data."+mod
    hd=f"@[expose] public section\n\nnamespace {ns}\n\nopen QS.Cert\nnoncomputable section\n\n"
    paths=[source,source.parents[1]/"check.py",*((source.parent/data["input"]["dir"]/p).resolve() for p in data["input"]["sha256"])]
    mods=Modules(__file__,[str(p.relative_to(ROOT)) for p in paths])
    imports=["QS.Defs.CertBranch"]
    docs=[]
    def integral(n,f):
        d,ts=packed(f)
        docs.append(certfmt.lean_poly(n,ts))
        return d
    order=list(eqs)
    scales={n:packed(f)[0] for n,f in eqs.items()}
    roots=[]
    for k in order:
        w=base+"Weights"+k
        imports.append("QS.Data."+w)
        roots.append("QS.Cert.Data."+w+".cert.form.num")
    hyps=list(data.get("nonzero",{}))
    root_h=[]
    for j,k in enumerate(hyps):
        assert integral("h"+str(j),ck.poly(k))==1
        root_h.append("h"+str(j))
    arity=len(ck.vars)
    docs.append(f"def roots : List CPoly := {ls(roots)}\n\ndef nonzero : List CPoly := {ls(root_h)}")
    body=[f"  let _ ← Branch.requireB (roots.all (Branch.inScope {arity}) && nonzero.all (fun h => Branch.inScope {arity} h && !isNil h))",
          f"  let st : Branch.State := ⟨{arity}+nonzero.length, roots, nonzero.zipIdx {arity}, none⟩"]
    steps=[]
    normalization=None
    for st in data["steps"]:
        op=st["op"]
        if op in ("expect","drop_zero"): continue
        if op=="pivot":
            n=st["eq"]
            coord=ck.vars.index(st["var"])
            initial=eqs[n]*scales[n]
            D=initial.derivative(st["var"])
            rest=initial-D*ck.gen[st["var"]]
            [(powers,coeff)]=list(D.terms())
            assert coeff.q==1 and integral("pivotRhs",-rest)==1
            factors=[(hyps.index(name),int(p)) for name,p in zip(ck.vars,powers,strict=True) if p]
            steps.append(f".pivot {order.index(n)} {coord} 1 ⟨{coeff.p}, {ls(factors)}⟩ pivotRhs")
            order.remove(n)
            m=ck.poly(st.get("unit","1"))
            roc=rest/coeff
            for k in order:
                exp=max(0,eqs[k].degrees()[coord])
                scales[k]*=int(coeff.p)**exp
                eqs[k]=ck.transform(eqs[k],coord,roc,m)
            assert all(ck.poly(k).degrees()[coord]<=0 for k in hyps)
        elif op=="keep":
            kept=[n for n in order if n in st["eqs"]]
            steps.append(f".keep {ls(order.index(n) for n in kept)}")
            order=kept
        elif op=="normalize":
            n=st["var"]
            weights=st["weights"]
            ws=[weights.get(n,0) for n in ck.vars]+[-weights.get(k,0) for k in hyps]
            normalization=(ck.vars.index(n), ws)
            steps.append(f".normalize {ck.vars.index(n)} {hyps.index(n)} {ls(ws)}")
            for k in order: eqs[k]=ck.substitute(eqs[k],n,ck.ctx.constant(1))
        elif op=="identity":
            target=ck.poly(st["target"])
            tden=integral("target",target)
            pairs=[]
            check=ck.ctx.constant(0)
            for k,v in st["cofactors"].items():
                q=ck.poly(v)
                check+=q*eqs[k]
                pairs.append((order.index(k),q*tden/scales[k]))
            assert check==target, (mod,"identity requires chart inverse relations")
            s=math.lcm(*(packed(a)[0] for _,a in pairs))
            refs=[]
            for j,(k,a) in enumerate(pairs):
                assert integral("co"+str(j),a*s)==1
                refs.append(f"(.eq {k}, co{j})")
            leaf=f".identity {s} {ls(refs)}"
            if normalization:
                j,ws=normalization
                weights=ws[:arity]
                weighted=[(list(ex),sum(e*w for e,w in zip(ex,weights,strict=True)),c)
                          for ex,c in target.terms()]
                degree=max(d for ex,d,c in weighted)
                assert weights[j]>0
                lifted={}
                for ex,d,c in weighted:
                    assert ex[j]==0 and (degree-d)%weights[j]==0
                    ex[j]=(degree-d)//weights[j]
                    lifted[tuple(ex)]=c
                root=ck.ctx.from_dict(lifted)
                assert ck.substitute(root,ck.vars[j],ck.ctx.constant(1))==target
                assert integral("rootTarget",root)==tden
                tree=leaf
                for op in reversed(steps):
                    tree=f".step ({op}) ({tree})"
                docs.append(f"def cert : Branch.Certificate :=\n  ⟨{arity}, roots, nonzero, some rootTarget,\n    {tree}⟩")
            else:
                assert not steps
                body.append(f"  return Branch.checkTree ({leaf}) {{ st with target := some target }}")
        else: raise ValueError(op)
    if not normalization:
        docs.append("def replay : Option Bool := do\n"+"\n".join(body))
    label=source.name+" static reduction from its checked weighted forms"
    name="cert" if normalization else "replay"
    mods.write("Data",mod,imports,hd+"\n\n".join(docs)+"\n\nend\n\nend "+ns,f"`{ns}.{name}`",label)
    st=mod+"Accept"
    if normalization:
        ref=f"Cert.Data.{mod}"
        cond=(f"\n  Cert.Branch.check {ref}.cert = true ∧\n  "
              f"Cert.Branch.atOne {j} {ref}.rootTarget = {ref}.target")
        reading="The homogeneous target passes the branch checker at the root and gives the printed target at a=1."
    else:
        cond=f" Cert.Data.{mod}.replay = some true"
        reading="All steps return the closing identity on the resulting state."
    mods.write("Statements",st,["QS.Data."+mod],"@[expose] public section\n\nnamespace QS\n\n"
               f"/-- {label}. {reading} -/\n"
               f"def {st} : Prop :={cond}\n\nend QS",f"`QS.{st}`",label)
    mods.write("Proofs",st,["QS.Statements."+st],f"namespace QS\n\npublic theorem {st}.proof : {st} := by\n"
               f"  unfold {st}\n  decide +kernel\n\nend QS","","")
    mods.register()
    print(mod, len(steps), "branch steps", flush=True)


if __name__=="__main__":
    for source in sorted((ROOT/"swarm/M152/cert").glob("static*.json")):
        emit(source)
