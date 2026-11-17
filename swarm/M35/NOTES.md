# M35 notes: the line system with pressure and its Lemma F

**Status (17 Nov ~09:15 machine time): MAIN GOAL REACHED. Lemma F_p proved (theorem.md Sec. 4, regression
`lemmaFp_check.sh`); Theorem A_p: the pressure case rests on ONE pointwise statement (AX_p) (theorem.md Sec. 5);
line system with pressure (normal orders 1, 3) in closed form, validated five ways (vacuum R1, Killing family,
independent Cartesian sympy check, X36's exact stage-8 jet, Solov'ev). (AX_p) evidence mod p: part (ii-b) on 11 slices
x 2 primes (stage 9; stage 10 on the line 16 h^ + g0 = 0); parts (i), (ii-a): cluster (cluster/README.md).
result.md, theorem.md written. If continuing: (1) read result.md Sec. 4-5; (2) wait for / rerun `ax_sweep2.sh`
(part (i) at stage 10); (3) post the ASK for cluster/README.md if not yet on the bulletin; (4) optional: Lemma F_p at
a W = 0 crossing with pressure (cross.py at g0 = 0, as M34 did in vacuum); level-5 linearisation.**

## 0. Plan

1. Engine `pline.py` (python-flint, exact over Q): normal expansion of the normalised one-system (S) about the symmetry
   line in a differential polynomial ring; free / slaved coefficient functions; conditions of normal levels 1, 3.
