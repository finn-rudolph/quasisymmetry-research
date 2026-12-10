"""Generate packed certificates for the normalized jets from the frozen TStar vector field.

Run at the repository root with swarm/sw run X103 lean/gen/chart_jets.py.
For J_n = Q^(n)/Q store the integer numerator of J_n * den_n * beta^(n-1),
beta = (t*c*d)^4.  Use the same recurrence with v for the barred jets.
The public field tables determine every coefficient. The kernel checks the derivative of
each preceding numerator with the derivation 512*D and checks the component alphabet.
"""
import hashlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "swarm/X103"))
from chart_exact import INV, PROFILE, STATE, TorusRing, chart_terms, evaluate, reader
import certfmt as cf

NAMES = (*STATE, "delta", *PROFILE)
B = 4 * (1 + 256 + 256**2)
PREFIX = ROOT / "lean/QS/Data"
PS = ROOT / "lean/QS/Proofs"


def packed(ring, f, offset, scale=None):
    terms = ring.terms(f)
    if scale is None:
        scale = math.lcm(*(int(c.q) for _, c in terms))
    numer = []
    for m, c in terms:
        e = dict(m)
        digits = [e.get(name, 0) + ((offset >> (8*i)) & 255) for i, name in enumerate(NAMES)]
        assert all(0 <= d < 256 for d in digits)
        assert (c*scale).q == 1
        numer.append((int(c*scale), sum(d << (8*i) for i, d in enumerate(digits))))
    return scale, sorted(numer, key=lambda t:t[1])


def write_data(name, decls):
    source = ('module\n\npublic import QS.Defs.CertCheck\n'
              '\n/-! Packed normalized jet arithmetic from lean/gen/chart_jets.py. -/\n\n'
              '@[expose] public section\n\nnamespace QS.Cert.ChartJet\n\nnoncomputable section\n\n'
              + '\n\n'.join(decls) + '\n\nend\nend QS.Cert.ChartJet\n')
    path = PREFIX / f'{name}.lean'
    assert len(source.encode()) < 2_000_000
    path.write_text(source)
    print(name, len(source), hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)


def write_packed_proofs():
    imports=['public import QS.Proofs.ChartJetPacked']
    body=[]
    for b,tag,j,order in [('false','r',4,6),('true','s',5,5)]:
        for n in range(1,order+1):
            name=f'{tag}{n}'
            head=(f'theorem packed_{name} (k : TStar.Constants ℂ) : Packed k {name} {name}Den {n-1} '
                  f'(ChartRows.ringJet k {b} {n}) := by')
            if n==1:
                body.append(head+f'\n  change eval (chartVal k) [((1 : ℤ), (256 : ℕ)^({j} : ℕ))] = _\n'
                    f'  simp only [eval_cons, eval_nil, Int.cast_one, one_mul, add_zero, mono_unit]\n'
                    f'  simp only [{name}Den, Nat.cast_one, pow_zero, one_mul]\n  rfl')
            else:
                imports.append(f'public import QS.Proofs.ChartJetStep{name.capitalize()}')
                prev=f'{tag}{n-1}'
                step=f'step_{prev}'
                body.append(head+f'\n  exact packed_next k (j := {j}) (d\' := {name}Den) (by decide +kernel) '
                    f'(by decide +kernel) {step} (by decide +kernel) (by decide +kernel) (packed_{prev} k)')
    (PS/'ChartNormalizedJets.lean').write_text('module\n\n'+'\n'.join(imports)+
        '\n\npublic section\n\nnamespace QS.Cert.ChartJet\n\n'+'\n\n'.join(body)+'\n\nend QS.Cert.ChartJet\n')


def main():
    ring = TorusRing(("a", "u", "v", "eta", "delta", *PROFILE))
    tables = reader.cc171.load_tables()
    fields = {k: evaluate(chart_terms(tables["D_" + ("e" if k == "eta" else k)]),ring.env,ring.one)
              for k in STATE}
    full = {**fields, **{inv: -ring.env[inv]**2 * fields[k] for k, inv in INV.items()}}
    partials = [(ring.names.index(k), p) for k, p in full.items()]
    comps = []
    decls = [f'def B : ℕ := {B}']
    checks = []
    for i, (k, f) in enumerate(fields.items()):
        offs = B - 256**i if i < 3 else B
        _, p = packed(ring, f, offs, 512)
        comps.append((i,p))
        decls.append(cf.lean_poly(f'F{i}',p))
        table = 'D_'+('e' if k=='eta' else k)
        scalar = 512*tables[table][0]
        assert scalar.denominator == 1
        checks.append(f'theorem component{i} : checkTable x91Alph {offs} {scalar.numerator} Data.{table} F{i} = true := by decide +kernel')
    decls.append('def comps : List (ℕ × CPoly) := ['+', '.join(f'({i}, F{i})' for i in range(7))+']')
    write_data('ChartJetField',decls)
    for vel,q,order in [('u','r',6),('v','s',5)]:
        j = NAMES.index(vel)
        jet = ring.env[vel]
        den,p = packed(ring,jet,0)
        assert den == 1
        for n in range(1,order+1):
            name = f'{q}{n}'
            cls = [cf.lean_poly(name,p),f'def {name}Den : ℕ := {den}']
            write_data('ChartJet'+name.capitalize(),cls)
            if n==order: break
            jet = ring.normal(sum((jet.derivative(i)*f for i,f in partials),ring.env[vel]*jet))
            dend,pd = packed(ring,jet,n*B)
            assert (512*den) % dend == 0
            fac=512*den//dend
            # Check exactly the target stored in the Lean certificate.
            rhs = {}
            cf.add_terms(rhs,pd,fac)
            cf.add_terms(rhs,[(c,m+B+256**j) for c,m in p],-512)
            assert cf.check_deriv(B,n-1,comps,p,sorted(((c,m) for m,c in rhs.items()),key=lambda t:t[1]))
            new = f'{q}{n+1}'
            proof = ('module\n\npublic import QS.Data.ChartJetField\n'
                     f'public import QS.Data.ChartJet{name.capitalize()}\npublic import QS.Data.ChartJet{new.capitalize()}\n'
                     '\nnamespace QS.Cert.ChartJet\n\n'
                     f'public theorem step_{name} : checkDeriv B {n-1} comps {name}\n'
                     f'    (addP (shiftP {fac} 0 {new}) (shiftP (-512) {B+256**j} {name})) = true := by decide +kernel\n'
                     '\nend QS.Cert.ChartJet\n')
            (PS / f'ChartJetStep{new.capitalize()}.lean').write_text(proof)
            den,p=dend,pd
    proof = ('module\n\npublic import QS.Data.ChartJetField\npublic import QS.Defs.TStarSystem\n'
             'public import QS.Defs.CertTable\n\npublic section\n\nnamespace QS.Cert.ChartJet\n\nopen TStar\n\n'
             +'\n\n'.join(checks)+'\n\nend QS.Cert.ChartJet\n')
    (PS / 'ChartJetComponents.lean').write_text(proof)
    write_packed_proofs()


if __name__=='__main__':
    main()
