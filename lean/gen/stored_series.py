"""Freeze all finite M155 and M152 curve coefficient windows with their original chart formulas.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_series.py
The M155 addendum's reader rebuilds both file formats, including the cut on the exact
coordinate after field checks. Its outputs are data. The frozen Lean checker tests them.
"""
import argparse
import json
import re

import certfmt
import cert_place as cp
from stored_closings import reader, module_name, ratio
from stored_io import Modules, ROOT, ls

M155READER = ROOT/"swarm/M155/cert/alt1_R1_finite.json"
INF = 10**9


def packed(f):
    return certfmt.encode({e:ratio(c) for e,c in f.terms()},depth=0)


def inv_window(s):
    coeffs = [f"({cp.integer(s.v+i)}, {cp.poly(*packed(f))})" for i,f in enumerate(s.c) if f]
    order = "none" if s.pr>=INF else f"some {cp.integer(s.pr)}"
    return "⟨"+ls(coeffs)+", "+order+"⟩"


def series_proof(mod):
    st = mod + "Accept"
    if mod.startswith("M152CurveIiFullSeries"):
        # The two branch certificates have definitionally identical curve windows.
        sibling = st.replace("CurveIiFull", "CurveIiAlt2")
        return (f"namespace QS\n\npublic theorem {st}.proof : {st} :=\n"
                f"  {sibling}.proof\n\nend QS", ["QS.Proofs." + sibling])
    if mod == "M152CurveIiAlt2SeriesFieldU":
        base = "M152CurveIiAlt2Series"
        proof = f"""namespace QS

public theorem {st}.proof : {st} := by
  unfold {st} Cert.Place.checkField
  rw [Cert.Place.SeriesReplay.compute_of_prepared Cert.Data.{base}.uField
    Cert.Place.{base}ReplayContext.ctx Cert.Place.{base}ReplayContext.prepared,
    Cert.Place.{base}ReplayFieldU.residualChecked]
  decide +kernel

end QS"""
        return proof, ["QS.Proofs."+base+"ReplayFieldU"]
    if mod == "M152CurveIiAlt2SeriesDv":
        replay = "M152CurveIiAlt2SeriesReplayResidualDv"
        return (f"namespace QS\n\npublic theorem {st}.proof : {st} := by\n"
                f"  apply Cert.Place.SeriesReplay.accept Cert.Data.{mod}.cert _ _\n"
                f"    Cert.Place.M152CurveIiAlt2SeriesReplayContext.prepared\n"
                f"    Cert.Place.{replay}.residualChecked\n"
                f"  decide +kernel\n\nend QS", ["QS.Proofs." + replay])
    from series_replay import REPLAYED
    if mod in REPLAYED:
        return (f"namespace QS\n\npublic theorem {st}.proof : {st} :=\n"
                f"  Cert.Place.{mod}Replay.accepted\n\nend QS", ["QS.Proofs." + mod + "Replay"])
    limit = ""
    if mod == "M152CurveIiAlt2SeriesDe":
        limit = ("-- The measured unsegmented curve expansion exceeds the default kernel limit.\n"
                 "set_option maxHeartbeats 16000000 in\n")
    return (f"namespace QS\n\n{limit}public theorem {st}.proof : {st} := by\n"
            f"  unfold {st}\n  decide +kernel\n\nend QS", [])


def write_accept(mods,mod,imports,cond,label):
    st=mod+"Accept"
    mods.write("Statements",st,imports,"@[expose] public section\n\nnamespace QS\n\n"
               f"/-- {label}. The frozen checker verifies the stated coefficient window. -/\n"
               f"def {st} : Prop :=\n  {cond}\n\nend QS",f"`QS.{st}`",label)
    proof, proof_imports = series_proof(mod)
    mods.write("Proofs",st,["QS.Statements."+st],proof,"","",proof_imports=proof_imports)


