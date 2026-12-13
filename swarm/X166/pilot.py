"""Paired resolutions and held-out checks for the core diagnostic.

Generate with the command in pilot.md. The saved data contain all scalar
scores, convergence comparisons, Gram matrices and field provenance.
"""
import argparse
import json
import sys
import traceback

import trace as torus
import numpy as np
from numpy.polynomial import Polynomial

TRAIN = np.sqrt((np.polynomial.legendre.leggauss(3)[0]+1)/2)
CHECK = np.array([.12, .5, .8, .9, 1., 1.1, 1.2])
RADII = [*TRAIN, *CHECK]


def fit(x, harmonics, poloidal):
    """Fit a smooth disk polynomial of total degree <=5 on one radial interval."""
    coeff = np.zeros((6, harmonics.shape[1]))
    for m in range(6):
        indices = np.where(poloidal==m)[0]
        powers = np.arange(m, 6, 2)
        A = x[:,None]**powers
        coeff[np.ix_(powers, indices)] = np.linalg.lstsq(A, harmonics[:,indices], rcond=None)[0]
    return coeff


def evaluate(coeff, x):
    return (np.asarray(x)[:,None]**np.arange(len(coeff))) @ coeff


def report(data):
    rows = sorted(data["rows"], key=lambda r:r["x"])
    x = np.array([0., *[r["x"] for r in rows]])
    use = np.isin(x, TRAIN)
    assert sum(use)==3
    test = ~use
    E = np.array([data["E0"], *[r["E"] for r in rows]])
    m, _ = np.array(data["modes"]).T
    U = np.array([r["vector"] for r in rows])[use[1:]]
    c = fit(x[use], U, m)
    prediction = np.linalg.norm(evaluate(c, x), axis=1)
    # Alternatives limited to exactly the same three toroidal flux surfaces.
    # Linear interpolation in radius, constant beyond sample range.
    linear = np.interp(x, x[use], E[use])
    # Degree-two polynomial in the flux t = x^2 for the surface RMS.
    scalar = np.maximum(0., Polynomial.fit(x[use]**2, E[use], 2)(x**2))
    # Same three vector samples without the regular-disk powers.
    plain_coeff = np.linalg.solve(np.vander(x[use], N=3, increasing=True), U)
    plain = np.linalg.norm(evaluate(plain_coeff, x), axis=1)
    # Maximum on the fitted interval. All odd powers vanish by angular orthogonality.
    gram = c@c.T
    p2 = np.zeros(11)
    for j in range(6):
        p2[j:j+6] += gram[j]
    if np.any(p2[1::2] != 0):
        raise ValueError("Parity violated")
    P = Polynomial(p2[::2])
    roots = [0., 1.] + [t.real for t in P.deriv().roots() if abs(t.imag)<1e-10 and 0<t.real<1]
    maximum = np.sqrt(np.max(P(np.array(roots))))
    np.testing.assert_allclose(P(x*x), prediction**2, atol=max(E**2)*2e-12, rtol=2e-12)
    inside = x<=1.
    peak = max(E[inside])
    measured = max(E[use])
    fit_rms = np.sqrt(P.integ()(1.))
    contrib = np.sqrt(np.diag(gram)/(1+np.arange(6)))
    train_rms = np.sqrt(np.average(E[use]**2, weights=[5,8,5]))
    result = dict(peak=peak, train_max=measured, predicted_max=maximum,
                  coefficient_norms=contrib.tolist(), weighted_gram=gram.tolist(),
                  train_rms=train_rms, fit_rms=fit_rms)
    for key, value in [("disk", prediction), ("scalar", scalar), ("plain", plain), ("linear", linear)]:
        for mask,suffix in [(test&inside, "inner"), (test&~inside, "outer"), (use,"train")]:
            result[key+"_"+suffix] = float(np.linalg.norm(value[mask]-E[mask])/np.linalg.norm(E[mask]))
        result[key+"_profile"] = value.tolist()
    result["x"] = x.tolist()
    result["E"] = E.tolist()
    return result


def compare(coarse, fine):
    """Return the data needed to audit which claims are stable under refinement."""
    assert coarse["case"]==fine["case"] and coarse["modes"]==fine["modes"]
    r = dict(case=fine["case"], sha256=fine["sha256"])
    r["base"] = report(coarse)
    r["fine"] = report(fine)
    r["axis_values"] = [d["axis"] for d in [coarse,fine]]
    r["iota_values"] = [d["iota"] for d in [coarse,fine]]
    r["axis_E_change"] = abs(fine["E0"]-coarse["E0"])/fine["E0"]
    r["data"] = []
    for a,b in zip(coarse["rows"],fine["rows"],strict=True):
        assert a["x"]==b["x"]
        details = dict(x=b["x"], change_E=abs(a["E"]-b["E"])/b["E"],
                       change_U=np.linalg.norm(np.subtract(a["vector"],b["vector"]))/b["E"],
                       change_iota=abs(a["iota"]-b["iota"]))
        for label, row in [("base",a),("fine",b)]:
            details[label] = {k:v for k,v in row.items() if k!="vector"}
        r["data"].append(details)
    return r


def display(results):
    print("# All results are numerical. Gate by refinement before interpreting individual fields.")
    print("field   E(0)       fit_peak/sample_peak  test_peak/sample_peak"
          "  err_in(disk/plain/scalar/linear)  err_out(d/p/s/l)")
    for d in results:
        a = d["fine"]
        errors = " ".join(f"{a[k+'_'+s]:.4f}" for s in ("inner","outer")
                          for k in ("disk","plain","scalar","linear"))
        print(f"{d['case']:6} {a['E'][0]:.6g} {a['predicted_max']/a['train_max']:.4f} "
              f"{a['peak']/a['train_max']:.4f}   {errors}")
    print("field   max changes in E, U/E, iota, max fine parity, area error, "
          "spectral discrepancy/E, missing energy, missing energy (8,12)")
    for d in results:
        data = d["data"]
        row = [max(abs(e[k]) for e in data) for k in ("change_E","change_U","change_iota")]
        row[0] = max(row[0], d["axis_E_change"])
        row += [max(abs(e["fine"][k]) for e in data) for k in ("parity","Jerr","specErr","tail")]
        row.append(max(1-(e["fine"]["lowU"]/e["fine"]["E"])**2 for e in data))
        print(d['case'], " ".join(f"{v:.4g}" for v in row))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("cases", nargs="*", default=list(torus.CASES))
    parser.add_argument("--out", default="pilot.json")
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()
    path = torus.HERE / args.out
    if path.parent!=torus.HERE or path.suffix!=".json":
        raise ValueError("Use a JSON output in the lane")
    if args.show:
        return display(json.loads(path.read_text()))
    results = []
    kernel = torus.library()
    for name in args.cases:
        base = torus.pilot(kernel, name, False, RADII)
        fine = torus.pilot(kernel, name, True, RADII)
        results.append(compare(base, fine))
    display(results)
    path.write_text(json.dumps(results, allow_nan=False, indent=1)+"\n")
    print("DONE paired resolution test",len(results),"cases")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
