# M35 notes: the line system with pressure and its Lemma F

## RESUME HERE (state 18 Nov ~09:00 machine time; waiting for the cluster jobs of the second batch)

**Done since the pause (18 Nov).**
- Cluster results recorded (result.md Sec. 4, theorem.md Sec. 7): at STAGE 11, (AX_p)(i) is `[1]` on two slices
  ((1,6,1/2,-1/3) s0 = 3/2 at both primes; (-1,-6,2/3,1/5) s0 = -2 at 65521), (ii-a): nr2, ni2 `[1]` on (1,6,1/2,-1/3)
  at both primes, base basis {ni2, nr3, nr2}. With (ii-b): all of (AX_p) holds mod two primes on that slice, L = 11.
- result.md 4.1 (`ax1.py --symcheck 1`, local): on that slice the stage-11 ideal with s0 = 0 IS the linear ideal of the
  Killing jets (the 18 eliminated deviations vanish on nr2 = ni2 = nr3 = 0).
- New driver options in `ax1.py`: `--pelim 1` (elimination with parameter pivots, guards recorded and saturated; guard
  powers stripped after each fraction-free substitution), `--g0 line`, `--plast 1` (parameters last, for `msolve -e`),
  `--symcheck 1`. Control: vacuum (ii-b) with (h0, g0) symbolic at stage 9: `[1]` x 3 off the guards h0, g0, 16 h0 + g0
  (= M27's parametric result, third engine).
- result.md 4.2: (ii-b) with ONE parameter symbolic: at stage 9, s1 is in the radical but nr3, ni3 are not (16 isolated
  exceptional p0 on the p0-line: degree-16 eliminant, shape position); at STAGE 10 all three targets are `[1]` on the
  p0-line at 65521 and 32009; guards there = 16 hh + g0, hh, 32 hh + g0. So the natural stages with pressure are 10 for
  (ii-b) and 11 for (i), (ii-a). AXPiibS (stage 9, 4 parameters) was cancelled by ORCH at my request.
- Local limits: (i) at stage 11 needs > 2 GB in msolve (killed at 2 GB after 9 min; the cluster needs ~1 min); the
  stage-11 generator takes 20 min alone (40 min under load) and < 3 GB.

**Local runs of 18 Nov: all finished, nothing is running, no msolve input left in runs/.** Outcomes (result.md 4.2):
stage-10 lines p0 (65521, 32009), l0, h0, g0 (65521): s1, nr3, ni3 `[1]`; the three guard points of the p0-line
(p0 = -29/12, -5/3, -49/24) as numeric slices at stage 10: `[1]` x 3 each (`runs/ax_lines10.txt`); cross-check at the
F_p-rational exceptional value p0 = 19007 (`v7_exceptional.sh`, `runs/v7_exceptional.txt`): fails at stage 9, holds at
stage 10; the (p0, l0) plane at stage 10: generated locally (21 min), s1 `[1]`, nr3 / ni3 exceed 3 GB in msolve
(`runs/plane_p0l0_L10.txt`): cluster job AXPiib10_pl. Local (i) at stage 11 (s0 = -35/12): generator 42 min, msolve
stopped at 2 GB: cluster job AXPi6.

**Cluster jobs asked (cluster/README.md "Second batch").** S1 (submitted by ORCH 08:30, jobs 29533621 ff.): stage-11
numeric slices AXPi2b, AXPi3-5, (AXPi6), AXPiia2b, AXPiia3-4: expected `[1]` / targets `[1]` with base basis
{nr2, ni2, nr3}. S2 (asked): (ii-b) at stage 10 with symbolic parameters and `--pelim`: AXPiib10_pl, _hg, _line, then
AXPiib10S (all four). S3 (asked): AXPiS = (i) at stage 11 with s0 symbolic. Still running from the first batch:
AXPiia2 (29430055).
Outcome -> action: all `[1]`: (AX_p) holds mod p on planes / lines of parameters; then AXPiib10S; then exact (Q) work
on (ii-b) in M31's style (`SerBase(p=None)` works over Q). A non-unit answer with symbolic parameters = exceptional
parameter values at that stage: extract them (`--plast 1`, `msolve -e`), rerun one stage higher (this is what happened
at stage 9); a non-unit answer on a NUMERIC slice at stage 11 or 12 would be a candidate non-symmetric jet: check
reality, rebuild over Q, verify with the `v3_cartesian.py` pattern, post at once.

**Not done (optional, in this order).** A: Lemma F_p at a crossing with W = 0 and pressure (pressure analogue of M34's
Lemma F0; recipe in the 17 Nov list below, item 3). B: closed-form level 5 and the linearised (AX_p) (item 4).
C: exactness over Q (item 5). D: (ii-a), (i) with more than one symbolic parameter.

### (17 Nov) notes kept for reference: queued-job table, msolve caveat, optional items


**State.** Done and committed: the line system with pressure (normal orders 1, 3 in closed form, `pline.py`), validated
five ways; Lemma F_p (theorem.md Sec. 4) and Theorem A_p (Sec. 5): the pressure case rests on ONE pointwise statement
(AX_p); pointwise engine at the crossing (`pcross.py`, `ax1.py`, `axrun.sh`); regression `lemmaFp_check.sh` (11 steps,
ALL OK from a clean state, `runs/lemmaFp_check.txt`). result.md and theorem.md are current; do NOT rewrite them, only
update result.md Sec. 4 (the evidence table) and the status line when cluster results arrive.
Local evidence for (AX_p) (mod p, slices; result.md Sec. 4): (ii-b) at stage 9 on 9 slices x 2 primes, and at stage
10 on 2 slices of the line 16 h^ + g0 = 0 (h^ = h0 + (p0+l0)/2); vacuum cross-checks reproduce M27 (ii-b) and X29's
excluded jet (i); (i) with pressure at stage 10: NON-unit, and the count says why (9 conditions in 9 unknowns after
linear elimination; vacuum 10 in 5): with pressure parts (i), (ii-a) need stage >= 11.
All local computations are stopped (the stage-11 generation of (i) ran 11 min / 0.73 GB without error and was killed;
the 4-parameter symbolic export ran 19 min / 1.36 GB, unfinished). No msolve inputs are left in runs/.

**Queued cluster jobs (orchestrator, after maintenance) and what each decides.**
| Job | What | Outcome -> action |
|---|---|---|
| AXPi 29430052 (65521), 29430054 (32009): slice (1,6,1/2,-1/3), s0 = 3/2; 29430056: slice (-1,-6,2/3,1/5), s0 = -2 (65521); stage 11, file `_base.ms` | (AX_p)(i): no jet with non-zero strain at the axis point | `[1]` at both primes: (i) holds at stage 11 on the slice (CLAIM): put it in result.md Sec. 4, state (AX_p) with L = 11, post CLAIM; next: the other slices of cluster/README.md, then `--s0 sym` with guard s0 (a line). NON-unit: first read the generator's log line "N conditions, M unknowns" (is stage 11 really overdetermined after elimination?); rerun with `--L 12`; if still non-unit at 12 (M19's count there is -10): get dimension / degree (msolve -P 1 or Singular), look for real points, rebuild one jet over Q and check it with the Cartesian pattern of `v3_cartesian.py`: that would be a first-order finding (a non-symmetric jet with pressure at an axis-type point), post it at once and push to stages 13, 14. Out of memory: `-m` pair cap, larger node. |
| AXPiia 29430051 (65521), 29430053 (32009): slice (1,6,1/2,-1/3); AXPiia2 29430055: slice (-1,-6,2/3,1/5); stage 11, files `_base.ms`, `_nr2.ms`, `_ni2.ms` | (AX_p)(ii-a): s_v(x0) = 0 forces m_v''(x0) = 0 | targets `[1]` (base non-unit = Killing jets): (ii-a) holds at stage 11 on the slice; with (ii-b) and (i): all of (AX_p) on that slice mod p, post CLAIM. Target non-unit: `--L 12`; if it persists, the surviving component has s0 = 0, n_2 != 0 (zero strain at the point, v0'' != 0; compare X36's (B_p)_8 jet at a generic point): extract it, check reality. |
| AXPiibS 29430057 (65521), 29430058 (32009): (ii-b), (h0, g0, p0, l0) symbolic, stage 9, guards g0 and 16h0+8p0+8l0+g0; files `_s1.ms`, `_nr3.ms`, `_ni3.ms` | (ii-b) for ALL parameters off the two guards | **The inputs must come from the fixed `ax1.py` (see CAVEAT below); check the third line of the .ms file: it must read `1-16*zg1*h0-8*zg1*p0-8*zg1*l0-zg1*g0`.** `[1]` x 3 at both primes: (ii-b) holds mod p for all (h0, g0, p0, l0) with g0 (16 h^ + g0) != 0; then the line 16 h^ + g0 = 0 at stage 10 with three symbolic parameters (add an option to ax1.py that appends the linear equation 16*h0+8*p0+8*l0+g0 instead of the guard), and an exact proof over Q in M31's style (their vacuum result is the p0 = l0 = 0 slice and must agree: guards g, h, 16h+g; six exceptional points on 12h^2-5hg-2 = 0). Non-unit: find the exceptional parameter locus on one-parameter lines (fix three parameters numerically), compare with M31's vacuum chart guards. |

**CAVEAT found while pausing (affects AXPiibS only).** msolve 0.11.0 silently ignores a numeric factor that is not
the FIRST factor of a monomial: `zg1*16*h0` is read as `zg1*h0` (test `1-zg1*16*x-zg1*8*y, x-3, y-5` gives zg1 = 1/8
instead of 1/88). The first `--guards` writer of ax1.py wrote such monomials; fixed in the commit of the bulletin line
"M35 PAUSED" (coefficients first, verified with msolve). Inputs of AXPiibS generated before that commit have the wrong
second guard and must be regenerated. Numeric-slice jobs (AXPi, AXPiia) use no guards and are not affected; none of
the local results used guards. Everything else written to msolve comes from python-flint's printer (coefficient first).

**What I would do next (in this order), once the results are in.**
1. Update result.md Sec. 4 / status line and theorem.md Sec. 7 with the cluster outcomes (levels: CLAIM mod p).
2. If (i) and (ii-a) are `[1]` at stage 11: (AX_p) holds mod p on the slices; then widen: more slices (cluster/README.md
   list, incl. h^ = 0 and 16 h^ + g0 = 0), `--s0 sym`; and the exact route for (ii-b) (Q, symbolic parameters; `SerBase(p=None)`
   in pcross.py already works over Q: pass `p=None` through ax1.py, not yet an option).
3. Optional A: **Lemma F_p at a crossing with W = 0 and pressure** (pressure analogue of M34's Lemma F0). The conditions
   E4, E6 are valid there (nothing is divided by g). With `cross.py`: put g0 = 0 (so a_1 = -2 h^), keep a_2 symbolic
   (g'(x0) =: g1 is a polynomial in a_2, h^, p0, l0, ..: evaluate plib's `extra['g']` on the background series), use
   `--K 5 --C 4 --emax 2 --NA 12 --NP 11`; D3 and D4 of fz2_lemma.py vanish at g0 = 0, so follow M34/theorem.md Sec. 2:
   sig0 = mr0 = 0 at once, one mode (2 s_1 = -(j+2) mi-type relation) survives one order and should be killed at
   X^(j+1) with a coefficient ~ g1^2; remainders from rem.py's monomial bounds (they must be re-read at the higher
   orders used) plus the nonlinear check `fz3_check.py` adapted to g0 = 0, j = 2..7. Expected hypothesis: h^ != 0.
4. Optional B: **linearisation at level 5** (the linearised (AX_p)): closed-form E8 from `pline.py 8` with
   `make_base(nk=8, na=8, nq=7, nprof=8)` (expect 10^5-10^6 terms; may exceed 2 GB: then cluster), then `lin.py`
   (SymFam with larger NA, NP) and `cross.py` at j = 0, 1 with larger K, C: do levels 1, 3, 5 force s_0 = m_0 = 0 to
   first order? At j < 2 the remainders are not small, so this is a tangent-cone statement only (symmetric jets
   reduced / isolated at the crossing), not (AX_p). Cheaper variant: differentiate the pcross.py conditions at the
   Killing jets (they are polynomials in the adapted unknowns: take the linear part in (s_n, nr_n, ni_n)).
5. Optional C: an exact (Q) version of the (ii-b) slices and of the stage-10 non-unit system for (i) (degree, real points).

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
