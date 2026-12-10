"""Reproduce the X115 row-size checkDeriv pilot (run with swarm/sw run X115)."""

import cert_witness as cw
import certfmt as cf


def components():
    comps = []
    for j, name in enumerate(cw.laurent.CHART):
        scale, terms = cf.encode(cw.S(512, cw.L.field[name]))
        assert scale == 1
        shift = 256**j if j < cf.LAUR else 0
        comps.append((j, [(c, m - shift) for c, m in terms]))
    return comps


def derivative(p, comps):
    acc = cf.deriv_d(cf.B1, 1, comps, p)
    return [(acc[m], m) for m in sorted(acc)]


def pilot():
    (cw.ROOT / "lean/scratch").mkdir(exist_ok=True)
    _, row = cf.encode(cw.R["R1_W12"])
    p = row[:512]
    comps = components()
    q = derivative(p, comps)
    assert cf.check_deriv(cf.B1, 1, comps, p, q)
    assert not cf.check_deriv(cf.B1, 1, comps, p, cw.bump(q))
    products = sum(len(f) * len(cf.deriv_var(cf.B1, 1, j, p)) for j, f in comps)
    print(f"R1 first {len(p)}/{len(row)} terms, {products} products, {len(q)} derivative terms")
    out = ["module", "import QS.Data.CertWitness", "open QS.Cert", "noncomputable section",
           cf.lean_poly("P", p), cf.lean_poly("Q", q),
           "example : checkDeriv Witness.d30_B 1 Witness.d30_comps P Q = true := by decide +kernel"]
    (cw.ROOT / "lean/scratch/X115pilot.lean").write_text("\n\n".join(out) + "\n")


if __name__ == "__main__":
    pilot()
