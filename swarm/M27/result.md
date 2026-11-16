# M27 result: the finite statements of the stellarator-symmetric vacuum case, by structure

Status (16 Nov 2026, draft kept current): **one structural theorem is proved; it replaces the three finite statements
(P_G), (U), (S) of the elliptic-axis theorem by ONE pointwise statement (AX) at the axis crossing of the symmetry line,
with two or three parameters. (AX) itself is not proved (exact mod p on slices; parametric jobs listed).** The four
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

| Statement | Parameters | Result | Files |
|---|---|---|---|
| (AX), second part: s = 0 at the point => s_1 = U_0 = U_1 = 0 | (h, g) fixed | at nominal stage 10: conditions consistent, and ALL of s_1..s_6, U_0..U_5 in the radical, on (3,5), (1,6), (-1,-6), (2,10), (5,-3) (p = 65521; the last four also p = 32009). Not at stage 9. With levels <= 3 alone nothing is forced at stages 9, 10 | `ax1_axis_orders.py`, `ax1_run.sh`, `runs/ax_slices_L10.txt` |
| same, adapted variables (a_j, s_j, n_j) | (h, g) = (1, 6) | the stage-10 ideal IS the linear ideal (s_1..s_6, n_2..n_7): the symmetric jets, reduced (33 s, 23 variables) | `ax3_adapted.py` |
| (AX), first part: s != 0 excluded | M25: (3,5,7) slice; (3,5) with s symbolic | unit at nominal stage 10 (M25 result.md Sec. 5) | M25 `par_pt.py`; cluster job AX (all three parameters) pending |
| (U) with LEVELS 1, 3 ONLY | (a, g, s) fixed, 4 slices x 2 primes | solution set of dimension 2, 1, 0 at nominal stages 8, 9, 10; EMPTY at stage 11 | `u3_umb_dim.py`, `runs/sweep_ml3.txt` |
| (S), non-symmetric sub-branch, LEVELS 1, 3 ONLY | (h, a, g) = (6, 20, 29) | unit at nominal stage 11 (1, 3, 8, 13 conditions on (k', U_re, k'') at stages 8-11) | `s2_s0a.py` |
| Self-similar line solutions (k, h ~ 1/x, g ~ 1/x^2, a const) with s a g k != 0 | all four constants are unknowns | none: unit ideal mod 65521 with the generators of actual stage <= 7; with levels 1, 3 alone they exist | `ss1_selfsimilar.py`, `ss2_solve.py` |
| (S) at the complex locus h = +- i/2 (4h^2 + k^2 = 0), W != 0 | (a, g) = (20, 29) | U_re, U_im still in the radical at stage 9: the locus is not exceptional there | `e1_s0_complex.py` |

Parametric (AX) runs: see Section 4.

## 3. What the structure says about the four statements

- (P_G), (U), (S): for the elliptic-axis theorem they are superseded by (AX) (Theorem A). As statements about arbitrary
  lines they remain open; (U) and (S) are consequences of the five explicit ODEs (levels 1, 3) at nominal stage 11 on
  slices, through one hidden compatibility condition of the level-3 system (C8 on the umbilic line: exact).
- (R*) and (S0) (W = 0 along the line): not treated beyond Section 7 of theorem.md (the complex exceptional locus is where
  the helicoid ODE has lambda' = 0 or conj; it lies in W = 0 strata; for real data it would force k = 0).
- Why no real exceptional solutions at 4h^2 + k^2 = 0: along a line it means c_1 = const conj(c_1)^3, so |c_1| is constant.

## 4. Parametric runs for (AX) and cluster jobs

(to be completed: `NOTES.md` has the running log)

## 5. Open

1. (AX) for all real (h, g, s), g != 0: mod p for all parameters (cluster jobs AX of M25 and AXA of this lane), then a
   characteristic-zero certificate. In the adapted variables the expected answer is the linear ideal (s_j, n_j).
2. A crossing with W = 0 (degenerate axis): Lemma F does not apply (g(x0) = 0); a degenerate version was not attempted.
3. (P_G), (U), (S) on lines without an axis-type point, (R*), (S0): as before.

## Files (swarm/M27/)
`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md`;
Lemma F: `fx1_fuchs.py`, `fx2_fuchs_sym.py`, `fx3_check.py`, `fx4_remainder.py`, `fx5_h0zero.py`, `fx6_symmetric_identity.py`
(logs `runs/fx2*.txt`); (AX): `ax1_axis_orders.py`, `ax1_run.sh`, `ax2_par.py` (M25's variables, parametric), `ax3_adapted.py`,
`ax4_adapted_par.py` (adapted variables, parametric), `ax5_subsets.py`; line statements: `u2_umb_slice.py`, `u3_umb_dim.py`,
`u4_C8.py`, `s1_look.py`, `s2_s0a.py`, `e1_s0_complex.py`, `sweep_ml3.sh`; self-similar: `ss1_selfsimilar.py`, `ss2_solve.py`;
helpers: `m27lib.py` (M25's engine by path), `msrun.sh` (msolve outside `ulimit -v`).

Reproduce the central items:

    swarm/sw run M27 swarm/M27/fx6_symmetric_identity.py                     # Fact 1 (exact, 1 s)
    swarm/sw run M27 swarm/M27/fx2_fuchs_sym.py --K 3 --C 2 --NA 7           # Lemma F: all coefficients symbolic (4 min)
    swarm/sw run M27 swarm/M27/fx5_h0zero.py swarm/M27/runs/fx2_K3_C2_NA7.pkl   # the case h(x0) = 0
    swarm/sw run M27 swarm/M27/fx4_remainder.py                              # orders of the nonlinear remainder
    for j in 2 3 4 6; do swarm/sw run M27 swarm/M27/fx3_check.py $j 1; swarm/sw run M27 swarm/M27/fx3_check.py $j 2 2; done
    swarm/M27/ax1_run.sh 10 1 6 65521 --jmax 7                               # (AX) second part on a slice
    swarm/sw run M27 swarm/M27/u4_C8.py                                      # umbilic hidden condition C8 (exact)
