"""Export the original first-exponent rows and their links to frozen closings.

All pivots in these four M155 trees have constant slope. Exact division lifts
each pivoted minor back to a linear combination of its original minor and the
original residue equations. Lean checks these combinations against the frozen
closing inputs; the frozen closing itself supplies the final cofactor identity.
Run from the repository root: swarm/sw run X135 lean/gen/curve_no_pole_i_indicial.py
"""
import hashlib
import math
import re
from pathlib import Path

from certfmt import lit
from stored_closings import module_name, reader
from stored_io import ROOT
from stored_series import packed

CASES = {
    "R1": ("alt1_R1_first_exponent", "c398917b", "35*r^3-70*r^2+4*r-8"),
    "R2": ("alt1_R2_first_exponent", "c398917b", "2*r^3-r^2-r"),
    "S43": ("alt1_R4_3_sqrt_first_exponent", "c398917b", "r-3"),
    "S2": ("alt1_R2_sqrt_first_exponent", "c398917b", ""),
}
PIN = "2eafa3565e9190a410f6d8a0d938417b4181aca135ca475a40ef2b1dc86b1a47"
S2_TARGETS = ["5*r^4-38*r^3+101*r^2-108*r+36", "r-2",
              "(r-3)*(r-2)*(24*r^6-112*r^5+222*r^4-228*r^3+115*r^2-21*r)"]
COMMAND = "swarm/sw run X135 lean/gen/curve_no_pole_i_indicial.py"

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def register(mod, path, source):
    file = ROOT/"lean/STATEMENTS.md"
    key = f"| `QS/Data/{mod}.lean`"
    row = f"{key} | First-exponent rows and pivot lifts | {source.relative_to(ROOT)}; `{COMMAND}` (output sha256 {digest(path)}) | light (brief X135) | draft X135 | — |"
    file.write_text("\n".join([l for l in file.read_text().splitlines() if not l.startswith(key)] + [row])+"\n")

def lean_term(key, names):
    if key.startswith("M:"):
        return ".minor " + key[2:].replace(",", " ")
    return ".lead " + str(names.index(key.split("[")[0]))

def add_scaled(target, factor, terms):
    for key, p in terms.items():
        target[key] = target.get(key, 0) + factor*p

def scalar_expr(key):
    return {"W":"x 24", "W^2 - 1":"(x 24)^2-1", "4*W^2 - 1":"4*(x 24)^2-1"}[key]

