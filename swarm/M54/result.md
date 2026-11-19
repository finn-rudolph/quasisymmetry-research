Last updated 2026-11-19 10:42 by M54 (Claude Opus 5.5)

# M54 result: (AX)(ii-b) on the line 16 h0 + g0 = 0, exact over Q (round 8)

Brief: `MISSION.md`. Statement and proof: `theorem.md`. Lab notebook: `NOTES.md`. Rerun: `run_all.sh`.

## Status

Done. (AX)(ii-b) on the line g0 = -16 h0 is exact over Q at nominal stage 10, for every complex h0 != 0. With M31
Theorem 1 (off the line, stage 9), (AX)(ii-b) is now exact over Q for ALL (h0, g0) with g0 != 0, at stage 10.
Unrefereed. M31's cluster route (job LD, 29623469) is not needed for this; this route is independent of it. No cluster
request was made; none is pending.

## Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | **Reduction.** At every common zero of the 50 raw stage-10 conditions on the line (qexp; s0 = 0, n_2 = 0) with h0 s_1 != 0, M31's five LD polynomials E1, E2, F3, F4, F5 (`swarm/M31/cluster/lineD_system.json`) vanish. M31's referee had asked for this certificate before LD could give a LEMMA. | **exact**: straight-line certificate (404 steps; guards h0, s1v; claims = M31's strings). Checked by M31's two checkers (flint; Singular with the full output read); two faults rejected by both. The raw dump is byte-identical to M31's. Pivots: rational * h0^a for s2..nr7; rational * s1^b h0^a for a3..a6 | `reduce_ld.py`, `slp_check.py`, `runs/red_LD.slp`, `runs/red_LD.check.txt`, `runs/iib_A_L10.json` |
| 2 | **Theorem.** s0 = 0, n_2 = 0, g0 = -16 h0, h0 != 0 complex: every stage-10 jet has s_1 = 0, and then nr_3 = ni_3 = 0 by M31 Theorem 1'. The stage <= 9 part of the dump equals the dump of Theorem 1' | **exact**, unrefereed. Two certificates D_k(t) = sum C_{k,i} F_i in Q[t, a2v, nr3, s1v, tt], column orders degasc_rev and rev: deg D 310 and 323, 34340 and 58805 non-zero cofactor coefficients of at most 3596 / 3711 bits. gcd(D_1, D_2) = t^7. Each identity checked by flint and by the Singular verifier, which parses M31's original strings itself. Faults detected (3 in the cofactors, 1 in M31's file) | `theorem.md`, `runs/LD.D.json`, `runs/m31LD.*` |
| 3 | **Second engine on slices.** M50's e50 (Cartesian residuals, own c-jet elimination) at (h, -16h, 0) with n_2 = 0 gives the same ideals as qexp's line dump at stage <= 9 and <= 10, and its own conditions with tt s1 - 1 give <1>. Tested at three points mod three primes | CLAIM (mod p, sample points); fault detected | `engine2_slice.py`, `runs/engine2_slices.txt` |
| 4 | **Positive control.** On the stage-9 line system, where the statement fails, the same pipeline detects the failure. The 248 exceptional h0 (mod p: even eliminant of degree 248, computed by Singular) divide both denominators mod p and their gcd | CLAIM (mod one prime; a control, not a statement) | `control_stage9.py`, `runs/control_stage9.txt` |
| 5 | **Reproduction.** `run_all.sh` reran everything in a separate work directory: identical dump, SLP, line file, support and structures; both certificates with the same content sha256; all checks, faults, gcd and e50 slices as before | rerun | `runs/rerun_summary.txt` |
| 6 | **Tool.** Copies of M53's `cert_line.py` and `verify2_sing.py` with the referee's hygiene items: D != 0 asserted, no hard-coded path, series files deleted. New: `verify2_sing.py --m31`, which builds the rows from M31's file in Singular; `probe_orders.py`, which chooses the orders by D mod p without a reference certificate; `slp_check.py`, which runs M31's SLP checkers with the full output read and with faults | tool | listed |

Costs (one core): support 0.2 s; series 0.65 s per prime (581 x 581 pivot system, N = 700, 170 primes); recon 70 and
110 s (peak 0.9 GB); flint checks 1-2 s; Singular checks 0.6-1.0 s; reduction SLP 1 s, its checks 0.2 s. The whole
proof reruns in about 8 min (`run_all.sh`).

## What was measured along the way

- **Column orders.** D mod one prime for 8 orders (`probe_orders.py`):
  - degasc 323, degasc_lex 314, degasc_r1 318, degasc_rev 310, degasc_r2 329, rev 323, degdesc 378, nat 418;
    rand1 and rand2 need N > 900.
  - All degree-ascending orders share a non-t factor of degree 88 mod p. M53's `order_probe.py` with the exact
    degasc_rev certificate as reference (`runs/order_probe_ref_degasc_rev.txt`) gives, for degasc and degasc_lex, the
    mod-p pattern (36,2) (4,2) (3,1) (3,1) (1,1) (1,1). This matches P_40^2 P_8 of D_degasc_rev over Q (matched by
    pattern only); for rev the gcd is t^7.
  - degdesc and nat share a factor of degree 224.
  - Every probed pair inside the degree-ascending family shared the degree-88 factor. degasc_rev paired with rev, degdesc or
    nat shared only powers of t, while the pair degdesc, nat did not. Lesson for K65: probe pairwise gcds across
    order families, not only within one.
- **A control that failed as a control.** A +1 on the first coefficient of an e50 row did not change the ideal: that
  monomial lies in the ideal. It was replaced by adding a monomial outside the ideal (a2v, free on the symmetric family).

## Open ends

- Referee: Theorem (`theorem.md`), the reduction SLP, the `--m31` option of `verify2_sing.py`.
- If M31's job 29623469 answers: its target D_D (and M31's D_B, degree 427) can be compared with `runs/LD.D.json`.
  This route does not depend on it.
- Second engine for the line system symbolically in h0 (e50 on the line with t = h0, then the same reduction): not
  done. Here e50 was compared at three sample points only.

## Suggested KNOWLEDGE update (K65, for the referee)

    - Update (M54, 19 Nov): (ii-b) on 16 h0 + g0 = 0 closed with the tool in 15 min of computing (pivot system
      581 x 581, 0.65 s per prime, deg D 310 / 323, certificates of 34k / 59k rationals of up to 3700 bits; checks in
      1-2 s). Two lessons:
      - Probe the pairwise gcds of D mod p across order FAMILIES: all degree-ascending orders shared a non-t factor of
        degree 88, degdesc and nat shared one of degree 224; degasc_rev with rev had none.
      - The input of a reduced system needs its own certificate. The reduction from the raw conditions to M31's five
        LD polynomials was written as an SLP (M31 format; guards = the pivots' parameters) and checked by M31's two
        checkers. The Singular verifier then read the original file (`verify2_sing.py --m31`), not a converted copy.

## Suggested STATUS changes (for the referee)

`rounds/R8/STATUS.md`, row (AX)(ii-b):
- Column "Exact over Q": append `; line 16 h0 + g0 = 0, stage 10, all h0 != 0 (M54: reduction SLP of the raw stage-10
  line conditions to M31's five LD polynomials, M31's two checkers; two certificates over Q[h0], gcd h0^7, flint +
  Singular; with M31 Theorem 1' for n_3). So (ii-b) holds at stage 10 for all (h0, g0) with g0 != 0`.
- Column "Missing": replace the text by `none over Q (M54, unrefereed); M31 LD (29623469) is not needed for it`.
