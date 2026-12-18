# X261 · Statement 13 · Provisional report

**PAUSED for ORCH job 33398643 at `fbed7e3dc0e0e33127720bdc5f5048423bef99fc`.** The
[cluster commands and axiom queries](NOTES.md) use the combined X263
inputs from `3187573` and include the [pole fix](result_2.md) at
`0e78989`. ORCH owns the cluster rerun, package register and main JOBS.
Keep all 290 historical modules until the replacements pass.

## Findings and scope

[Job 33362312](INBOX.md) exhausted 30 million heartbeats during pending
metavariable synthesis at lines 35, 549 and 1762 of the original
`TransverseInvRawNormal`. The unresolved fields in the subsequent proofs
refer to these same missing definitions. Only RawNormal and Pole reported
errors. The new pin gives each affected definition the same local finite
350 million limit as the whole fourth-order solves. Their proof budgets
were already set. All identities, coefficients, guards, imports, proof
bodies and file groupings are unchanged.

| Definitions | Monomials in order | Reason |
| --- | --- | --- |
| `Jet.vN31`, `Jet.coN31`, `Jet.coN22` | 1926, 2380, 1557 | Observed timeouts |
| `Jet.vL22`, `Jet.vR43`, `Jet.coR43` | 1689, 1576, 2020 | Same [field generator](../../lean-pressure/gen/transverse/reduce.py) downstream of RawNormal |
| `gammaMd`, `gammaN` | 913, 786 | The isotropic remainders retain almost all of the 942 and 816 [pole terms](../../lean-pressure/gen/transverse/fixed.py). Both maps use the same local allowance as the pole maps. |
| `signedBaseN`, `signedCoN`, `weightN1` | 883, 580, 1136 | [Frame polynomials](../../lean-pressure/gen/transverse/signjets.py) with 2133, 2134 and 1976 explicit powers over a generic ring, comparable to 2102 and 1812 for the poles |

The downstream changes are preventive. The failed imports blocked those
checks. Expression counts identify similar cases but cannot predict an
exact heartbeat count. The smaller field rows, the direct `Jet.N`
comparison and the existing signed and weighted map budgets are unchanged.
The normal and area solves feed the single `Flow.val_R43` comparison and
`Flow.identity_N`. The other rows supply the isotropic substitution,
signed cancellation and weighted homogenization. No new tables or splits.

## SHA-256 for the six draft rows

```text
3c800cf1dfb41b486d7459cc5fc352735e6f97ebc59b0067dd7f49791b397b45  QS/Data/TransverseInvRawNormal.lean
40d814c708c52bc1adc6ffcc27deff6782196072715b1e8c3b9d605e4ffb98ce  QS/Data/TransverseInvRawArea.lean
eecac24693b550829a2fc0aa7610d15c32bdf4c0802c6cd2e2a4248738c7a0f0  QS/Data/TransverseInvRawR43.lean
73d5dfdf0cdbab6ff8417ba0af4b5063ad69a81cedd62b2c136c60c566a9fb20  QS/Data/TransverseInvIsotropic.lean
fcc35bb39444f420c9f01028bebd62ddc1f55ccd61012923b58ab64062e212e9  QS/Data/TransverseInvSignedForms.lean
8bd78f148adfa40316c181c76bf87b7ed7e5cd3ea577a266b0fe0c204f6567ce  QS/Data/TransverseInvWeights.lean
```

## Targeted static verification

Regeneration matched the pinned sources and [draft rows](REGISTER.md).
Reversing only eleven scoped settings and two map budget changes recovered
the six files at `3187573` byte for byte. The targeted forbidden-construct
scan passed. Reproduce from the checkout root with the report commit present.

```bash
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X261 -c '
import hashlib, os, re, runpy, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0,"lean-pressure/gen")
import transverse as t
with tempfile.TemporaryDirectory() as tmp:
    env=dict(os.environ,TRANSVERSE_OUT=tmp,PYTHONPATH=str(t.SOURCES))
    for prog in ("reduce","correct","signjets","weighted","face"):
        subprocess.run([sys.executable,"-B",t.SOURCES/(prog+".py")],env=env,check=True)
    parts={p.stem[10:]:p.read_text() for p in Path(tmp).glob("Transverse*.lean")}
t.groups={n:g for n,g in t.groups.items() if set(g.split())<=set(parts)}
want={"InvRawNormal","InvRawArea","InvRawR43","InvIsotropic","InvSignedForms","InvWeights"}
files=[]
draft=Path("swarm/X261/REGISTER.md").read_text().splitlines()
for name,src in t.render(parts):
    key=Path(name).stem[10:]
    if key not in want: continue
    want.remove(key)
    assert src.encode()==(t.QS/name).read_bytes()
    rel="QS/"+name
    files.append(rel)
    sha=hashlib.sha256(src.encode()).hexdigest()
    assert any(rel in row and sha in row for row in draft)
    clean=re.sub(r"^set_option maxHeartbeats 350000000 in -- resolve numerals and powers in the complete [^\n]*\n","",src,flags=re.M)
    clean=clean.replace("350000000 in -- map every monomial","3500000 in -- map every monomial")
    assert clean.encode()==subprocess.check_output(["git","show","3187573:lean-pressure/"+rel])
    print(sha,rel)
assert not want
assert not runpy.run_path("lean/check.py")["forbidden"]("lean-pressure",files)'
```

## Proof status

The cluster must still verify the budgets and the axiom lists. No local
Lean, package check, clean build or comparator ran on this resumption.
Frozen files, X263, the vacuum project and all originals are unchanged.
No new GAP, `sorry`, departure from the mathematical argument or proposed
statement change. See [the first report](result_1.md) for the calculation
comparison and deferred cleanup.

`QS.TransverseKernelRigidity.proof` remains unfinished with the five
inherited steps to recheck in the joint run.

* `Fast.Projective.curves` needs the classification of principal curves.
* `Path.no_other` needs the exclusion of smaller directions in the p chart.
* `Path.iso_limit` needs the isotropic limit when p dominates.
* `Path.fast_center` needs the invariant section and passage to the fast point.
* `Path.fast_grading` needs a positive grading retaining an angular coordinate.
