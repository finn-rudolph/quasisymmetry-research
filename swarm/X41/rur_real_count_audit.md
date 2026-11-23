Last updated 2026-11-22 23:37 by X41 (Codex), independent assistant

# Complete independent real-root isolation

The explicit irreducible degree806 polynomial P has exactly34 positive and38 negative real roots, and no zero root. Consequently its reconstructed degree1,612 parameter component has exactly68 real parameter pairs: each positive t root gives two real values g=±sqrt(t), and every rational coordinate function is real there. Negative t gives no real g. The complete constructed count is separately established in `constructed_completeness_audit.md`; this does not count nonzero-offset branches of full Gamma11.

`check_rur_real_intervals.py` uses SymPy's continued-fraction/Descartes isolation with `SYMPY_GROUND_TYPES=python`. It explicitly verifies that the ground arithmetic is native Python integers and calls neither the producer's FLINT VCA routine nor a Sturm-chain routine. Four asymmetric controls check orientation, endpoints, and count conventions. It isolates all positive roots of P and of P(-t), with disjoint rational intervals, then independently evaluates every endpoint using homogeneous native integer Horner arithmetic and checks opposite signs. Irreducibility in characteristic zero guarantees squarefreeness.

The positive isolation completed in33.39seconds. Both signs completed in72.86seconds, with124MB peak combined worker/monitor RSS. The counts agree with the separate FLINT VCA computation. Complete rational intervals and endpoint signs are retained in `runs/check_rur_real_intervals.json`; monitor/resources are in `runs/check_rur_real_intervals.status.json`, and the full log is `runs/check_rur_real_intervals.txt`.

The positive intervals are in `intervals.positive`; all endpoint strings have at most six characters in this initial isolation. The `intervals.negative` entries are positive intervals for P(-t), so negate and reverse their endpoints to obtain intervals for the negative t roots. These intervals are intended for the subsequent exact ellipticity test H(t)<1/4. This audit by itself does not classify those signs.
