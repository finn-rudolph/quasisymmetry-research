# M27 result: the finite statements of the stellarator-symmetric vacuum case, by structure

Status (16 Nov 2026, 15:45, final for this session): **one structural theorem is proved; it replaces the three finite statements
(P_G), (U), (S) of the elliptic-axis theorem by ONE pointwise statement (AX) at the axis crossing of the symmetry line,
with two or three parameters. (AX) itself is not proved: exact mod p only, on slices for all three of its parts, and for
ALL axis parameters at two primes for its last part (ii-b); the parametric runs for the parts (i), (ii-a) are on the cluster.** The four
statements (P_G), (U), (S), (R*) as such are NOT proved for all parameters, and no real exceptional solution was found. No
field, torus or formal non-symmetric solution was constructed. Statements and proofs: `theorem.md`; log: `NOTES.md`;
cluster jobs: `cluster/README.md`.

Notation: `swarm/M25/theorem.md` Lemma 3 (line functions k, h, a, g, strain s, U = c_1 (u_c)''); "axis-type point": a = 0
(u x B = 0), the crossing of the symmetry line l with the magnetic axis.

## 1. Proved (LEMMA level)

| Statement | Where | Evidence |
|---|---|---|
| **Lemma F (unique continuation at an axis-type point).** If the line functions solve M25's level-1 and level-3 equations (R1, T11, D11) near x0 with a(x0) = 0 and k(x0) g(x0) != 0 (F' != 0, W != 0), and s, U vanish to second order at x0, then s = 0 and U = 0 identically. No condition on h(x0), a'(x0); indicial factors universal ((j-2)(j-1)j(j+1)(j+2)), no parameter resonance. | theorem.md Sec. 2 | hand induction; inputs are exact identities over Q: `fx2_fuchs_sym.py` (leading coefficients, j, h0, g0 and all a_i symbolic), `fx4_remainder.py` (orders of the nonlinear remainder), `fx6_symmetric_identity.py` (Fact 1), and an end-to-end exact check on the nonlinear equations `fx3_check.py` (j = 2, 3, 4, 6, 7) |
| **Fact 1.** The symmetric line data (a(x) arbitrary, u_c affine, s = 0) satisfy R1 = T11 = D11 = 0 identically. | Sec. 1 | exact over Q (`fx6_symmetric_identity.py`); independent check of M25's polynomials on the whole symmetric family |
| **Theorem A (implication).** (AX) => an analytic stellarator-symmetric solution with an axis-type point x0 on l, F' W != 0 at x0, has a Killing witness; hence M24's Theorem 1 (elliptic axis) follows from (AX) ALONE. (P_G), (U), (S), (P), (B) are not needed for it. | Sec. 3 | hand proof from Lemma F, M22 Prop. 2 / Cor. 3, M24 Lemmas N, K |
| Umbilic line, exact structure: on h = 0 level 3 determines g'', k''' and g''' on the phase space (k,k',k'',g,g',a,s); the compatibility g''' = X(g'') is an irreducible condition C8 with 32799 terms. (Corrects M25's remark "levels 1, 3 are a flow without condition on the umbilic line".) | Sec. 5 | exact over Q (`u4_C8.py`) |
| Helicoid ODE in line variables: lambda' = lambda^2 (3 lambdabar - lambda)/(lambda + lambdabar); (lambda - 3 lambdabar)(3 lambda - lambdabar) = -4 (4h^2 + k^2); W = 0 on l iff Q := 2g(a+i) = 0, with G_10 = -(1/4) conj(Q) c_1^2 conj(c_1). | Sec. 7 | hand computation |

(AX): at an axis-type second jet (k = 1, a = 0; parameters h, g, s; g != 0), every real solution of the pointwise line system of
nominal stage 10 has s = 0 and, then, s' = 0, U = 0, U' = 0 at the point.

Consequence for the chain (M24 / M25 / M26). Theorem 1 of M24 (= Theorem A of M26, elliptic axis) now reads:
(AX) => no stellarator-symmetric vacuum QS field with nested tori about a closed axis with definite transverse Hessian
(more generally: with W != 0 at the crossing and the axis a strict extremum of psi). The degenerate-axis theorem (W = 0 at
the crossing) still needs (P_G), (U), (S), (S0), (R*) as in M24 / M26.

## 2. Decided by computation (CLAIM level: exact arithmetic mod p; msolve)

(AX) in three parts (adapted Taylor coefficients at the axis point, Section 4): (i) s(x0) = 0; (ii-a) then U(x0) = 0;
(ii-b) then s'(x0) = 0, U'(x0) = 0.

| Statement | Parameters | Result | Files |
|---|---|---|---|
| (AX)(ii) on slices: s(x0) = 0 => s_1 = U_0 = U_1 = 0 | (h, g) fixed | nominal stage 10: conditions consistent and ALL of s_1..s_6, U_0..U_5 in the radical on (3,5), (1,6), (-1,-6), (2,10), (5,-3); the five targets (s_1, U_0, U_1) on the 13 pairs of `ax_sweep.sh` (11 new ones; 10 at two primes) incl. h = 0, 16h + g = 0, 8h + g = 0, g = 4h, and on the 8 guard points of (ii-b) (4 mod each prime). Not at stage 9. With levels <= 3 alone: not forced, even at stage 13 on special a-jets | `ax1_axis_orders.py`, `ax1_run.sh`, `ax_sweep.sh`, `runs/ax_slices_L10.txt`, `runs/ax_sweep.txt` |
| same in the adapted variables | (h, g) = (1, 6) | the stage-10 ideal IS the linear ideal (s_1..s_6, n_2..n_7): the symmetric jets, reduced | `ax3_adapted.py` |
| (AX)(ii-a) in the independent (chi, u) jet model (X29 exporter, no line conditions) | 3 axis-type zero-strain second jets, two primes | Killing 2-jet (alpha_y, alpha_z) in the radical at stage 10, not at stage 9: same answers and stages as M25's engine. An exact-Q run on one of them did not finish (`runs/xuQ_rab.txt`) | `xu_point_s0.py`, `runs/xu_point_s0.txt`; `xu_exactQ.py` |
| **(AX)(ii-b), both parameters (h, g) symbolic** | two parameters | one unknown s_2 after linear elimination; `[1]` at nominal stage 9 at 65521 and 32009 off the guards g, h, 16h + g, 8h + g, C3 = 192h^3 - 72h^2 g - 17hg^2 - g; loci h = 0, 8h + g = 0, C3 = 0: decided (both primes); line 16h + g = 0 at stage 10: target s_1 `[1]`, then target s_2 `[1]` with s_1 = 0 added (both primes); guard points: slices (both primes). So (ii-b) is decided for ALL (h, g), g != 0, at two primes | `ax8_lazy.py`, `axb_loci.sh`, `ax9_post.py`, `runs/axb_loci.txt` |
| (AX)(i) on slices: s(x0) != 0 impossible | (h, g, s) fixed | unit at nominal stage 10: 30 triples x 2 primes, 4 triples on the locus s = -2h x 2 primes (and M25: (3,5,7), the s-line at (3,5)); exact over Q at (1, -2, 3/2) by X29 (reproduced by the engine) | `ax_sweep.sh`, `runs/ax_sweep.txt` |
| (U) with LEVELS 1, 3 ONLY | (a, g, s) fixed, 4 slices x 2 primes | solution set of dimension 2, 1, 0 at nominal stages 8, 9, 10; EMPTY at stage 11 | `u3_umb_dim.py`, `runs/sweep_ml3.txt` |
| (S), non-symmetric sub-branch, LEVELS 1, 3 ONLY | (h, a, g) = (6, 20, 29) | unit at nominal stage 11 | `s2_s0a.py` |
| Self-similar line solutions with s a g k != 0 | all four constants unknown | none (unit mod 65521, generators of actual stage <= 7); with levels 1, 3 alone they exist | `ss1_selfsimilar.py`, `ss2_solve.py` |
| (S) at the complex locus h = +- i/2, W != 0 | (a, g) = (20, 29) | U still in the radical at stage 9 | `e1_s0_complex.py` |

## 3. What the structure says about the four statements

- (P_G), (U), (S): for the elliptic-axis theorem they are superseded by (AX) (Theorem A). As statements about arbitrary
  lines they remain open; (U) and (S) are consequences of the five explicit ODEs (levels 1, 3) at nominal stage 11 on
  slices, through one hidden compatibility condition of the level-3 system (C8 on the umbilic line: exact).
- (R*) and (S0) (W = 0 along the line): not treated beyond Section 7 of theorem.md (the complex exceptional locus is where
  the helicoid ODE has lambda' = 0 or conj; it lies in W = 0 strata; for real data it would force k = 0).
- Why no real exceptional solutions at 4h^2 + k^2 = 0: along a line it means c_1 = const conj(c_1)^3, so |c_1| is constant.

## 4. Parametric runs for (AX) and cluster jobs

Variables: the "adapted" Taylor coefficients at the axis point, a = a_1 X + a_2 X^2 + ..., m = u_c on l = 1 + p X + n_2 X^2 + ...,
s = s_0 + s_1 X + ... (symmetric jets: s_j = 0, n_j = 0, the a_j free; U(x0) = 2 n_2, U'(x0) <-> n_3). Three sub-statements:
(i) s_0 = 0; (ii-a) s_0 = 0 => n_2 = 0; (ii-b) s_0 = 0, n_2 = 0 => s_1 = 0, n_3 = 0.

| Part | Parameters | Result (mod 65521 and mod 32009 unless stated) | Files |
|---|---|---|---|
| (ii-b), generic | (h0, g0) BOTH symbolic, nominal stage 9 | after linear elimination ONE unknown s_2 is left (n_3 = c s_2, s_1 = 0) and every condition is s_2 x cofactor; Rabinowitsch for s_2: **`[1]`** (22 s) on the complement of the guards g0, h0, 16h0 + g0, 8h0 + g0, C3 = 192 h0^3 - 72 h0^2 g0 - 17 h0 g0^2 - g0 | `ax8_lazy.py --L 9 --n2zero 1`; `axb_loci.sh`, `runs/axb_loci.txt` |
| (ii-b), guard loci | one parameter each | h0 = 0: all targets vanish identically (stage 9); 8h0 + g0 = 0: `[1]` (stage 9); C3 = 0: `[1]` (stage 9, `--keep nr3 --on C`); 16h0 + g0 = 0: NOT decided at stage 9 (two unknowns s_1, s_2 left); at stage 10 target s_1 `[1]` (150 s, 2.3 GB) and then, with s_1 added to the ideal, target s_2 `[1]` (2 s) | same; `ax9_post.py --L 10 --n2zero 1 --g0 '*-16'`, `runs/ax9A_L10_msolve.txt`, `runs/ax9Aq_L10_msolve.txt` |
| (ii-b), guard points | the points where the two lines meet C3 = 0: h0^2 = 1/40 on 8h0 + g0 = 0, h0^2 = 1/188 on 16h0 + g0 = 0 (rational mod both primes) | all five targets `[1]` at stage 10 on the eight slices | `ax_sweep.sh`, `runs/ax_sweep.txt` |
| (ii-a) | (h0, g0) symbolic, stage 10 | NOT decided. Reduced system generated locally (633 s, < 0.6 GB): 25 conditions (402 - 23198 terms, degree <= 30) in (h0, g0, a_2..a_6, s_1, n_r2, n_r3), guards g0, h0, 8h0 + g0. msolve exceeds 3 GB even with one parameter (line g0 = 6: 28 conditions <= 3300 terms, killed at 3.1 GB after 244 s). Cluster job AXP2 | `ax9_post.py --L 10`, `cluster/README.md` |
| (i) | (h0, g0, s0) symbolic, stage 10 | NOT decided. Cluster: M25's job AX (its variables; guards g0, s0, h0, 2h0 + s0) and AXP1 (`ax9_post.py --s0 sym`); the guard loci h0 = 0 and s0 = -2h0 are unit on slices (6 and 4 slices, two primes). Locally the s-line at (h0, g0) = (1, 6) in the reduced adapted form exceeds 3 GB (M25 did the s-line at (3, 5) in its own variables: 191 s, 650 MB) | M25 `par_pt.py`; `ax_sweep.sh` |

Cluster jobs (`cluster/README.md`; ORCH's answers on the bulletin): AXP2, AXP1, AXPA submitted at both primes (14:49; none
had started at 15:10); M25's AX; AXL2 / AXL1 kept as fallback; AXA cancelled. AXPA (line 16h0 + g0 = 0 of (ii-b)) is no longer
needed: decided locally. After AXP2 / AX: their guard loci (commands in `cluster/README.md`).
Lessons: (1) at stage 10 every engine run with a symbolic parameter exceeds 3 GB if the elimination is done inside the
engine (`ax8_lazy.py`); generating without elimination (40 s for two parameters) and eliminating afterwards inside the 55
conditions (`ax9_post.py`) stays below 1 GB. (2) msolve must be run from the plain shell (`msrun.sh`). (3) Once a target is
known to lie in the radical, add it to the ideal before the next target (minutes -> seconds on the line 16h0 + g0 = 0).

How to make (AX) exact (not done): the conditions are Taylor coefficients of M25's generators T^k_p, D^k_p, which are exact
polynomials over Q (`swarm/M25/tower.py`); evaluating them (and their x-derivatives) at the adapted jets over Q(i), with
1/g0 as the only inverse, reproduces the systems above in characteristic 0. The expected answer is the linear ideal
(s_j, n_j); for (ii-b) the system is small (11 conditions of at most 535 terms in (h0, g0, a_2, a_3, a_4, s_2)), so a
Bezout certificate over Q is realistic there; (i) and (ii-a) are of the size of M25's AX.

## 5. Open

1. (AX) for all real (h, g, s), g != 0. Status mod p: part (ii-b) decided with both parameters symbolic, guard loci and
   guard points included, at 65521 and 32009; parts (ii-a) and (i): slices only so far; reduced parametric system
   for (ii) generated (`ax9_post.py`), msolve on the cluster (AXP2, AXP1; M25's AX for (i)); guard loci g, h, 8h + g of
   AXP2 and h, 2h + s of AX to be run afterwards (one- and two-parameter runs, listed in `cluster/README.md`).
   Then a characteristic-zero certificate (Section 4, last paragraph).
2. A crossing with W = 0 (degenerate axis, det Q = 0 along the whole axis by M22 Prop. 6): Lemma F does not apply
   (g(x0) = 0); M24's Theorem 2 still needs (P_G), (U), (S), (S0), (R*) there. A degenerate version of Lemma F (g with a
   zero at x0) was not attempted.
3. (P_G), (U), (S) as statements on lines WITHOUT an axis-type point (M24's local Theorem 0), (R*), (S0): as before.
   No structural proof found; for (U), (S) the reduction to levels 1, 3 and the hidden condition C8 are in Section 5 of
   theorem.md.
4. Equilibria with pressure: the mechanism of Lemma F (the level-1 / level-3 ODEs have a regular singular point at the
   axis crossing, with universal indicial factors) suggests the same route for X36's pressure line system; not attempted.

## Files (swarm/M27/)
`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md`;
Lemma F: `fx1_fuchs.py`, `fx2_fuchs_sym.py`, `fx3_check.py`, `fx4_remainder.py`, `fx5_h0zero.py`, `fx6_symmetric_identity.py`,
`fx7_assert.py`, `lemmaF_check.sh` (logs `runs/fx2full_K3_C2_NA7.txt`, `runs/lemmaF_check.txt`);
(AX), slices: `ax1_axis_orders.py`, `ax1_run.sh`, `ax_sweep.sh`, `ax3_adapted.py` (adapted variables), `ax5_subsets.py`,
`ax6_fix_a.py`; (AX), parametric: `ax8_lazy.py` (lean engine with elimination; sub-case (ii-b) at stage 9), `axb_loci.sh`,
`ax9_post.py` (generate, then eliminate: best generator at stage 10), `ax2_par.py` (M25's variables), `ax4_adapted_par.py`
(adapted variables, no elimination); independent (chi, u) model: `xu_point_s0.py`, `xu_exactQ.py`;
line statements: `u1_look.py`, `u2_umb_slice.py`, `u3_umb_dim.py`, `u4_C8.py`, `s1_look.py`, `s2_s0a.py`, `e1_s0_complex.py`,
`sweep_ml3.sh`; self-similar: `ss1_selfsimilar.py`, `ss2_solve.py`;
helpers: `m27lib.py` (M25's engine by path), `msrun.sh` (msolve outside `ulimit -v`, RSS watchdog), `sgrun.sh` (Singular, same).

Reproduce the central items:

    swarm/M27/lemmaF_check.sh                                                # all machine checks behind Lemma F (5 min)
    swarm/sw run M27 swarm/M27/fx6_symmetric_identity.py                     # Fact 1 (exact, 1 s)
    swarm/sw run M27 swarm/M27/fx2_fuchs_sym.py --K 3 --C 2 --NA 7 --tag fx2full   # Lemma F: all coefficients symbolic (4 min)
    swarm/sw run M27 swarm/M27/fx5_h0zero.py swarm/M27/runs/fx2full_K3_C2_NA7.pkl  # the case h(x0) = 0
    swarm/sw run M27 swarm/M27/fx7_assert.py                                 # table of Lemma F asserted against that pickle
    swarm/sw run M27 swarm/M27/fx4_remainder.py                              # orders of the nonlinear remainder
    for j in 2 3 4 6 7; do swarm/sw run M27 swarm/M27/fx3_check.py $j 1; swarm/sw run M27 swarm/M27/fx3_check.py $j 2 2; done
    swarm/M27/ax1_run.sh 10 1 6 65521 --jmax 7                               # (AX) second part on a slice
    swarm/M27/axb_loci.sh 32009                                              # (AX)(ii-b): generic part and guard loci at stage 9
    swarm/sw run M27 swarm/M27/ax9_post.py --L 10 --n2zero 1 --g0 '*-16' --tag ax9A   # (ii-b) on the line 16h0 + g0 = 0, then
    swarm/M27/msrun.sh swarm/M27/runs/ax9A_L10_s1v.ms 900 3                  #   target s_1 ([1]); for s_2 append ",s1v" to the system
    swarm/sw run M27 swarm/M27/u4_C8.py                                      # umbilic hidden condition C8 (exact)