def emit(source,check,eqs,cut,field_orders,preinv):
    cert=check.cert
    chart=cert["chart"]
    names=check.vars
    base=module_name(source)+"Series"
    files=[source,M155READER.parents[1]/"check.py"]
    files += [(source.parent/cert["input"]["dir"]/f).resolve() for f in cert["input"]["sha256"]]
    mods=Modules(__file__,[str(p.relative_to(ROOT)) for p in files])
    fields=cp.canonical()
    ns="QS.Cert.Data."+base
    hd=(f"@[expose] public section\n\nnamespace {ns}\n\nopen QS.Cert.Place\nnoncomputable section\n\n"
        f"-- {source.name}. Coefficient alphabet: {', '.join(names)}.\n\n")
    end="\n\nend\n\nend "+ns
    ds=[f"def inputs : List Window := {ls(cp.series_window(s,names) for s in chart['series'].values())}"]
    e=cp.Expressions(names,chart["uniformizer"],chart["series"],"chart")
    ds.append(f"def speed : Expr := {e.translate(chart['D_uniformizer'])}")
    # Record the uncut t field equation at exactly the order read by the source addendum.
    t_order=field_orders["t"]
    def bind_chart(e, cuts, original=False):
        for n,rhs in chart["define"]:
            if original and n not in ("t","w","x","l","a","c","d","ci","di","ti","sigma","u","v","e"):
                continue
            if n in ("ci","di","ti"):
                arg=n[0]
                definition=f"(.inv {e.env[arg]} {inv_window(preinv[n] if original else check.env[n])})"
                sym=e.prefix+"_"+n
                e.defs.append(f"def {sym} : Expr := {definition}")
                e.env[n]=sym
                continue
            if "A" in re.findall(r"[A-Za-z_]+", rhs) and "A" not in e.env:
                e.bind("A",fields["A"])
            # These coordinates already have certified reciprocal windows in the chart.
            rhs=rhs.replace("D(c)/c","D(c)*ci").replace("D(d)/d","D(d)*di")
            e.bind(n,rhs,cuts.get(n))
    pre=cp.Expressions(names,chart["uniformizer"],chart["series"],"pre")
    bind_chart(pre,{},True)
    field_vars = ["t"] if chart.get("jets") == "twisted" else list(field_orders)
    for y in field_vars:
        pre.bind("D_"+y,fields["D_"+y])
    ds += pre.defs
    field_expr=pre.translate("D(t) - D_t")
    bind_chart(e,cut)
    tw=chart.get("jets")=="twisted"
    if tw:
        e.bind("sigma","dl*t+2*(c-d)")
        for j in range(1,cp.JETS+1):
            for side,minus,arg in [("C","true","c"),("E","false","d")]:
                e.env[side+str(j)]=f"(.twist {minus} {j} {e.env['sigma']} {e.env[arg]})"
        e.env["T1"]=e.translate("D(t)")
        e.env["A1"]=e.translate("D(a)")
    else:
        # Required in the M152 true-jet source alphabet when a first jet occurs.
        e.env["r1"]=e.env["u"]
        e.env["s1"]=e.env["v"]
        for y in ("a","v","e"):
            e.bind("D_"+y,fields["D_"+y])
    ds+=e.defs
    alphabet=cp.RES if tw else cp.SRC
    images=[]
    for x in alphabet:
        if x in e.env or x in names:
            images.append(e.translate(x))
        else:
            # M155 clearings check independence from u,v,e and the inverse letters.
            # M152 row sources have no T1 or A1. Missing slots are audited below.
            images.append("(.coeff .zero)")
    ds.append("def images : List Expr := "+ls(images))
    ds.append(f"""def series (r : Expr) (lo : ℤ) (expected : List Poly) : SeriesCert where
  arity := {len(names)}
  inputs := inputs
  speed := speed
  residual := r
  first := lo
  expected := expected""")
    ds.append(f"def tField : SeriesCert := series {field_expr} 0 []")
    for y in field_vars:
        if y != "t":
            field_expr = pre.translate("D("+y+") - D_"+y)
            ds.append(f"def {y}Field : SeriesCert := series {field_expr} 0 []")
    mods.write("Data",base,["QS.Defs.CertStoredChart"],hd+"\n\n".join(ds)+end,
               f"`{ns}.series`, `{ns}.images`, and chart inputs",source.name+" finite chart and field precision")
    order="none" if t_order==INF else f"(some {cp.integer(t_order)})"
    write_accept(mods,base+"FieldT",["QS.Data."+base],f"Cert.Place.checkField .curve Cert.Data.{base}.tField {order} = true",
                 source.name+" field equation for t")
    for y in field_vars:
        if y != "t":
            pr=field_orders[y]
            bound="none" if pr==INF else f"(some {cp.integer(pr)})"
            write_accept(mods,base+"Field"+y.upper(),["QS.Data."+base],f"Cert.Place.checkField .curve Cert.Data.{base}.{y}Field {bound} = true",
                         source.name+" field equation for "+y)
    for r in cert["residuals"]:
        n=r["name"]
        mod=base+n.replace("_","")
        imports=["QS.Data."+base]
        if tw or n.startswith("R"):
            target="M155Clearing"+n.replace("_","")
            imports.append("QS.Data."+target)
            attr="result" if tw else "source"
            expression=f"(chartPolynomial images QS.Cert.Data.{target}.cert.{attr})"
            if not tw:
                used={cp.SRC[j] for exp in cp.jet_source(n) for j,a in enumerate(exp) if a}
                assert used <= set(e.env) | set(names)
        else:
            expression=e.translate(r["expr"])
        lo,hi=r["orders"]
        docs, expected=[],[]
        for i in range(lo,hi+1):
            f=eqs[f"{n}[{i}]"]
            sym="coeff"+str(i-lo)
            den,terms=packed(f)
            docs.append(certfmt.lean_poly(sym+"Num",terms))
            docs.append(f"def {sym} : Poly := ⟨{sym}Num, {den}⟩")
            expected.append(sym)
        scope="QS.Cert.Data."+mod
        docs.append(f"def cert : SeriesCert := {ns}.series {expression} {cp.integer(lo)} {ls(expected)}")
        label=f"{source.name}, {n} coefficients from {lo} to {hi}"
        hd_row=hd.replace("namespace "+ns,"namespace "+scope)+f"open {ns}\n\n"
        mods.write("Data",mod,imports,hd_row+"\n\n".join(docs)+end.replace(ns,scope),f"`{scope}.cert`",label)
        write_accept(mods,mod,["QS.Data."+mod],f"Cert.Place.checkSeries .curve Cert.Data.{mod}.cert = true",label)
    mods.register()
    print(base,"residuals",len(cert["residuals"]),"cut",cut,"field orders",field_orders,flush=True)


def convert(source):
    orders={}
    preinv={}
    cut={}
    class Export(reader(M155READER)):
        def chart_laurent(self, chart, cut=None, quiet=False):
            if cut:
                cuts.update(cut)
            ans=super().chart_laurent(chart,cut,quiet)
            if not cut:
                preinv.update({n:s for n,s in self.env.items() if n in ("ci","di","ti")})
            return ans
        def say(self,*args):
            s=" ".join(map(str,args))
            m=re.match(r"field identity D\(([a-z])\) - D_\1: (.*)$",s)
            if m:
                pr=re.fullmatch(r"zero through p\^(-?\d+)",m[2])
                orders[m[1]]=int(pr[1])+1 if pr else INF
            return super().say(*args)
        def run_steps(self,steps,eqs,nonzero,label):
            assert label=="root"
            emit(source,self,eqs,cuts,orders,preinv)
    cuts=cut
    Export(source).run()


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("names",nargs="*")
    args=ap.parse_args()
    choices=[*(ROOT/"swarm/M155/cert").glob("*finite*.json"),*(ROOT/"swarm/M152/cert").glob("curve_ii*.json")]
    for p in sorted(choices):
        if not args.names or p.stem in args.names:
            convert(p)