2. Validation: vacuum limit against M25's R1 (and level 3), an independent sympy Cartesian check with random line data,
   the symmetric family (Fact 1_p), an exact solution (Solov'ev), X36's exact stage-8 jet.
3. The crossing: adapted variables (m_v, a, s_v, profiles), comparison with the Killing family with the same a(x) and
   the same profiles; leading linear equations with j symbolic (pressure Lemma F); what (AX_p) must deliver.
4. (AX_p) on slices mod p.

## 1. Set-up and hand analysis (17 Nov, not yet machine-checked)

**Normalised system (S).** Class (b), u.B != 0. Put u^ = u/C(p), psi = int dp/C(p). Then u^.B = 1, B x u^ = grad psi and

    curl B = -P(psi) u - l(psi) B,   F u = B + grad psi x B,   div B = 0,   B.grad psi = 0          (S)

with two profiles P = dp/dpsi (= C as a function of psi) and l = D. Vacuum: P = l = 0 (then (S) is the (chi, u) system
E with u.B = 1). The V(B)-normalised witness of M26 Lemma P1 is v = c(psi) u, c = exp(int l dpsi) (so v.B = c,
S_v B = 0, and S_u B = -(l/2) grad psi). Symmetric solutions: v Killing. On l: u0 = (e_par - a e_perp)/b with
a = -psi0' exactly as in vacuum.

**Profiles on the line.** f_k(x) := f^(k)(psi0(x)) for f = P, l; d/dx f_k = -a f_(k+1): a polynomial derivation, regular
at the crossing a = 0 (no division by p'). The profile Taylor coefficients at the axis value are the f_k(x0).

**Normal expansion** (w = y + iz; beta = B_y + iB_z even, B_x odd, psi even). Equations (x), (c) = components of
F curl B + P (B + grad psi x B) + l F B, (d) = div B, (t) = B.grad psi, and (Q) = (B + grad psi x B).grad F
(a differential consequence: div of the first; M19's identity). Level by level (gauge beta_0 = 1):
- level 1: b_1 (first normal derivative of B_x) from (c)_0, constant pivot;
- even level n: (t)_(n-1) gives psi_n up to q_n := psi_(n/2,n/2) (the eta^n part); (d), (x) give beta_n up to
  beta_(0,n); (Q)_(n-1): the w^(n-1) coefficient gives beta_(0,n) (pivot n kappa, kappa = 1 - ia); the other
  coefficients contain q_n; for n = 4 the coefficient of q_4 in the w^2 wbar equation is 8 i (k - a P/b^2) = 8 i K,
  K := (p + F/2)'/F (total pressure; M26 Lemma 1G's kappa_l). So q_n is slaved with pivot K and
  **n - 3 real conditions remain at level n = 4, 6, 8, ...: 1, 3, 5, ... as in vacuum**;
- odd level n: b_n from (c)_(n-1), constant pivots, the redundant components are (Q)_(n-2).
- level 2: (Q)_1 is 2 real equations for (beta_02, q_2): ONE free real function q := psi_11 (the g-like function).
So the free line functions are: beta_0 (lambda = k + ih), psi_0 (a), q (g or the strain s), and the profiles P, l:
vacuum's four plus the two profiles, in agreement with M19 / X32's kernel counts (vacuum + 2 per level).

## 2. Results so far (exact over Q, python-flint)

- `pline.py` (engine): levels 1-4 in 0.1 s. Level 2 is solved completely with q free; the redundant components of (C)_2
  vanish identically; at level 4 the coefficient of q_4 in Q_(2,1) is exactly 8 i K (K = k - a P0); ONE real condition
  E4 (424 terms in K, k', k'', h, h', a, a', a'', q, q', P0..P2, l0, l1, Q = 1/(1+a^2)).
- `v0_look.py`: on l, u_c c_1 = 1 - i a; u0.grad G = 0 holds identically; S_u(e_x, e_par) b = a l0 / 2 (= -(l/2) psi');
      (1+a^2) g = -4h^2 a - 4h a (P0 + l0) - 2 a a' P0 + 2 k' a - 8 K q + a^2 (4 a P0^2 + 4 K P0 + 2 a P1) - ... [see script]
      s_u = h + a'/2 + 2q - K a + (1 - a^2) P0/2 + l0/2      (strain of u, M25's sign; vacuum: M25's (E0) exactly)
      s_v / c = s_u - l0 a^2 / 2                              (strain of the V(B)-normalised v = c u)
- `v1_vacuum.py`: with P = l = 0 and q -> g, E4 (1+a^2)^2 k^3 = -(1/32) k (1+a^2)^2 R1 with M25's 42-term R1
  (`swarm/M25/runs/stage6_real.pkl`): an INDEPENDENT derivation of M25's principal ODE (first-order (B, psi) system
  instead of the chi-only T, D).

- `pline.py 6` (9 s): level 6: q_6 slaved with pivot 12 i K; THREE real conditions E6_re32, E6_re41, E6_im41 (16771,
  17145, 11911 terms, KI-degree 2, 2, 1). At level 5 the redundant component of (C)_4 is a multiple of E4, as expected.
- `v2_symfam.py` (Fact 1_p, exact): E4 and the three E6 vanish identically on the Killing family
  {m_v'' = 0, s_v = 0} for arbitrary a(x), arbitrary profiles (ring Q[a_j, pr, pi, P_k, l_k, Q]); control q -> q+1 non-zero.
- `lin.py` (exact): linearisation of each condition about the Killing family, perturbation m_v -> m_v (1 + nu),
  s^ -> sg with a(x) and the profile FUNCTIONS fixed (delta P~_k = 2 P~_k Re nu because b changes). Result: operators
  in M := nu'' + 2 pi nu' and sg only (no nu, nu' terms: Killing invariance, exact):
  L_E4 = al Mr + be Mi + ga0 sg + ga1 sg' (39, 40, 119, 30 terms); L_E6: order 2 in M, order 3 (re32, re41) / 2 (im41)
  in sg, coefficients up to 7000 terms. Saved in runs/lin_L6.pkl.
- `cross.py` (exact, j symbolic; parameters h0, g0 = W(x0)/2, p0, l0 and passive a_2.., p_1.., l_1..): lowest
  coefficients (h^ := h0 + (p0+l0)/2, c1 := 16 h^ + g0, c2 := 32 h^ + g0):
      E4   [X^(j-1)]: -(1/8) c1 j s_0
      re32 [X^(j-3)]: (1/192) c2 j(j-1)(j-2) s_0;   re41 [X^(j-3)]: -(1/8) h^ j(j-1)(j-2) s_0;   im41: none
      re32 [X^(j-2)]: j(j-1) [ c1 mi_0 + A mr_0 + (..) s_0 + c2 (j+1) s_1 ] / 192
      re41 [X^(j-2)]: -j(j-1) [ h^ (mi_0 + 2(j+1) s_1)/16 + A' mr_0/128 + (..) s_0 ],  A' = 2(24 h^^2 + 4 h^ c0 - 3 h^ g0 - 1)
      im41 [X^(j-2)]: -j(j-1) [ h^ mr_0/12 + A'' s_0/192 ]
  (vacuum values = M27's table: mr_0 = (j+1)(j+2) n_r etc.). `fz1_table.py`: with a_2..a_5, p_1, p_2, l_1, l_2 symbolic
  the coefficients used depend only on (j, h0, g0, p0, l0), except coefficients of s_0 (and of mr_0, mi_0 at X^(j-1)
  in re32/re41), which multiply unknowns already known to vanish.
- `rem.py` (monomial inspection): Rem_E4 = O(X^(2j-1)) (O(X^(2j)) if s_0 = 0), Rem_E6 = O(X^(2j-3)) (O(X^(2j-2)) if
  s_0 = 0): exactly M27's (2.2).

- Lemma F_p assembled: `fz2_lemma.py` (exact determinants D4, D3, case h^ = 0; table with ALL parameters symbolic,
  `cross.py --NA 12 --NP 11`), `fz3_check.py` (table against the nonlinear polynomials, j = 2..6, exact rationals),
  `rem.py` (remainders, weighted homogeneity: weights 4 and 6). Write-up: theorem.md. Regression: lemmaFp_check.sh.

- `v3_cartesian.py` (independent, sympy, exact rationals; seeds 2, 3 with P0, l0, a0 != 0): for RANDOM non-symmetric
  line jets with pressure the engine's fields (levels <= 6, with their covariant x-derivatives) satisfy div B = 0,
  B.grad psi = 0, the parallel current equation through total degree 5, the perpendicular one through normal degree 2,
  and the Cartesian residual (F u).grad F at x = 0 is exactly: 0 at w, w^3, w^5; E4 at w^2 wbar; E6_re32 at w^3 wbar^2;
  E6_re41 + i E6_im41 at w^4 wbar; the redundant component of (C)_4 is -(1/3) P0 E4 (`v5_crest.py`).
- `pcross.py`: the same engine over truncated X-series with polynomial coefficients (F_p or Q) in the adapted unknowns
  at the crossing (a_n, s_n, nr_n, ni_n, p_n, l_n); all pivots are units there. Sanity: Killing jets satisfy all
  conditions through level 8 at stage 9 (vacuum and pressure). `ax1.py` + `axrun.sh` (msolve from the plain shell).
  Vacuum slice (h0, g0) = (1, 6), stage 9, (ii-b): s1, nr3, ni3 in the radical (= M27's result with M25's engine:
  cross-check of the level-5 conditions of this engine). PRESSURE slice (1, 6; p0, l0 = 1/2, -1/3), stage 9, (ii-b):
  s1, nr3, ni3 in the radical mod 65521 (21 unknowns, all profile tails free).

- `v4_x36jet.py`: X36's exact stage-8 jet with pressure satisfies s^ = 0 (X^0..6), m_v''(0) = -120 + 6i, E4 (X^0..3),
  E6 (X^0..1): cross-lane check, ALL OK.
- theorem.md (Prop. 1, Fact 1_p, Prop. 3, Lemma F_p, Thm A_p with the precise (AX_p)), result.md written.
- (AX_p) runs: `axrun.sh <tag> <timeout> <GB> -- --L .. --mode i|iia|iib --h0=.. --g0=.. --p0=.. --l0=.. [--s0=..] --p ..`
  (use the --x=value form for negative numbers); sweep of (ii-b): `ax_sweep.sh` -> runs/ax_sweep_iib.txt;
  (ii-a) stage 10 on (1, 6, 1/2, -1/3): 13 conditions in 12 unknowns after linear elimination (runs/axp4_L10_iia.txt).

## 3. Dead ends / cautions

- msolve must not run under `swarm/sw run` (ulimit -v): generate with ax1.py, solve with msrun.sh (axrun.sh does both).
- `pkill -f <pattern>` kills the calling shell too when the pattern occurs in its own command line: kill by PID.
- The Cartesian check needs P0, l0 != 0 in the random jets (seed 1 had both zero) and truncated products (memory).
- cross.py prints very long lines: always cut the output (`| cut -c1-300`) or use `--emax -9`.

## 4. Log

- 08:05 notes created; engine next.
