Last updated 2026-11-22 23:42 by X41 (Codex), independent assistant

# Complete independent real-root isolation

The explicit irreducible degree806 polynomial P has exactly34 positive and38 negative real roots, and no zero root. Consequently its reconstructed degree1,612 parameter component has exactly68 real parameter pairs: each positive t root gives two real values g=±sqrt(t), and every rational coordinate function is real there. Negative t gives no real g. The complete constructed count is separately established in `constructed_completeness_audit.md`; this does not count nonzero-offset branches of full Gamma11.

`check_rur_real_intervals.py` uses SymPy's continued-fraction/Descartes isolation with `SYMPY_GROUND_TYPES=python`. It explicitly verifies that the ground arithmetic is native Python integers and calls neither the producer's FLINT VCA routine nor a Sturm-chain routine. Four asymmetric controls check orientation, endpoints, and count conventions. It isolates all positive roots of P and of P(-t), with disjoint rational intervals, then independently evaluates every endpoint using homogeneous native integer Horner arithmetic and checks opposite signs. Irreducibility in characteristic zero guarantees squarefreeness.

The positive isolation completed in33.39seconds. Both signs completed in72.86seconds, with124MB peak combined worker/monitor RSS. The counts agree with the separate FLINT VCA computation. Complete rational intervals and endpoint signs are retained in `runs/check_rur_real_intervals.json`; monitor/resources are in `runs/check_rur_real_intervals.status.json`, and the full log is `runs/check_rur_real_intervals.txt`.

The positive intervals are in `intervals.positive`; all endpoint strings have at most six characters in this initial isolation. The `intervals.negative` entries are positive intervals for P(-t), so negate and reverse their endpoints to obtain intervals for the negative t roots.

## Independent exact ellipticity classification

`check_rur_elliptic.py` independently proves that19 positive roots have H(t)<1/4 and15 have H(t)>1/4. Hence exactly38 of the68 real reconstructed parameter pairs satisfy g(g-4h)>0; the other30 do not. No equality case occurs.

The checker uses only native Python integer/Fraction arithmetic. It reconstructs the exact coordinate scaling H=N_H/p'=n_H/D from the retained rational coefficients and primitive P. Each narrow interval supplied by the Arb calculation is independently certified by opposite signs of P at its endpoints, with outward integer rounding, and matched uniquely to one of the34 complete rational intervals from the independent Descartes isolation. All34 roots are covered once.

It then evaluates D and D-4*n_H on each whole interval by exact outward-rounded integer interval Horner arithmetic with scale2^2048. Both signs are separated from zero. Their equal-sign condition proves(1-4H)>0, and multiplying by positive t gives the elliptic inequality. Neither Arb's evaluator nor its root-containment assertion is used in this replay. The recorded interval endpoints, integer bounds, signs, source hashes, and scale allow exact reproduction.

Evidence: `runs/check_rur_elliptic.json.gz`, PASS in24.00seconds/36MB, with all34 interval certificates. The deliberately altered classification is rejected in `runs/check_rur_elliptic_fault.txt`. The conclusion remains restricted to the now completely counted constructed family; any additional nonzero-offset full-Gamma points remain separate.
