"""Replay stored finite coefficient trees with integer pivots and explicit unit divisions.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_trees.py
A root receives the numerators of the same finite windows that checkSeries checks.
The original steps use rational equations and strip unit factors implicitly. In the
frozen tree an explicit division checks each stripped unit used in the transfer.
"""
import argparse
import json
import math
from fractions import Fraction

from flint import fmpq
import certfmt
from stored_closings import module_name, ratio, reader
from stored_io import Modules, ROOT, ls
from stored_series import M155READER, packed

FILES=["alt1_R2_sqrt_finite_W0p1","alt1_R2_sqrt_finite_W0m1","alt1_R2_finite",
       "alt1_R2_sqrt_finite_W2ne1","alt1_R4_3_sqrt_finite","alt3_finite"]


def canon(f):
    den=1
    common=0
    for _,c in f.terms():
        den=math.lcm(den,int(c.q))
        common=math.gcd(common,int(c.p))
    scale=fmpq(den,common or 1)
    return f*scale


class TreeWriter:
    def __init__(self, check, source, eqs, nonzero):
        self.ck=check
        self.source=source
        self.base=module_name(source)
        self.mod=self.base+"Tree"
        self.paths=[source,source.parents[1]/"check.py",*((source.parent/check.cert["input"]["dir"]/p).resolve()
                    for p in check.cert["input"]["sha256"])]
        self.mods=Modules(__file__,[str(p.relative_to(ROOT)) for p in self.paths])
        self.ns="QS.Cert.Data."+self.mod
        self.hd=f"@[expose] public section\n\nnamespace {self.ns}\n\nopen QS.Cert\nnoncomputable section\n\n"
        self.end="\n\nend\n\nend "+self.ns
        self.blocks=[]
        self.cpolys={}
        self.poly_count=0
        self.node_count=0
        self.imports=["QS.Defs.CertBranch"]
        self.names=list(eqs)
        self.arity=check.vars.index(next(iter(nonzero.values()))[1])
        assert all(check.vars[self.arity+j]==iv for j,(_,iv) in enumerate(nonzero.values()))
        self.initial_nonzero=[self.pol(h) for h,_ in nonzero.values()]
        self.data_roots=[]
        for r in check.cert["residuals"]:
            n=r["name"]
            s=self.base+"Series"+n.replace("_","")
            self.imports.append("QS.Data."+s)
            lo,hi=r["orders"]
            self.data_roots += [f"{n}[{i}]" for i in range(lo,hi+1)]
        assert self.names==self.data_roots
        # In every such root an inverse symbol is fresh and is outside every input coefficient.
        self.hyp_indices={n:i for i,n in enumerate(nonzero)}
        self.root_arity=self.arity

    def pol(self,f):
        d,ts=packed(f)
        assert d==1, "expected integer polynomial"
        k=tuple(ts)
        if k in self.cpolys:
            return self.cpolys[k]
        sym="p"+str(self.poly_count)
        self.poly_count+=1
        chunks=[]
        for i in range(0,len(ts),192):
            bm=sym+"b"+str(i//192)
            self.blocks.append(f"def {bm} : CPoly := {certfmt.lit(ts[i:i+192])}")
            chunks.append(bm)
        self.blocks.append(f"def {sym} : CPoly := {ls(chunks)}.flatten")
        self.cpolys[k]=sym
        return sym

    def step_node(self,definition):
        n="node"+str(self.node_count)
        self.node_count+=1
        self.blocks.append(f"def {n} : Branch.Tree := {definition}")
        return n

    def denom(self,h,hs):
        """Factor a signed rational monomial using the currently named unit coordinates."""
        [(e,c)]=list(h.terms())
        factors=[]
        for name,k in zip(self.ck.vars,e,strict=True):
            if k:
                assert name in hs and hs[name][0]==self.ck.gen[name], (name,h)
                factors.append((list(hs).index(name),k))
        return int(c.q), f"⟨{int(c.p)}, {ls(factors)}⟩"

    def reconcile(self,ops,name,target,actual,hyps):
        f=actual[name]
        if f==target:
            return
        assert target, name
        factor=f/target
        assert f==factor*target
        scale,den=self.denom(factor,hyps)
        ops.append(f".divide {list(actual).index(name)} {scale} {den} {self.pol(target)}")
        actual[name]=target

    def tree(self,steps,orig,actual,hyps,slots):
        ck=self.ck
        ops=[]
        def keep(selected):
            selected=[n for n in actual if n in selected]
            if len(selected)!=len(actual):
                indices=[list(actual).index(n) for n in selected]
                ops.append(f".keep {ls(indices)}")
                for n in list(actual):
                    if n not in selected: del actual[n]
        for st in steps:
            op=st["op"]
            if op in ("expect","expect_zero"):
                continue
            if op=="drop_zero":
                keep([n for n,f in actual.items() if f])
                continue
            if op=="keep":
                keep(st["eqs"])
                continue
            if op=="pivot":
                n,x=st["eq"],st["var"]
                i=ck.vars.index(x)
                known=orig.pop(n)
                target=canon(known)
                if target.derivative(x).leading_coefficient()<0:
                    target=-target
                self.reconcile(ops,n,target,actual,hyps)
                m=ck.poly(st.get("unit","1"))
                D=target.derivative(x)
                b=D*ck.gen[x]-target
                s,den=self.denom(D,hyps)
                assert s==1
                ops.append(f".pivot {list(actual).index(n)} {i} 1 {den} {self.pol(b)}")
                del actual[n]
                slope=known.derivative(x)
                unit_co=slope/m
                assert unit_co.is_constant()
                roc=(known-slope*ck.gen[x])/unit_co
                units=ck.units(hyps)
                for k,f in list(actual.items()):
                    raw=ck.transform(orig[k],i,roc,m)
                    actual[k]=ck.transform(f,i,-b,D)
                    o=ck.strip(raw,units) if st.get("strip_units") else raw
                    orig[k]=o
                    if raw!=o:
                        self.reconcile(ops,k,canon(o),actual,hyps)
                # After pivotForm, the frozen checker allocates a new inverse for each changed
                # hypothesis. These stored charts pivot with D constant when a hypothesis changes.
                for k,(h,iv) in list(hyps.items()):
                    if h.degrees()[i]>0:
                        assert D.is_constant() and m==1
                        hnew=ck.transform(h,i,roc,m)
                        assert ck.transform(h,i,-b,D)==hnew, (k,x,D)
                        hyps[k]=(hnew,iv)
                        slots[iv]=max([self.arity-1,*slots.values()])+1
                continue
            if op=="divide":
                n=st["eq"]
                fac=ck.poly(st["by"]) if "by" in st else ck.ctx.constant(1)
                for k,e in st.get("by_nonzero",[]):
                    fac*=hyps[k][0]**e
                orig[n]=orig[n]/fac
                if n in actual:
                    self.reconcile(ops,n,canon(orig[n]),actual,hyps)
                continue
            if op=="lincomb":
                n=st["name"]
                result=ck.ctx.constant(0)
                pairs=[]
                for key,t in st["terms"]:
                    a=ck.poly(t)
                    self.reconcile(ops,key,canon(orig[key]),actual,hyps)
                    result+=a*orig[key]
                    pairs.append((list(actual).index(key),a*(orig[key]/actual[key])))
                orig[n]=result
                target=canon(result)
                factor=target/result if result else ck.ctx.constant(1)
                muls=[(j,a*factor) for j,a in pairs]
                den=math.lcm(*(packed(a)[0] for j,a in muls))
                refs=[f"({j}, {self.pol(a*den)})" for j,a in muls]
                ops.append(f".lincomb {den} {self.pol(target)} {ls(refs)}")
                actual[n]=target
                continue
            if op=="reduce":
                k=st["mod"]
                for n,rtxt in st["remainders"].items():
                    if n not in actual: continue
                    r=ck.poly(rtxt)
                    f=actual[n]
                    scale=f/orig[n] if orig[n] else ck.ctx.constant(1)
                    rsc=r*scale
                    q=(f-rsc)/actual[k]
                    den=math.lcm(packed(q)[0],packed(rsc)[0])
                    ops.append(f".reduce {list(actual).index(n)} {list(actual).index(k)} {den} {self.pol(q*den)} {self.pol(rsc*den)}")
                    actual[n]=rsc*den
                    orig[n]=r
                continue
            if op=="split":
                kind=st["kind"]
                if kind=="factors":
                    n=st["eq"]
                    self.reconcile(ops,n,canon(orig[n]),actual,hyps)
                    prod=ck.ctx.constant(1)
                    factors,children=[],[]
                    for (txt,power),steps1 in zip(st["factors"],st["branches"],strict=True):
                        h=ck.poly(txt)
                        hi=canon(h)
                        prod*=hi**power
                        k=f"[{txt}=0]"
                        factors.append(f"({self.pol(hi)}, {power})")
                        children.append(self.tree(steps1,orig|{k:h},actual|{k:hi},dict(hyps),dict(slots)))
                    coeff=actual[n]/prod
                    assert coeff.is_constant()
                    c=coeff.leading_coefficient()
                    node=self.step_node(f".factors {list(actual).index(n)} {c.q} ({c.p}) {ls(factors)} {ls(children)}")
                elif kind=="zero_nonzero":
                    k,iv=st["poly"],st["inverse"]
                    h=ck.poly(k)
                    j=max([self.arity-1,*slots.values()])+1
                    n="["+k+"=0]"
                    z=self.tree(st["zero"],orig|{n:h},actual|{n:h},dict(hyps),dict(slots))
                    nz=self.tree(st["nonzero"],dict(orig),dict(actual),hyps|{k:(h,iv)},slots|{iv:j})
                    node=self.step_node(f".zeroNonzero {self.pol(h)} {z} {nz}")
                else:
                    raise ValueError(kind)
                break
            if op=="unit":
                refs=[]
                for k,t in st["cofactors"].items():
                    co=ck.poly(t)
                    if k.startswith("nonzero:"):
                        key=k.split(":",1)[1]
                        ref=f".hyp {list(hyps).index(key)}"
                    else:
                        self.reconcile(ops,k,canon(orig[k]),actual,hyps)
                        co*=orig[k]/actual[k]
                        ref=f".eq {list(actual).index(k)}"
                    refs.append((ref,co))
                den=math.lcm(*(packed(a)[0] for k,a in refs))
                # Inverse coordinates newly allocated at a split or by a pivot may differ
                # from the symbolic names in the source. Relabel only the terminal multipliers.
                def cofactor(a):
                    ds={}
                    for ex,c in a.terms():
                        ex2=[0]*max([len(ck.vars),*(j+1 for j in slots.values())])
                        for idx,k in enumerate(ex):
                            ex2[slots.get(ck.vars[idx],idx)] += k
                        ds[tuple(ex2)]=ratio(c)*den
                    sd,ts=certfmt.encode(ds,depth=0)
                    assert sd==1
                    nm="co"+str(self.poly_count)
                    self.poly_count+=1
                    self.blocks.append(certfmt.lean_poly(nm,ts))
                    return nm
                cf=[f"({k}, {cofactor(a)})" for k,a in refs]
                node=self.step_node(f".unit {den} {ls(cf)}")
                break
            raise ValueError(op)
        else:
            raise ValueError("no closing instruction")
        for op in reversed(ops):
            node=self.step_node(f".step ({op}) {node}")
        return node

    def write(self,steps,eqs,hyps):
        ck=self.ck
        # Omit just those root rows never named by any stored proof instruction.
        def referenced(t):
            if isinstance(t,dict):
                for k,v in t.items():
                    yield k
                    yield from referenced(v)
            elif isinstance(t,list):
                for v in t:
                    yield from referenced(v)
            elif isinstance(t,str): yield t
        used=set(referenced(steps))
        actual={n:f*packed(f)[0] for n,f in eqs.items() if n in used}
        orig={n:eqs[n] for n in actual}
        indices=[self.names.index(n) for n in actual]
        slots={iv:ck.vars.index(iv) for _,iv in hyps.values()}
        root=self.tree(steps,orig,actual,dict(hyps),slots)
        root=self.step_node(f".step (.keep {ls(indices)}) {root}")
        rows=[f"(QS.Cert.Data.{self.base}Series{r['name'].replace('_','')}.cert.expected.map Place.Poly.num)"
              for r in ck.cert["residuals"]]
        self.blocks.append(f"""def cert : Branch.Certificate where
  arity := {self.root_arity}
  equations := {ls(rows)}.flatten
  nonzero := {ls(self.initial_nonzero)}
  target := none
  tree := {root}""")
        imports=self.imports.copy()
        batch=[]
        i=0
        for b in self.blocks:
            if batch and sum(map(len,batch))+len(b)>1000000:
                part=self.mod+"Part"+str(i)
                self.mods.write("Data",part,imports,self.hd+"\n\n".join(batch)+self.end,
                                f"`{self.ns}` finite tree data",self.source.name)
                imports=["QS.Data."+part]
                i+=1
                batch=[]
            batch.append(b)
        self.mods.write("Data",self.mod,imports,self.hd+"\n\n".join(batch)+self.end,f"`{self.ns}.cert`",self.source.name)
        st=self.mod+"Accept"
        self.mods.write("Statements",st,["QS.Data."+self.mod],"@[expose] public section\n\nnamespace QS\n\n"
                        f"/-- {self.source.name}. The full finite tree closes on the stored series coefficients. -/\n"
                        f"def {st} : Prop := Cert.Branch.check Cert.Data.{self.mod}.cert = true\n\nend QS",f"`QS.{st}`",self.source.name)
        options=("-- This frozen 166- or 671-node finite tree exceeded the default kernel budget.\n"
                 "set_option maxRecDepth 32000 in\n"
                 "-- Allow the closed pivot and cofactor checks to finish on the cluster.\n"
                 "set_option maxHeartbeats 12000000 in\n"
                 if self.mod in ("M155Alt1R43SqrtFiniteTree","M155Alt3FiniteTree") else "")
        self.mods.write("Proofs",st,["QS.Statements."+st],f"namespace QS\n\n{options}public theorem {st}.proof : {st} := by\n"
                        f"  unfold {st}\n  decide +kernel\n\nend QS","","")
        self.mods.register()
        print(self.mod,self.node_count,"tree nodes",flush=True)


def convert(source):
    class Export(reader(M155READER)):
        def run_steps(self,steps,eqs,nonzero,label):
            assert label=="root"
            TreeWriter(self,source,eqs,nonzero).write(steps,eqs,nonzero)
    Export(source).run()


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("names",nargs="*",choices=None)
    args=ap.parse_args()
    for s in args.names or FILES:
        assert s in FILES
        convert(M155READER.parent/(s+".json"))