def check_case(case, source, target):
    base = module_name(source)
    mod = "CurveNoPoleIForm"+case
    captured = {}
    leaves = []
    class Export(reader(source)):
        def run_steps(self, steps, eqs, hyps, label):
            if label == "root":
                captured.update(eqs)
            return super().run_steps(steps,eqs,hyps,label)
        def unit(self, st, eqs, nonzero, label):
            leaves.append((st,dict(eqs),dict(nonzero)))
    ck = Export(source)
    ck.run()
    names = [s["name"] for s in ck.cert["residuals"]]
    assert len(names)==12 and list(ck.amplitudes)==["AA","UU","WW"]
    pivots = [s for s in ck.cert["steps"] if s["op"]=="pivot"]
    assert all(s.get("unit","1")=="1" and not s.get("strip_units") for s in pivots)
    eqkeys = {k for st,_,_ in leaves for k in st["cofactors"] if not k.startswith(("nonzero:","["))}
    leadkeys = {s["eq"] for s in pivots} | {k for k in eqkeys if not k.startswith("M:")}
    indices = {int(s) for k in eqkeys if k.startswith("M:") for s in k[2:].split(",")}
    matrix, root, scales = {}, {}, {}
    blocks = []
    for i,name in enumerate(names):
        [leadkey] = [s for s in captured if s.startswith(name+"[") and "rho" not in s]
        f = captured[leadkey] if leadkey in leadkeys else ck.poly("0")
        v = captured[name+"[rho]"] if i in indices else ck.poly("0")
        fd,fn = packed(f)
        vd = packed(v)[0]
        grad = [v.derivative(a) for a in ck.amplitudes]
        matrix[i] = grad
        assert sum((b*ck.gen[a] for a,b in zip(ck.amplitudes,grad)),ck.poly("0"))==v
        nums = [packed(b*vd)[1] for b in grad]
        root[leadkey],scales[leadkey] = f,fd
        blocks.append(f"def r{i} : Row := ⟨⟨{lit(fn)}, {fd}⟩, ![{', '.join(lit(n) for n in nums)}], {vd}⟩")
        scales[i] = vd
    blocks.append("def rows : Rows := !["+ ", ".join("r"+str(i) for i in range(12))+"]")
    for key in eqkeys:
        if key.startswith("M:"):
            ijk=list(map(int,key[2:].split(",")))
            root[key] = ck.poly_det([matrix[i] for i in ijk])
            scales[key] = math.prod(scales[i] for i in ijk)
    transforms = []
    one = ck.poly("1")
    def reduce(f):
        cf = {}
        for slot, rhs, h, lift in transforms:
            g = ck.transform(f,slot,-rhs,one)
            q = (g-f)/h
            assert g==f+q*h
            add_scaled(cf,q,lift)
            f=g
        return f,cf
    for s in pivots:
        k,v=s["eq"],s["var"]
        q,co=reduce(root[k])
        co[k]=one
        a=q.derivative(v)
        assert a.is_constant() and a
        transforms.append((ck.vars.index(v),ck.gen[v]-q/a,q,co))
    sources = [source, source.parents[1]/"check.py"]
    for n,v in ck.cert["input"]["sha256"].items():
        path = (source.parent/ck.cert["input"]["dir"]/n).resolve()
        assert digest(path)==v
        sources.append(path)
    frozen_files = [ROOT/"lean"/"QS"/"Data"/f"{base}Closing{i}.lean" for i in range(len(leaves))]
    comment = "\n".join(["-- Generated by lean/gen/curve_no_pole_i_indicial.py."]
              + [f"-- sha256 {p.relative_to(ROOT)} {digest(p)}" for p in sources+frozen_files])
    proof = ["module","",comment,"", f"public import QS.Data.{mod}",f"import QS.Proofs.{base}Closings","",
             "public section", f"namespace QS.CurveNoPoleIProof.Indicial.{case}",
             "open QS.Cert QS.Cert.Data","noncomputable section",""]
    for leaf,(st,eqs,nz) in enumerate(leaves):
        ns = base+"Closing"+str(leaf)
        acc = base+"Closings.proof" + ([".1",".2.1",".2.2"][leaf] if len(leaves)==3 else "")
        keys = [k for k in st["cofactors"] if not k.startswith("nonzero:")]
        guards = [k.removeprefix("nonzero:") for k in st["cofactors"] if k.startswith("nonzero:")]
        def guardlaw(k):
            return {"[W^2 - 1=0]":"(x 24)^2-1", "[4*W^2 - 1=0]":"4*(x 24)^2-1"}[k]
        def small(n, formula):
            pol=ns+"."+n
            # Each monomial has at most one active letter. Printing the exact
            # evaluator expression makes the reduction independent of simp.
            text=(ROOT/"lean"/"QS"/"Data"/(ns+".lean")).read_text()
            chunk=text.split("def "+n+"_0 : CPoly :=",1)[1].split("\ndef ",1)[0]
            ts=[((int(c) if s=="ofNat" else -int(c)-1),int(m)) for s,c,m in re.findall(
                r"Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)",chunk)]
            assert ts
            out="0"
            for c,m in reversed(ts):
                mon="1"
                fac=[]
                for j in range(48):
                    e=(m>>(8*j))&255
                    if e: fac.append(f"x {j}" if e==1 else f"x {j}^{e}")
                for t in reversed(fac): mon=f"{t}*({mon})"
                cstr=f"({c} : ℤ)"
                out=f"({cstr} : ℂ)*({mon}) + ({out})"
            return f"""private theorem value{leaf}_{n} (x : ℕ → ℂ) : eval x {pol} = {formula} := by
  rw [← Cutoff.value_spec x 48 _ (by decide +kernel)]
  change {out} = _
  push_cast
  ring
"""
        eqproof = []
        hs=[]
        for idx,key in enumerate(keys):
            pol = f"{ns}.eq{idx}"
            if key.startswith("["):
                proof += [small("eq"+str(idx),guardlaw(key))]
                hs.append(f"(hg{idx} : {guardlaw(key)} = 0)")
                eqproof.append(f"(value{leaf}_eq{idx} x).trans hg{idx}")
                continue
            f, cof = reduce(root[key])
            assert f == eqs[key], (case,leaf,key)
            cof[key]=cof.get(key,0)+one
            scale = packed(f)[0]
            multipliers={k:p*scale/scales[k] for k,p in cof.items() if p}
            denom=math.lcm(*(packed(p)[0] for p in multipliers.values()))
            cname=f"lift{leaf}_{idx}"
            terms=[f"({lean_term(k,names)}, {lit(packed(p*denom)[1])})" for k,p in multipliers.items()]
            assert f*scale == sum((p*root[k]*scales[k] for k,p in multipliers.items()),ck.poly("0"))
            blocks.append(f"def {cname} : Combination := ⟨{denom}, [{', '.join(terms)}]⟩")
            check=f"check{leaf}_{idx}"
            proof.append(f"private theorem {check} : {cname}.check rows {pol} = true := by decide +kernel\n")
            eqproof.append(f"Combination.zero h hA {check}")
        nzproof=[]
        for idx,key in enumerate(guards):
            form=scalar_expr(key)
            proof += [small("hyp"+str(idx),form)]
            hs.append(f"(hn{idx} : {form} ≠ 0)")
            nzproof.append(f"fun he => hn{idx} ((value{leaf}_hyp{idx} x).symm.trans he)")
        spectral = (target or S2_TARGETS[leaf]).replace("r","(x 28)")
        proof += [small("target",spectral)]
        proof.append(f"""theorem root{leaf} {{x A}} (h : Realizes rows x A) (hA : ∃ i, A i ≠ 0)
    {' '.join(hs)} : {spectral} = 0 := by
  have he := CertBranchSound.proof {ns}.cert {acc} ℂ x
    (by
      simp only [{ns}.cert,List.forall_mem_cons,List.not_mem_nil,false_implies,implies_true,and_true]
      exact {('⟨'+', '.join(eqproof)+'⟩') if len(eqproof)>1 else eqproof[0]})
    (by
      simp only [{ns}.cert,List.forall_mem_cons,List.not_mem_nil,false_implies,implies_true,and_true]
      {('exact '+(('⟨'+', '.join(nzproof)+'⟩') if len(nzproof)>1 else nzproof[0])) if nzproof else ''})
  exact (value{leaf}_target x).symm.trans he
""")
    end = ["end",f"end QS.CurveNoPoleIProof.Indicial.{case}",""]
    text="\n".join(["module","",comment,"","public import QS.Proofs.CurveNoPoleIIndicial","",
                    "@[expose] public section",f"namespace QS.CurveNoPoleIProof.Indicial.{case}",
                    "open QS.Cert","noncomputable section","","\n\n".join(blocks),""]+end)
    path=ROOT/"lean/QS/Data"/(mod+".lean")
    assert len(text.encode())<2_000_000
    path.write_text(text)
    register(mod,path,source)
    (ROOT/"lean/QS/Proofs"/("CurveNoPoleIExponent"+case+".lean")).write_text("\n".join(proof+end))
    print(case,"bytes",path.stat().st_size,flush=True)

if __name__=="__main__":
    assert digest(ROOT/"swarm/M155/check.py")==PIN
    for case,(stem,_,target) in CASES.items():
        check_case(case,ROOT/"swarm/M155/cert"/(stem+".json"),target)
