# M34 result: Lemma F at a crossing of the axis with W = 0

Statements and proofs: `theorem.md`. Regression: `lemmaF0_check.sh` (Lemma F0), `f9_run.sh` (orders 2..5). Evidence
levels: LEMMA = hand proof with exact machine inputs (python-flint / sympy over Q); CLAIM = exact arithmetic mod p on
slices; CONJECTURE says so. Jets and formal solutions are not fields.

## 1. What is proved (LEMMA)

1. **Lemma 1 (theorem.md Sec. 1).** Across an isolated zero of g on the symmetry line the line functions a, s are
   real-analytic (a = -G_par/G_perp is a bounded quotient) and M25's ODEs (L13) hold on the whole segment. The line system
   can therefore be used at a crossing with W = 0, provided W is not identically zero on the line.
2. **Lemma F0 (Sec. 2): simple zero.** (k, h, a, g) real-analytic solving (L13) near x0, a(x0) = 0, k(x0) != 0, g(x0) = 0,
   g'(x0) != 0. If s(x0) = s'(x0) = 0 and U(x0) = U'(x0) = 0, then s = 0 and U = 0 near x0. Any h(x0). Only R1, T11 are used.
   Mechanism: compared with Lemma F one mode (ni_0; 2 sig_1 = -(j+2) ni_0; nr_1 = h0 ni_0) survives the first two orders and
   is removed by the exact identity
       T11_im[X^(j+1)] + 4E(j+1) R1[X^(j+1)] = -2 g'(x0)^2 (j+1)(j+2)(j+3) ni_0 .
   The indicial factors are universal: no resonance, no branching point for a non-symmetric formal solution.
3. **Lemma F0^(M), M = 2, 3, 4, 5 (Sec. 5).** Same with a zero of exact order M of g at x0 and h(x0) != 0: if
   s, U = O(X^(2M)) at x0 then s = U = 0. Exact staircase, pivots 64 h0 (j+r), -64 (M+1) h0 E_M (j+r-1)(j+r)(j+r+1)(j+r+2),
   and the last unknown is removed by -2 g_M^2 (j+2)(j+M)(j+2M+1).
4. **Theorem A0 / A0^(M) (Sec. 3, 5): proved implications.** (AX0) [resp. (AX0_M), M <= 5, h(x0) != 0] => in the
   stellarator-symmetric vacuum setting with smooth witness, an axis-type point of the symmetry line where W has a zero of
   order 1 [resp. M] along the line forces u to be a Killing field; hence no nested flux tori about an axis through such a
   point (Lemma K). In this case none of (P_G), (U), (S), (S0), (R*) is needed.

## 2. The pointwise statements and their evidence (CLAIM)

