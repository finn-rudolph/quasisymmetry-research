"""Materialize the individual frozen polynomial operations in mixed M152/M155 transcripts.

SW_CORES=12-15 SW_MEM_GB=6 swarm/sw run X106 lean/gen/stored_transitions.py
The default reproduces the published R1 finite data. Pass a certificate stem to select a different transcript.
Each pivot uses its actual defining equation and compares every substituted equation and
guard to the source output, including stripping by named units. Elimination steps use the
separate CertElim files. Formal exponent/semigroup arguments are outside these checks.
"""
import argparse
import inspect
import json
import math
import sys
from fractions import Fraction

import certfmt
from stored_closings import module_name, reader
from stored_io import ROOT, Modules, ls
from stored_series import packed


class Group:
    def __init__(self, mod, mods):
        self.mod,self.mods = mod,mods
        self.docs,self.names,self.tests = [],{},[]
    def poly(self,f):
        d,terms=packed(f)
        key=tuple(terms)
        if key not in self.names:
            name="p"+str(len(self.names))
            chunks=[]
            for i in range(0,len(terms),160):
                n=name+"b"+str(i//160)
                self.docs.append(f"def {n} : CPoly := {certfmt.lit(terms[i:i+160])}")
                chunks.append(n)
            self.docs.append(f"def {name} : CPoly := {ls(chunks)}.flatten")
            self.names[key]=name
        return d,self.names[key]
    def integer(self,f):
        d,n=self.poly(f)
        assert d==1
        return n
    def add(self,label,body):
        n="step"+str(len(self.tests))
        self.docs.append(f"-- {label.rstrip()}\ndef {n} : Bool :=\n  "+body)
        self.tests.append(n)
    def save(self,src):
        ns="QS.Cert.Data."+self.mod
        hd=f"@[expose] public section\n\nnamespace {ns}\n\nopen QS.Cert.Branch\nnoncomputable section\n\n"
        end="\n\nend\n\nend "+ns
        imports=["QS.Defs.CertStoredSteps"]
        batch=[]
        size=0
        chunk=0
        for d in self.docs:
            if batch and size+len(d)>950000:
                n=self.mod+"Part"+str(chunk)
                self.mods.write("Data",n,imports,hd+"\n\n".join(batch)+end,f"`{ns}` polynomial inputs",src)
                imports=["QS.Data."+n]
                batch=[]
                chunk+=1
                size=0
            batch.append(d)
            size+=len(d)
        self.mods.write("Data",self.mod,imports,hd+"\n\n".join(batch)+end,f"`{ns}.step0` and subsequent checks",src)
        st=self.mod+"Accept"
        tests=[f"Cert.Data.{self.mod}.{n} = true" for n in self.tests]
        self.mods.write("Statements",st,["QS.Data."+self.mod],"@[expose] public section\n\nnamespace QS\n\n"
                        f"/-- {src}. All listed frozen polynomial checks accept. -/\ndef {st} : Prop :=\n  "+
                        " ∧\n  ".join(tests)+"\n\nend QS",f"`QS.{st}`",src)
        lemmas=[f"private theorem ok{i} : {t} := by decide +kernel" for i,t in enumerate(tests)]
        pf="ok0" if len(tests)==1 else "⟨"+", ".join("ok"+str(i) for i in range(len(tests)))+"⟩"
        self.mods.write("Proofs",st,["QS.Statements."+st],"namespace QS\n\n"+"\n\n".join(lemmas)+
                        f"\n\npublic theorem {st}.proof : {st} := {pf}\n\nend QS","","")
        print(self.mod,len(tests),flush=True)


def transfer(out,ck,st,eq,hyps,label):
    names=ck.vars
    op=st["op"]
    one=ck.ctx.constant(1)
    def state(rows,hs=hyps):
        h=ls(f"({out.poly(v)[1]}, {names.index(iv) if iv in names else len(names)})" for v,iv in hs.values())
        arity=len(names)+int(any(iv not in names for _,iv in hs.values()))
        return f"(⟨{arity}, {ls(rows)}, {h}, none⟩ : State)"
    def unit(f):
        [(e,c)]=list(f.terms())
        pairs=[]
        for n,k in zip(names,e,strict=True):
            if k:
                assert hyps[n][0]==ck.gen[n]
                pairs.append((list(hyps).index(n),int(k)))
        return Fraction(str(c)),pairs
    if op=="pivot":
        x,n=st["var"],st["eq"]
        j=names.index(x)
        ds,p=out.poly(eq[n])
        D=ds*eq[n].derivative(x)
        m=ck.poly(st.get("unit","1"))
        c=(D/m).leading_coefficient()
        b=D*ck.gen[x]-ds*eq[n]
        bn,dn=out.integer(b),out.integer(D)
        coef,ps=unit(D)
        assert coef.denominator==1
        rows=[]
        inputs=[(h,st.get("strip_units",False)) for k,h in eq.items() if k!=n]
        inputs.extend((h,False) for h,_ in hyps.values())
        for h,strip in inputs:
            df,fn=out.poly(h)
            image=ck.transform(h,j,-b/c,m)
            post=ck.strip(image,ck.units(hyps)) if strip else image
            dq,qn=out.poly(post)
            multiple=one if not image else image/post
            multiple*=df*c**max(0,h.degrees()[j])/dq
            a,factors=unit(multiple)
            rows.append(f"({fn}, {a.denominator}, ⟨{a.numerator}, {ls(factors)}⟩, {qn})")
        code=(f"let st := {state([p])}\n  (applyStep st (.pivot 0 {j} 1 ⟨{coef.numerator}, {ls(ps)}⟩ {bn})).isSome &&\n  "
              f"({ls(rows)} : List PivotRow).all (checkPivotRow st {j} {dn} {bn})")
    elif op=="lincomb":
        val=ck.ctx.constant(0)
        pairs=[]
        for n,t in st["terms"]:
            a=ck.poly(t)
            d,p=out.poly(eq[n])
            val+=a*eq[n]
            pairs.append((a/d,p))
        dv,v=out.poly(val)
        s=math.lcm(*(packed(a*dv)[0] for a,_ in pairs))
        ps=[f"({out.integer(a*dv*s)}, {n})" for a,n in pairs]
        code=f"checkCombination {s} {v} {ls(ps)}"
    elif op=="divide":
        f=eq[st["eq"]]
        factor=one
        a=Fraction(1)
        ps=[]
        if "by" in st:
            factor=ck.poly(st["by"])
            a,ps=unit(factor)
        else:
            for k,power in st["by_nonzero"]:
                h=hyps[k][0]
                factor*=h**power
                a/=out.poly(h)[0]**power
                ps.append((list(hyps).index(k),power))
        df,fn=out.poly(f)
        dq,qn=out.poly(f/factor)
        a*=Fraction(df,dq)
        code=f"(applyStep {state([fn])} (.divide 0 {a.denominator} ⟨{a.numerator}, {ls(ps)}⟩ {qn})).isSome"
    elif op=="reduce":
        h=eq[st["mod"]]
        dh,hn=out.poly(h)
        tests=[]
        for n,text in st["remainders"].items():
            df,fn=out.poly(eq[n])
            r=ck.poly(text)
            q=(eq[n]-r)/h
            a,b=q*df/dh,r*df
            s=math.lcm(packed(a)[0],packed(b)[0])
            tests.append(f"(applyStep {state([fn,hn])} (.reduce 0 1 {s} {out.integer(a*s)} {out.integer(b*s)})).isSome")
        code=" &&\n  ".join(tests)
    elif op=="define":
        j=names.index(st["var"])
        db,bn=out.poly(ck.poly(st["expr"]))
        a,ps=unit(ck.poly(st.get("unit","1"))*db)
        assert a.denominator==1
        code=(f"let initial := {state([out.poly(f)[1] for f in eq.values()])}\n  "
              f"initial.eqs.all (fun f => degreeAt {j} f == 0) && initial.hyps.all (fun h => degreeAt {j} h.1 == 0) &&\n  "
              f"(applyStep initial (.define ⟨{a.numerator}, {ls(ps)}⟩ {bn})).isSome")
    elif op=="split" and st["kind"]=="factors":
        df,fn=out.poly(eq[st["eq"]])
        acc=one
        args=[]
        for t,power in st["factors"]:
            h=ck.poly(t)
            dh,p=out.poly(h)
            acc*=(h*dh)**power
            args.append(f"({p},{power})")
        scalar=eq[st["eq"]]*df/acc
        assert scalar.is_constant()
        a=scalar.leading_coefficient()
        code=f"checkFactors {state([fn])} 0 {a.q} ({a.p}) {ls(args)}"
    elif op=="split" and st["kind"]=="zero_nonzero":
        p=out.poly(ck.poly(st["poly"]))[1]
        code=f"inScope {len(names)} {p} && !isNil {p}"
    elif op=="normalize" or (op=="split" and st["kind"] in ("normalize","dilation")):
        x=st["var"]
        local=dict(hyps)
        if x not in local: local[x]=(ck.gen[x],None)
        ws={k:Fraction(t) for k,t in st["weights"].items()}
        for h,iv in local.values():
            w={sum(ws.get(v,0)*int(k) for v,k in zip(names,e,strict=True)) for e,_ in h.terms()}
            assert len(w)==1
            weight=-w.pop()
            if iv in ws: assert ws[iv]==weight
            ws[iv]=weight
        weights=[ws.get(n,0) for n in names]+([ws[None]] if None in ws else [])
        kg=math.lcm(*(Fraction(t).denominator for t in weights))
        rows=[]
        outputs=[]
        for f in eq.values():
            df,p=out.poly(f)
            rows.append(p)
            outputs.append(out.integer(ck.substitute(f*df,x,one)))
        code=(f"(applyStep {state(rows,local)} (.normalize {names.index(x)} {list(local).index(x)} {ls(int(t*kg) for t in weights)})).any "
              f"(fun next => next.eqs == {ls(outputs)})")
    elif op=="expect":
        d,p=out.poly(eq[st["eq"]])
        e,q=out.poly(ck.poly(st["value"]))
        code=f"checkCombination {e} {p} [([(Int.ofNat {d},0)], {q})]"
    elif op=="expect_zero":
        code=ls(out.poly(eq[n])[1] for n in st["eqs"])+".all isNil"
    else: raise ValueError((op,st.get("kind")))
    out.add(label,code)


def convert(source):
    cls=reader(source)
    data=json.loads(source.read_text())
    paths=[source,source.parents[1]/"check.py",*((source.parent/data["input"]["dir"]/k).resolve() for k in data["input"]["sha256"])]
    mods=Modules(__file__,[str(p.relative_to(ROOT)) for p in paths])
    groups={}
    base=module_name(source)
    lines,start=inspect.getsourcelines(cls.run_steps)
    at=start+next(i for i,l in enumerate(lines) if l.strip()=='op = st["op"]')
    kinds={"pivot":"Pivots","lincomb":"Linear","reduce":"Reductions","divide":"Divisions","define":"Definitions",
           "normalize":"Normalizations","split":"Splits","expect":"Expectations","expect_zero":"Expectations"}
    def line(frame,e,arg):
        if e=="line" and frame.f_lineno==at:
            env=frame.f_locals
            st=env["st"]
            op=st["op"]
            if op=="divide" and st["eq"] in ("RUY3PY34","RUY3PY45"):
                return line  # stored_univ.py checks the high-degree divisions in form 7b.
            if op in kinds:
                family=kinds[op]
                if family not in groups: groups[family]=Group(base+family,mods)
                label=f"{source.name} {env['label']} {op} "+str(st.get("eq",st.get("var",st.get("name",""))))
                transfer(groups[family],env["self"],st,env["eqs"],env["nonzero"],label)
        return line
    def calls(frame,e,arg):
        return line if frame.f_code is cls.run_steps.__code__ else None
    sys.settrace(calls)
    try:
        cls(source).run()
    finally:
        sys.settrace(None)
    for k,g in groups.items(): g.save(source.name+" "+k)
    mods.register()


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("names",nargs="*",default=["alt1_R1_finite"])
    args=ap.parse_args()
    paths=[*(ROOT/"swarm/M152/cert").glob("curve*.json"),*(ROOT/"swarm/M155/cert").glob("*first_exponent.json"),
           ROOT/"swarm/M155/cert/alt1_R1_finite.json"]
    by_name={p.stem:p for p in paths}
    for name in args.names:
        if name not in by_name: ap.error("unknown transcript: "+name)
        convert(by_name[name])
