Last updated 2026-11-19 08:50 by M53 (Claude Opus 5.5)

# M53: exact one-parameter statements over Q (round 8)

Model and notation as in X37 `second_chart_proof.md` (M31's Cartesian normalisation, k0 = 1, s0 = 0, invariant
vacuum jets of nominal stage <= 10; r_j + i y_j = nr_j + i ni_j the coefficients of m; b_j = s_j + (j+1) y_{j+1}/2).

## Theorem 1 ((AX)(ii-a), second target, on the line g0 = 6; exact)

For every complex h0: every invariant vacuum stage-10 jet with g0 = 6 and nr2 = 0 has ni2 = 0.

Status: DRAFT (pending the second pivot order and the gcd; see NOTES.md).

### Proof

Let J be such a jet and suppose y2 = ni2 != 0.

1. **16 h0 + 6 = 0.** The raw stage-5 row D[0,0,1] reads (16 h + g) b1 + g y2 = 0 on r2 = 0 (X37, `check_chart.py
   --decided`, multiplier 1 over Q; ACCEPTED in `swarm/X37/REVIEW.md`). With g = 6 != 0 it gives y2 = 0.
2. **h0 = 0.** X37's exact certificate on h0 = 0 for all g0 != 0 (ACCEPTED, `swarm/X37/REVIEW.md` verdict 2).
3. **h0 (16 h0 + 6) != 0.** Then B = b1 != 0 by the stage-5 row. X37's chart B (ACCEPTED reduction, `swarm/X37/REVIEW.md`
   verdict 1: substitutions y_j = B Y_j, r_j = B R_j, s_j = B (U_j - (j+1) Y_{j+1}/2), affine eliminations with pivots
   that are constants times monomials in h0, g0, B; rows divided only by such monomials) maps J to a common zero of the
   21 integer rows F_1..F_21 of `prior/build_q.py` at g0 = 6, h0 = t, together with F_22 = 6 t (16 t + 6) B tt - 1
   (tt = 1/(6 h0 (16 h0 + 6) B)). The line file is `runs/g6.json` (sha256 7475868e...), and the second verifier rebuilds
   the same 22 rows independently through X37's `lift.generators(10, imag='plane')` and Singular's substitution
   (`verify2_sing.py --x37 0,1,6,0`: ROWS_DIFFERING 0).
   - Certificate 1 (column order 'nat'): D_1(t) = sum_i C_i(t, x) F_i(t, x) in Q[t, x], D_1 monic of degree 227
     (`runs/g6.nat.cert.json.xz`).
   - Certificate 2 (column order 'rev'): D_2(t) = sum_i C'_i F_i (`runs/g6.rev.cert.json.xz`).
   - gcd(D_1, D_2) = (pending).
   Evaluating either identity at t = h0 gives D_k(h0) = 0 at the zero of F; since gcd(D_1, D_2) has no root with
   h0 (16 h0 + 6) != 0, this is a contradiction.

### Evidence

exact (pending): certificates checked by `cert_line.py verify` (python-flint, fmpq_mpoly in Q[t, x]) and by
`verify2_sing.py` (independently written; Singular, characteristic 0, integer-scaled), both fault-injected.