(AX0) (stage 9): real invariant stage-9 jets with second jet (a,h,k,r,t) = (0, h, 1, h, 2s - h) and g_1 = d_x d_y G(0) != 0
have (i) s = 0, (ii) u_0'' = u_0''' = 0 and s' = 0 at the point. Parameters: (h, s, g_1) for (i); (h, g_1) for (ii).

| statement | model | slices | result |
|---|---|---|---|
| (AX0)(ii), g_1 FREE (guard) | X29's (chi,u) exporter, stage 9 | 20 values of h (and h = 0), p = 65521 and 32003 | ideal saturated by g_1 = linear ideal of the symmetric jets; alpha_y, alpha_z, [x] varsigma, d_x^3 u_y, d_x^3 u_z all `[1]` |
| (AX0)(i), g_1 free | same | 24 pairs (h, s), two primes; 2 pairs with h = 0 | `[1]` (no jet with s != 0) |
| (AX0)(ii), fixed g_1 | same, `ax0_point.py` | (h, g_1) = (1,3), (2,-1) | all five targets `[1]`; stages 6, 7, 8 do NOT decide |
| (AX0)(ii) | M35's engine (adapted variables, first-order (B,psi) system; second independent exporter), stage 9 | h = 1, g_1 free | base ideal = (nr_2, ni_2, nr_3, ni_3, ni_4, ni_5) + guard; s_1, n_2, n_3 `[1]` |
| (AX0_2) (double zero), g_2 free | X29's exporter, stage 10 | 11 values of h incl. 0; 10 pairs (h, s); p = 65521 and 32003 | (ii): alpha, [x^i] varsigma (i <= 3), d_x^i u_0 (i <= 5) `[1]`, i.e. s, U = O(X^4); (i): `[1]` |
| (AX0_3) (triple zero), g_3 free | X29's exporter, stage 13 (2 min per slice) | h = 1, -1/2, 2, 1/3; (h, s) = (1,1), (2,-1/2), (-1/2,3); p = 65521 | (ii): [x^i] varsigma (i <= 5), d_x^i u_0 (i <= 7) `[1]`, i.e. s, U = O(X^6); (i): `[1]` on the three pairs |
| (AX0)(i), EXACT over Q | X29's exporter over Q, stage 9 | (h, s, g_1) = (1, 1, 3) | 1 = sum T_i E_i (5 of 19 generators), Singular lift verified by python-flint: `cert_run.sh`, `runs/cert_i_1_1_3.txt` |

- Stage law seen on slices: at stage L and order M the jets force s, U = O(X^(L-4-M)) (M = 1, L = 9: s_1..s_4, d^i u_0 for
  i <= 5; M = 2: L = 9 gives O(X^3), L = 10 gives O(X^4); M = 3: L = 9 gives O(X^2), L = 11 gives O(X^4)). Stage 9 is the
  first deciding stage for M = 1: one stage EARLIER than (AX) at W != 0.
- In X29's coordinates the symmetric jets with s = 0 are {all kernel coordinates of u of level >= 3 vanish}; on every slice
  the Groebner basis is exactly this linear ideal (plus the guard relation): reduced, no other component with g_M != 0.
- Symbolic h: not obtained within 2 GB (four formulations: plain 21 variables; h localised; parameter-pivot elimination,
  14 variables; M35's adapted variables, 13 variables: each reaches 2 GB in 5-10 minutes). Cluster jobs AX0P2, AX0P1:
  `cluster/README.md` (queued by the orchestrator, jobs 29430035-40). Over Q: one slice of part (i) only (for a part-(ii) slice the Singular lift did not finish in 15 minutes).
- Logs: `runs/ax0_sweep_ii_*.txt`, `runs/ax0_sweep_i_*.txt`, `runs/ax0_sweep_M2_L10_*.txt`, `runs/ax0_sweep_M1_L9_h0_*.txt`.

## 3. Structure found

- Indicial polynomial at a zero of order M of g (nu = Im(m - m_sym) ~ X^rho): rho (rho + M - 2)(rho + 2M - 1), exact for
  M = 1..6 (h0 != 0) and M = 1, 2, 4 at h0 = 0; also M = 7, 8 at one rational parameter point with j symbolic (`f9c_num.py`). It is the indicial polynomial of ((g^2 nu')'/g)' = 0. At M = 0 it is
  nu''' (Lemma F). CONJECTURE: for every M. A proof for all M would follow from an exact reduction of the linearised
  (L13) on the symmetric family to a third-order equation for nu with leading part ((g^2 nu')'/g)'; not done.
- The start order 2M of Lemma F0^(M) is an artefact of crude remainder bounds for M >= 2 (exact nonlinear data: M = 2,
  j = 3 still linear on every row used; M = 2, j = 2 not).
- Guards are unavoidable: helicoid fields with non-Killing witness give real jets at axis-type points with g = 0 to all
  orders and s != 0. So there is no single finite statement for all orders M; the stage must grow with M (3M + 4 with the
  present lemma).
- The symmetric family with g = 0 identically on the line: a = -h0 X (2 - cX)/(1 - cX), c = 1 + h0^2.

## 4. The degenerate-axis theorem now (theorem.md Sec. 7)

At a crossing x0 of the axis with the symmetry line (k != 0, a = 0 there):

| case on the line near x0 | finite statements needed | status |
|---|---|---|
| g(x0) != 0 | (AX) | M27 Theorem A |
| simple zero of g | (AX0), stage 9, pointwise | Theorem A0 (this lane); (AX0) on slices, two primes, two models |
| zero of order M = 2..5, h(x0) != 0 | (AX0_M), stage 3M+4, pointwise | Theorem A0^(M); (AX0_2) on slices |
| zero of order M >= 6, or M >= 2 with h(x0) = 0 | (P_G), (U), (S) as in M26 (or extend Sec. 5) | tables exact for M = 6 and for h0 = 0, M = 2, 4; lemma not written |
| g = 0 identically near x0 | (R*), (S0) as in M26 | unchanged |

So the five statements of M26's Theorem B are replaced by ONE pointwise statement per order of degeneracy for orders
1..5; the generic degenerate axis (simple zero) needs only (AX0). Not achieved: one statement for all orders (impossible
in this form, see 3), and the case g = 0 identically.

## 5. Open / next steps

1. Cluster: AX0P2, AX0P1, AX0M2 (symbolic h; `cluster/README.md`; queued), then a characteristic-0 certificate (the systems
   are small; on a slice the certificate takes 3 minutes).
2. Prove the indicial formula for all M (exact reduced equation), and sharpen the start order (is (H_2) enough for M >= 2?).
3. h(x0) = 0 with M >= 2 (fully degenerate transverse Hessian; M even on nested configurations): write the lemma from the
   exact tables (`f9b_assert_h0.py`: same last factor), and the pointwise tests.
4. g = 0 identically near the crossing: a line system for a higher invariant pair, e.g. (F, B(B(G))), in place of (F, G).

## 6. Files

`theorem.md`, `result.md`, `NOTES.md`; `f0_fuchs.py` (exact linear table for any order M, j symbolic), `f0lib.py`,
`f5_auto.py`, `f8_assert.py`, `f9_assertM.py`, `f9b_assert_h0.py`, `f9_run.sh`, `f3_remainder.py`, `f4_check.py`, `f4_run.sh`,
`f6_check_auto.py`, `lemmaF0_check.sh`; `ax0_point.py`, `ax0_par.py`, `ax0_adapted.py`, `parelim.py`, `ax0_sweep.sh`,
`ax0_sweep2.sh`, `ax0_one.sh`, `ad_one.sh`, `msrun.sh`; `cluster/README.md`; logs and tables in `runs/`.
