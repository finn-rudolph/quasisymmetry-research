"""Pack identities of polynomials over Q as sums of products of integer CPolys.

SW_CORES=12-15 SW_MEM_GB=4 swarm/sw run X106 lean/gen/stored_sums.py
M160 C2 uses the stored lifts at indeterminate g. M164 uses the stored
steps 1–4 of G_cert.
"""
import argparse
import json
import math
import sys

from certfmt import encode, lean_poly
from stored_closings import ratio
from stored_io import Modules, ROOT, ls


def write_sums(mods, mod, identities, alphabet, source):
    """Each original pair (a,b) represents a*b. Clear a common denominator per identity."""
    poly_names = {}
    decls = []
    def named(p):
        key = tuple(p)
        if key not in poly_names:
            n = "p"+str(len(decls))
            poly_names[key] = n
            decls.append(lean_poly(n, p))
        return poly_names[key]
    def terms(f):
        return encode({e:ratio(c) for e,c in f.terms()}, depth=0)
    names = []
    for i, (label, products) in enumerate(identities):
        # An identically zero input polynomial is a legitimate summand. An empty list is
        # not sufficient to document an identity, so always retain the original products.
        encoded = [(terms(a), terms(b)) for a,b in products]
        den = math.lcm(*(d*e for (d,_),(e,_) in encoded))
        pairs = [(named([(c*(den//(d*e)),m) for c,m in a]), named(b)) for (d,a),(e,b) in encoded]
        n = "sum"+str(i)
        names.append(n)
        decls.append(f"-- {label}\ndef {n} : List (CPoly × CPoly) := {ls('('+a+', '+b+')' for a,b in pairs)}")
    ns = "QS.Cert.Data."+mod
    hd = (f"@[expose] public section\n\nnamespace {ns}\n\nnoncomputable section\n\n"
          f"-- Variables in base-256 digit order: {', '.join(alphabet)}.\n\n")
    end = "\n\nend\n\nend "+ns
    mods.write("Data",mod,["QS.Defs.CertCheck"],hd+"\n\n".join(decls)+end, f"`{ns}.sum0` and subsequent sums",source)
    st = mod + "Accept"
    conds = [f"Cert.checkSum Cert.Data.{mod}.{s} = true" for s in names]
    mods.write("Statements",st,["QS.Data."+mod],"@[expose] public section\n\nnamespace QS\n\n"
               f"/-- {source}. All listed polynomial sums vanish. -/\ndef {st} : Prop :=\n  "+
               " ∧\n  ".join(conds)+"\n\nend QS",f"`QS.{st}`",source)
    pf = "⟨"+", ".join("sum"+str(i) for i in range(len(conds)))+"⟩" if len(conds)>1 else "sum0"
    mods.write("Proofs",st,["QS.Statements."+st],"namespace QS\n\n"+"\n\n".join(
        f"private theorem sum{i} : {c} := by decide +kernel" for i,c in enumerate(conds))+
        f"\n\npublic theorem {st}.proof : {st} := {pf}\n\nend QS","","")
    print(mod, len(conds), flush=True)


def boundary():
    from stored_c3 import SOURCES, sources, verify_rows
    from lifts import RG
    verify_rows()
    mods = Modules(__file__, [p for p in SOURCES if not any(s in p for s in ["minors", "gen_sha256", "state_ranks"])])
    b,_ = sources()
    syz = json.loads((ROOT/"swarm/M160/n0/lifts9.json").read_text())
    ids = []
    for i, rel in enumerate(syz):
        indices = sorted({r[0] for r in rel})
        assert max(indices) < 9
        pairs = [(RG.from_dict({tuple(row[1:-1]):row[-1] for row in rel if row[0]==j}), b[j]) for j in indices]
        assert sum((a*f for a,f in pairs), RG.constant(0)) == 0
        ids.append((f"C2 lift {i}, row indices {indices}", pairs))
    write_sums(mods,"NZeroC2Lifts",ids,RG.names(),"M160 n0/lifts9.json, all five nine-row boundary syzygies")
    mods.register()


def axis():
    from collections import defaultdict
    from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx
    from stored_c3 import SOURCES, generators, verify_rows
    verify_rows()
    paths=["swarm/M160/n0/axis9.py",*[p for p in SOURCES if any(s in p for s in
          ["verify9","C3.txt","res_L45","generators.py","own.py","common.py"])]]
    mods=Modules(__file__,paths)
    remaining=[v for v in generators.own.PROF if v not in ("omF","lFG")]
    ctx=fmpq_mpoly_ctx.get(("t","c","d",*remaining))
    matrix=[]
    rhs=[]
    for i in range(9):
        row=[fmpq(0)]*3
        coeffs=defaultdict(fmpq)
        for (t,c,d,a,u,v,e,*profile),co in generators.data(i):
            hp=generators.DEGREES[i]-a-u-v-2*e
            prof=dict(zip(generators.own.PROF,profile,strict=True))
            co*=4**prof.pop("omF")
            ell=prof.pop("lFG")
            co*=(-2)**ell
            prof["omG"]+=ell
            if hp==0 and not any(prof.values()):
                if u+v+e==1:
                    row[0]+=v*co
                    row[1]+=e*co
                if u+v+e==2:
                    row[2]+=(-1)**v*co
            if hp==1 and u+v+e==0:
                powers=(t-generators.UNITS[i//3]+4,c+3,d+3,*(prof[n] for n in remaining))
                assert min(powers)>=0
                coeffs[powers]+=co
        matrix.append(row)
        rhs.append(ctx.from_dict(dict(coeffs)))
    piv=[0,3,6]
    inv=fmpq_mat([matrix[j] for j in piv]).inv()
    tangent=[-sum((inv[i,j]*rhs[k] for j,k in enumerate(piv)),ctx.constant(0)) for i in range(3)]
    transcript=(ROOT/"swarm/M160/n0/verify9.txt").read_text().splitlines()
    assert "normalization (tcd)^4; derivatives of (v0,e0,s0) "+" ".join(map(str,tangent)) in transcript
    ids=[]
    for i in range(9):
        pairs=[(ctx.constant(1),rhs[i]),*((ctx.constant(a),t) for a,t in zip(matrix[i],tangent,strict=True))]
        ids.append((f"C7 row {i}, (tcd)^4 normalization",pairs))
    write_sums(mods,"NZeroC7Axis",ids,ctx.names(),"M160 n0/axis9.py and verify9.txt, nine first-h remainders")
    mods.register()


def centre():
    sys.path.insert(0, str(ROOT/"swarm/M164/cert"))
    from polyparse import CTX, parse
    files = ["swarm/M164/brief/census8.txt", "swarm/M164/cert/G_cert.py","swarm/M164/cert/G_cert.txt",
             "swarm/M164/cert/polyparse.py","swarm/M164/cert/phi.txt"]
    mods = Modules(__file__,files)
    assert mods.hashes[files[0]] == "1564fa6902d726986ae6a369c1036d2f8b629d2bdbb633887f40003a987b907d"
    P = {s:parse(t) for s,t in (l.split(" ",1) for l in (ROOT/files[0]).read_text().splitlines())}
    u,v,z,r = CTX.gens()
    zero,one = CTX.constant(0),CTX.constant(1)
    w = v*v-4*r*v+2*(r*r+1)
    sub = [r*v,v,(4*r*r+2)*v-2*r*(r*r+1),r]
    conics = []
    for k,p in P.items():
        f = p.compose(*sub)
        q,rem = divmod(f,w)
        assert not rem
        conics.append((k,[(one,f),(-q,w)]))
    write_sums(mods,"M164ConicRows",conics,CTX.names(),"M164 G_cert step 1, eight row restrictions to the conic")
    def coeff(f,j):
        return CTX.from_dict({(e[0],e[1],0,e[3]):c for e,c in f.terms() if e[2]==j})
    H = P["H30"]
    alpha,beta,gamma = [coeff(H,j) for j in [2,1,0]]
    assert alpha == -16*(r*r-1)**2/3
    parts, divs = {}, []
    for k in ["W30","W31","H41"]:
        d = int(P[k].degrees()[2])-1
        f = alpha**d * P[k]
        # The exact pseudo-remainder in z (FLINT's multivariate divmod depends on the term order).
        rem = P[k]
        for j in range(d+1,1,-1):
            rem = alpha*rem-coeff(rem,j)*z**(j-2)*H
        A,B = coeff(rem,1),coeff(rem,0)
        q = (f-rem)/H
        parts[k] = A,B
        divs.append((k, [(alpha**d,P[k]),(-q,H),(-A,z),(-one,B)]))
    fac=(r*r-1)**3*(r*v-u)
    a,b = parts["W31"]
    ap,bp=a/fac,b/fac
    divs.extend([("Q31 coefficient of z",[(one,a),(-fac,ap)]),("Q31 constant coefficient",[(one,b),(-fac,bp)])])
    write_sums(mods,"M164RowDivision",divs,CTX.names(),"M164 G_cert step 2, pseudo-remainders in z and Q31 factors")
    norms, ids = {}, []
    for k,(A,B) in [("N30",parts["W30"]),("N41",parts["H41"]),("N31",(ap,bp))]:
        L = A*z+B
        norm = alpha*B**2-beta*A*B+gamma*A**2
        norms[k] = norm
        ids.append((k,[(one,norm),(-A*A,H),(L,alpha*L-2*alpha*B+beta*A)]))
    a41,b41=parts["H41"]
    M=ap*b41-a41*bp
    ids.append(("M31_41",[(one,M),(-ap,a41*z+b41),(a41,ap*z+bp)]))
    write_sums(mods,"M164Norms",ids,CTX.names(),"M164 G_cert step 3, three norm identities and M31_41")
    per_line, qs = [], []
    for k in ["N30","N41"]:
        f = norms[k].compose(r*v,v,z,r)
        q,rem = divmod(f,w)
        assert not rem
        per_line.append((k,[(one,f),(-q,w)]))
        qs.append(q.subs({"r":5}))
    write_sums(mods,"M164LineDivision",per_line,CTX.names(),"M164 G_cert step 4, divisibility by w on u = rv")
    from stored_elim import run_gcd
    run_gcd(mods,"M164LineGCD", qs, "M164 G_cert step 4, residual quotients at r=5")
    mods.register()


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family",choices=["C2","C7","M164"])
    args=parser.parse_args()
    if args.family in (None,"C2"):
        boundary()
    if args.family in (None,"C7"):
        axis()
    if args.family in (None,"M164"):
        centre()
