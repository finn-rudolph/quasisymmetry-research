"""M177 probe (not a certificate): do the forms 7a and 7b fit M152 alt. 2's route A (M173's largest kind-7 instance)?

Reads scratch/M173/sylv/inputs.json (M173's export, sha256 580393826a... as recorded in
swarm/M173/pilot/gen_sha256.txt), builds the stored forms with the emulation of lean/gen/cert_elim_det.py, checks
them in Python, and writes lean/scratch/M177_routeA.lean (not in git) with kernel checks of:
- form 7a for Res_U(B_3P, B_34) = c1 * R1': the head check and the points w = 1 and w = 531 (of 534);
- form 7b for the closing: P1 = R1', P2 = R2' (primitive eliminants), G1 = W0^5, G2 = W0^7, p = 65521.
Run: swarm/sw run M177 swarm/M177/probe/routeA_probe.py, then
     swarm/sw lean M177 lake env /usr/bin/time -v lean scratch/M177_routeA.lean
"""
import hashlib
import importlib.util
import json
import math
import sys
from functools import reduce
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("ced", ROOT / "lean/gen/cert_elim_det.py")
ced = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ced)

sys.set_int_max_str_digits(0)
INP = ROOT / "scratch/M173/sylv/inputs.json"
digest = hashlib.sha256(INP.read_bytes()).hexdigest()
assert digest.startswith("580393826a"), digest
d = json.loads(INP.read_text())


def cp(row):
    return [(int(c), e) for e, c in enumerate(row) if int(c) != 0]


def prim(R):
    g = reduce(math.gcd, [abs(int(c)) for c in R if int(c)])
    lead = [int(c) for c in R if int(c)][-1]
    g = g if lead > 0 else -g
    return g, [int(c) // g for c in R]


f = [cp(r) for r in d["B"]["3P"]]
out = {}
for key, K in (("34", 12487), ("45", 17807)):
    g = [cp(r) for r in d["B"][key]]
    cont, Rp = prim(d["R"][f"3P_{key}"])
    cert = dict(r=1, f=f, g=g, content=cont, elim=[(c, [i]) for i, c in enumerate(Rp) if c], K=K)
    assert ced.res_head(cert)
    Ds = ced.res_bounds(cert)
    print(key, "bounds", Ds, "content bits", abs(cont).bit_length(), "2-adic", (abs(cont) & -abs(cont)).bit_length() - 1)
    for w in ([1], [Ds[0] - 2]):
        assert ced.res_at(cert, w), (key, w)
    out[key] = (cert, Rp)

R1, R2 = out["34"][1], out["45"][1]
assert R1[:5] == [0] * 5 and R2[:7] == [0] * 7
cop = dict(p=65521, P1=out["34"][0]["elim"], P2=out["45"][0]["elim"], G1=[0] * 5 + [1], G2=[0] * 7 + [1],
           S1=R1[5:], S2=R2[7:])
assert ced.coprime_check(cop)
print("python emulation: 7a at two points and 7b pass")

c34 = out["34"][0]
L = ["module", "", "import QS.Defs.CertElim", "", "open QS.Cert", "", "set_option profiler true",
     "set_option profiler.threshold 100", "", "noncomputable section", ""]


def rescert(name, c):
    fl = ",\n    ".join(ced.cpoly(q) for q in c["f"])
    gl = ",\n    ".join(ced.cpoly(q) for q in c["g"])
    el = ",\n    ".join(f"({ced.zlit(cc)}, [{', '.join(ced.nlit(x) for x in e)}])" for cc, e in c["elim"])
    return (f"def {name} : ResCert where\n  r := 1\n  f := [{fl}]\n  g := [{gl}]\n"
            f"  content := {ced.zlit(c['content'])}\n  elim := [{el}]\n  K := {c['K']}\n")


def elimlit(R):
    return "[" + ",\n    ".join(f"({ced.zlit(cc)}, [{', '.join(ced.nlit(x) for x in e)}])" for cc, e in R) + "]"


L.append(rescert("r34", c34))
L.append("def cop : CoprimeCert where\n  p := 65521\n"
         f"  P1 := r34.elim\n  P2 := {elimlit(cop['P2'])}\n  G1 := {ced.zlist(cop['G1'])}\n"
         f"  G2 := {ced.zlist(cop['G2'])}\n  S1 := {ced.zlist(cop['S1'])}\n  S2 := {ced.zlist(cop['S2'])}\n")
L.append("end\n")
L.append("theorem head34 : resHead r34 = true := by decide +kernel")
L.append("theorem pt1 : resAt r34 [1] = true := by decide +kernel")
L.append(f"theorem pt531 : resAt r34 [{Ds[0] if False else out['34'][0] and ced.res_bounds(c34)[0] - 2}] = true := by decide +kernel")
L.append("theorem closing : coprimeCheck cop = true := by decide +kernel")
L.append("#print axioms closing")
path = ROOT / "lean/scratch/M177_routeA.lean"
path.write_text("\n".join(L) + "\n")
print("wrote", path, path.stat().st_size, "bytes")
