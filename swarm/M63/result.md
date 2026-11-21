Last updated 2026-11-21 10:21 by M63 (Claude Fable 5.2)

# M63 result: why stage 10 is five functions on the stage-9 variety (ledger U1)

Exploration lane. Evidence words as in `rules/COMMON.md`; "hand proof" = written here, not refereed. Nothing here
has been read by a referee. "Explains the count" and "decides (i)" are kept apart: Sec. 1-6 explain, Sec. 7 is the
decision question, which stops.

## 0. Summary

- **The count 5 is explained, for all parameters with h g s != 0, by a triangular structure of the invariant
  stage-10 system.** Order the 12 even conditions (coefficients of x^a y^b z^c in Phi_6, a odd) by the z-exponent c.
  The level-9 kernel reaches only c = 0 and fills those three rows. The five free coordinates of the stage-9 fibre
  reach the rows c = 1, 2, 3 with **leading terms that are constant-coefficient operators applied to harmonic data,
  with coefficients 2688 s, 2688 (2h+s), -336 g, 1680 h, 2240 h s**. Two of the five (the two harmonic,
  z-independent ones) land on the single harmonic polynomial Re(x+iy)^5 z, so one combination is invisible. Rank on
  the nine z-type rows: 2 (c = 1) + 1 (c = 2) + 1 (c = 3) = 4; cokernel 9 - 4 = 5.
- **The ranks never change on the stage-9 cover**: for h g s != 0 the rank is 4 at every jet (a polynomial identity
  in the jet), so dim coker = 5 everywhere; exceptional sets are parameter loci (s = 0, h = 0, g = 0), plus one
  jet-dependent function Omega_0 on s = 0.
- **The five functionals are explicit**, four with constant coefficients:
  [x z^5], [x y z^4], 3[x^3 z^3] + [x y^2 z^3], [x^3 y z^2] + [x y^3 z^2] - 12(h+2s)[x^3 z^3], and a fifth on the
  c = 1 rows with one jet-dependent coefficient. In jet terms: one essential z-free condition per stage 5..9,
  differentiated 5, 4, 3, 2, 1 times along the axis.
- **Two engines.** In CORE10 (M31's line model) the same five functions appear: core[8] = const [x z^5] Phi_6,
  core[5] = const [x y z^4] Phi_6, core[9], core[6] in the span of the four constant functionals, core[17] = the
  fifth. For (ii-a): M52's unexplained non-unit N17 is Omega_0.
- **Decision question: stops.** Each single functional vanishes on a hypersurface of the cover (census); the five
  have to be intersected on a 3-fold, which is the K63 wall. The structure gives meaning, not a shortcut.

## 1. Setting

Vacuum witness system (M16/M18): chi harmonic, B = grad chi, div u = 0, [u, B] = 0, u.B = 1;
Psi = Delta(u.grad|grad chi|^2), Phi_k = its degree-k part on stage-(k+3) jets (M18 Lemma 1). Axis-type normal form
B0 = u0 = e_z, Hess chi(0) = [[-P, h, 1], [h, P, 0], [1, 0, 0]], grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]];
invariant jets (half-turn about e_x): P = u11 = 0, u12 = h - g/2, u21 = 2s - h + g/2 (M40 Sec. 0). zeta = x + i y,
Delta_2 = d_xx + d_yy. A = [A_free | A_9] and b: the affine stage-10 system of M40's `m40_ext10.py` at an invariant
stage-9 jet y (5 free coordinates of levels 7-8, 7 level-9 kernel coordinates).

## 2. The level-9 block (brief, step 1, first item)

**Symbol kernel at an axis-type point** (hand proof; M18 Lemma 2 (i) is for a != 0 and degenerates here):
K_n = { chi = f(x,y) + z k(x,y), u = (z k_x + psi_y, z k_y - psi_x, -k) : f in H_n(x,y), k in H_(n-1)(x,y) harmonic,
psi in P_n(x,y) }, dimension n + 5. Canonical basis used throughout: s(psi) = (0, rot psi), g(f) = (f, 0),
kk(k) = (z k, (z k_x, z k_y, -k)). Invariant part: psi even in y, f = Im zeta^n, k = Re zeta^(n-1).

**First-generation transfer** (hand proof from M18 Remark 2; exact for n = 9 with (h, g, s) symbolic at P = u11 = 0:
`e7_indep.py`; equal to M40's A_9 at two slices: `e1_explore.py`):

    T_(n+1)(s(psi)) = 2 d_y Delta_2 psi,   T_(n+1)(g(f)) = 0,   T_(n+1)(kk(k)) = 8 (u11 - P) k_xx + 8 (h + s) k_xy.

All three are z-free, for every axis-type second jet. So A_9 is zero on the nine z-type rows and has rank 3 on
(5,1,0), (3,3,0), (1,5,0) for ALL (h, g, s); its rank never changes. This is why four of the seven level-9
directions enter no stage-10 condition: ker T_10 = { g(Im zeta^9), s(Re zeta^9), s(x^9), kk(Re zeta^8) + s(psi_d) },
Delta_2 psi_d = -4(h+s) k_x. The same holds at every level: ker T_(n+1) on the even part of K_n has dimension 4.

## 3. The z-type rows are the linearised odd system on the re-centring vector (step 1, "prove or disprove")

**Hand proof (elementary; unrefereed).** Psi is a translation-covariant differential operator, so for every polynomial
pair y: d_z Psi_(k+1)(y) = D Psi_k(y)[d_z y]. With the Frenet correction rho (an infinitesimal rotation;
rho.Psi_k(y) = D Psi_k(y)[rho y] vanishes on stage-(k+4) jets) and xi(y) := (d_z + rho) y:

    c [Phi_6(y)]_(x^a y^b z^c) = [ D Phi_5(y)[xi(y)] ]_(x^a y^b z^(c-1))      for the nine z-type monomials.

xi(y) is the re-centring vector of M32 Lemma 5 / M37 Prop. T: odd, tangent to the stage-8 scheme, second-jet part
v(y) = (q + 4hs, -q + (g - 4h)s) (M40 Lemma 1). So the nine z-type conditions are exactly the nine stage-9 rows of
M40's linearised odd system M(y) applied to xi(y); the rows of stages <= 8 vanish on xi(y) automatically. With
Sec. 2 (the three z-free rows are always solvable):

    y extends to an invariant stage-10 jet  <=>  M(y) xi(y) = 0 for some point of the fibre.

The level-9 coordinates enter xi through d_z(level-9 kernel) = a g-type element of level 8, which T_9 kills: the
jet-side reason for A_9 = 0 on the z-type rows.
Check inside M40's engine (CLAIM; `e9_theta.py`, (3,5,7) mod 65521, 5 orbits, random fibre points): solving
M(y) x = (0; c [Phi_6]_z-type) gives rank M = 28 and (x_P, x_u11) = v(y) exactly.

## 4. The structure of the free block (step 1, the degeneracy)

Free directions of the stage-9 fibre in canonical coordinates (the same at every jet; they are tangent to the
stage-9 variety identically in the jet):

    G  = g(Im zeta^8),   SH = s(Re zeta^8),   SB = s(x^8),   K = kk(Re zeta^7) + s(-(h+s)(x^2+y^2) Re zeta^6),
    X0 = (2h+s) g(Im zeta^7) - s s(Re zeta^7) + a jet-dependent level-8 stream compensation.

(M40's free coordinates e8_0, e8_2, e8_5, e8_6 and e7_4 / e7_0 are G, SB, SH - SB, K and X0 up to constants and
stream terms; `runs/e1_3_5_7_p32003.txt`.)

**Columns on the z-type rows of stage 10** (polynomial identities in the jet and in (h, g, s)):

| direction | c = 1 (x^5, x^3y^2, xy^4) | c = 2 (x^3y, xy^3) | c = 3 (x^3, xy^2) | c = 4, 5 |
|---|---|---|---|---|
| G | 2688 s Re zeta^5 | 0 | 0 | 0 |
| SH | 2688 (2h+s) Re zeta^5 | 0 | 0 | 0 |
| SB | -336 g x^5 | 0 | 0 | 0 |
| K | (-1344 q + alpha) Re zeta^5 - 2688 h(h+2s) x^5 + 13440 h(h+2s) x y^4 | 1680 h Im zeta^4 | 0 | 0 |
| X0 | degree 4 in (h,g,s, 3-jet), 20 terms per row | affine in q; [x^3y] + [xy^3] = 26880 h s (h+2s) | 2240 h s Re zeta^3 | 0 |

alpha = 1344h^2 - 504hg - 6720hs + 1344gs + 2688s^2 - 168; q = 2[x^2]u_z = 2 nr2.

Evidence:
- G, SH, SB, K: **exact**, two independent engines: M40's engine with (h, g, s) and the low jet symbolic, identical
  integer polynomials at p = 67108859 and 67108837 (`e3_freeblock.py`, `runs/e3_sym_p*.txt`), and a sympy
  computation over Q from the definitions with (h, g, s) and the general invariant 3-jet symbolic, no code of
  M16/M21/M40 (`e7_indep.py`, `runs/e7_indep.txt`; negative control included).
- G, SH, SB also by **hand proof** (NOTES.md H4 and item 8): for a z-independent free element delta_n the z-part of
  its second-generation transfer is T_(n+1)(eps_n), eps_n = d_z delta_(n+1) + rho delta_n in K_n^odd, and
  g(f) -> 8 s f_xxy + 8 u11 f_xxx;   s(psi) -> -8 (2h+s) psi_xyy - 2 (h + tau) d_x Delta_2 psi (+ terms with P, u11).
  With tau = g/2 - h: -g d_x Delta_2 psi. So the three "pivots" are the strain s, 2h + s, and g = 2(h + tau) = W(0)/2.
- X0 (third generation): **CLAIM**, M40's engine symbolic at the two primes; **exact at 6 random rational points**
  in the independent engine (`e8_indep3.py`, `runs/e8_indep3.txt`: zeros at c = 4, 5, the c = 3 pivot 2240 h s, the
  c = 2 sum, and Omega below).

**Answers to the brief's questions.**
- *Why rank 4 and not 5 on the z-type rows.* G and SH are the two harmonic z-independent directions; the second
  generation maps harmonic data to harmonic polynomials by a third-order constant-coefficient operator, and the
  c = 1 rows contain one harmonic polynomial (Re zeta^5). So

      F8 := (2h+s) G - s SH = ( chi = (2h+s) f,  u = s grad f ),  f = Im zeta^8,

  has zero column on all nine z-type rows, for all parameters and all jets (exact, both engines). Rank <= 4 always.
- *Rank exactly 4.* For h g s != 0: G (c = 1, Re zeta^5), SB (c = 1, x^5), K (c = 2 pivot 1680 h), X0 (c = 3 pivot
  2240 h s) are independent. So rank A = 3 + 4 = 7 and dim coker A = 5 **at every invariant stage-9 jet over
  h g s != 0** (not only at sample orbits; K20 does not apply to this rank because it is an identity in the jet).
  Evidence: rank <= 4 and rank >= 3 are exact; "= 4" has the evidence level of the X0 pivot (CLAIM symbolic at two
  primes, exact at six rational points). None of the constants 2688, 336, 1680, 2240 is divisible by a prime > 7,
  so the statement also holds mod every prime used in the project's censuses.
- *The 5-dimensional kernel of A*: ker T_10 on the level-9 kernel (Sec. 2, four directions) and F8 with a level-9
  stream compensation. F8 is the level-8 copy of the free level-7 coordinate X0 of stage 9; the same pattern repeats
  one level up at each stage ("4 new top-level directions + 1 persistent harmonic direction"). No symmetry was
  found behind F8; its form is delta u = (s/(2h+s)) delta B on harmonic z-independent data (heuristic reading).
- *What the free block depends on*: the 2-jet only for G, SH, SB and for the pivots of K and X0; q for K's c = 1
  row and X0's c = 2 rows; the 3-jet ([x^2]u_y, [xy]u_x, [x^2y]chi, q) for X0's c = 1 rows. Never the 4-jet.
- *Where the ranks change* (from the table):
  - h g s != 0: nowhere on X9.
  - s = 0 (h g != 0): G and the c = 3 term of X0 vanish; X0 + q K has only c = 1 entries. Rank 4 iff
    Omega_0 := Omega at s = 0 (Sec. 5) = -6720 h (2 [x^2]u_y + 3 [xy]u_x - 20 h q) != 0; where Omega_0 = 0 the
    rank is 3 and the cokernel has dimension 6 (the sixth functional is l5o of Sec. 5). At (1,6,0) mod 65521
    Omega_0 != 0 at all 338 jets (`runs/e4_1_6_0_p65521.txt`); the locus Omega_0 = 0 on the cover was not computed.
  - h = 0: K falls into the span of Re zeta^5 z and X0 loses its c = 3 term: rank <= 3, cokernel >= 6 (not followed).
  - g = 0 (outside (AX)): SB invisible.
- *Why the left kernel is constant at s = 0 and not at s != 0*: Sec. 5.

## 5. The five functionals (step 2)

Left kernel of A (supported on the z-type rows), verified as identities on all five columns (`e3_freeblock.py`):

    l1 = [x z^5]
    l2 = [x y z^4]
    l3 = 3 [x^3 z^3] + [x y^2 z^3]                         (Delta_2 of the z^3 part)
    l4 = [x^3 y z^2] + [x y^3 z^2] - 12 (h+2s) [x^3 z^3]   (Delta_2 of the z^2 part, corrected)
    l5 = l5o - Omega / (2240 h s) [x^3 z^3],   l5o = [x^3y^2z] + 2[xy^4z] - 2 (h+2s) ([x^3yz^2] - [xy^3z^2]),
    Omega = -13440 h [x^2]u_y - 20160 h [xy]u_x + 53760 s [x^2y]chi + q (134400h^2 + 134400hs - 107520s^2)
            + 967680h^3s - 436800h^2gs + 322560h^2s^2 - 430080hgs^2 - 967680hs^3 - 40320hs + 3360gs.

The five obstruction functions on the stage-9 variety: F_i = l_i Phi_6 (i <= 4), F5 = 2240 h s l5o Phi_6 -
Omega [x^3z^3] Phi_6. They do not depend on the free or level-9 coordinates (checked at every orbit with random
values), and "all F_i = 0" agrees with M40's pointwise test rank [A|b] = rank A at every orbit of (3,5,7) mod 65521
and (2,-3,5) mod 65519 (`e4_functions.py`, `runs/e4_*.txt`; CLAIM).

- **s != 0 against s = 0.** Four functionals are constant in the jet for all parameters; the fifth has the single
  jet-dependent coefficient Omega/(2240 h s), which exists because X0 is eliminated with the c = 3 pivot 2240 h s.
  At s = 0 that pivot is zero, both c = 3 rows are free, and the left kernel is spanned by coordinate functionals:
  [xz^5], [xyz^4], [x^3z^3], [xy^2z^3], [x^3yz^2] + [xy^3z^2] (the prior-art observation; here for all (h, g) with
  h g != 0 and Omega_0 != 0).
- **In jet terms.** By Sec. 3 applied c times, the coefficient of z^c x^a y^b in Phi_6 is, up to the factor c!, the
  c-th derivative along the axis (Frenet-transported) of the z-free part C_(6-c) of the stage-(10-c) condition. The free coordinates
  absorb: all of C_6 (c = 0); the harmonic part and x^5 of d_l C_5; the harmonic part of d_l^2 C_4 and of
  d_l^3 C_3; nothing of d_l^4 C_2, d_l^5 C_1. So the five functions are
  d_l^5 C_1, d_l^4 C_2, Delta_2 d_l^3 C_3, Delta_2 d_l^2 C_4 (corrected), and d_l C_5 modulo (harmonic, x^5):
  **one essential z-free condition per stage 5, ..., 9, differentiated 5, ..., 1 times along the axis.**
  The same bookkeeping at stage 9 gives 5 (the "5 equations in 5 unknowns" of M32) and 12 at stage 11; both
  structures were then found in the engine (Sec. 9, item 3).
- **v in Pi (M40 Theorem 2).** Where rank M(y) = 28, x -> (x_P, x_u11) of M(y)^(-1)(0; w) is a linear map Theta_y
  from the z-type rows to k^2 that kills A_free (v does not depend on the fibre), so it factors through the
  5-dimensional cokernel and Theta_y([b]) = v(y) (checked, Sec. 3). **v in Pi carries the 2-dimensional quotient
  (dP, du11) of the obstruction class of xi(y); the other 3 dimensions are the class of xi modulo fibre motions in
  the odd tangent vectors of the stage-8 scheme with zero second-jet part.** Reading of the last clause: heuristic.
- **d_x along the symmetry line (I1)**: not computed. The cokernel lives on z-type rows and is organised by the
  z-exponent, so the compact form is along the axis (d_z), not along the symmetry line; I1 as stated mixes the
  three absorbed z-free rows with the rest. (M31's line model nevertheless ends in the same functions, Sec. 6.)
- **Lq, Lq' and core[7], core[11], core[16]**: not explained (optional item, not attempted beyond noting
  Lq = P'(0) - h^2 + hg).

## 6. Two engines

- **(i), CORE10** (`e5_core10_match.py`, `runs/e5_*.txt`; CLAIM: (3,5,7) mod 65521 and (2,-3,5) mod 65519).
  The minimal polynomial (degree 536) of T = nr2 + c ni2 over the fibre is the same in CORE10 (Singular) and in
  M40's engine with nr2 = q/2, ni2 = -r/2: the 536 jets are identified (this also confirms ni2 = -r/2 in a second
  engine). As functions on the 536 points:
  F1 = const core[8];  F2 = const core[5];  F3 in span(core[8], core[9]);  F4 in span(core[5], core[6], core[8], core[9]);
  F5 not in span CORE10 and Omega F3 not in span CORE10, but Omega F3 in span(CORE10, F5): a combination
  F5 + const Omega F3 lies in span CORE10, i.e. core[17] is the fifth functional with another combination of the
  two c = 3 rows as pivot row. So **span CORE10 = span(F1, ..., F4) + one version of the fifth**: the two
  engines produce the same five functions, and CORE10's rows have jet meanings
  (core[8] = [x z^5] Phi_6, core[5] = [x y z^4] Phi_6 up to constants).
- **(ii-a), M52's chart AN** (`e10_m52_match.py`, `runs/e10_1_6_0_p65521.txt`; CLAIM, (1,6) mod 65521). The minimal
  polynomial of nr2 over the fibre agrees (338 jets identified). The chart's rows are not constant combinations of
  the five functionals (the chart has nr2- and s1v-dependent pivots; only c15 lies in span{nr2^k F_j, |k| <= 1}).
  But **nr2 N17 = const Omega_0 on the 338 points**: M52's non-unit N17 (the a6v-coefficient of the dropped row
  c17) is the coefficient with which the last free direction enters the c = 1 rows at s = 0.
- **Ledger U3 (monomial pivots)**: in M40's model the pivots of the stage-10 free block are 2688 s, -336 g, 1680 h,
  2240 h s: constants times parameter monomials, because each is the coefficient of a harmonic leading term built
  from one or two entries of the second jet. At s = 0 the last two become h q (nr2) and Omega_0 (non-unit), as in
  M52. This is a candidate explanation of U3 for the top stage (heuristic for CORE10's own coordinates).

## 7. The decision question (step 3): where it stops

- The description gives (i) pointwise as "F1 = ... = F5 = 0 has no solution on X9 with g s != 0", with explicit
  F_i; by Sec. 5 this contains M40's (R_A) through Theta_y. It gives no reduction in the number of parameters and
  no functional that is a unit:
- **Single functionals vanish on hypersurfaces** (`e6_census.py`, `runs/e6_census_p43.txt`, `runs/e6_census_p47.txt`;
  exact mod p at random F_p-points with reduced fibres of degree 536): mod 43, 70 points: core[8], core[5], core[9],
  core[6], core[17] have a zero on V9 at 3, 3, 1, 2, 1 points (1.6 expected for a hypersurface); mod 47, 47 points:
  2, 1, 1, 1, 0 points (1.0 expected); never all five. So the norm of each F_i over the fibre is not a parameter
  monomial (for core[17] one prime only).
- Hence (i) for all parameters needs the common zeros of five functions on the 3-dimensional cover X9 -> A^3:
  pairs meet in curves, triples in points, and emptiness of the full intersection is the elimination that walls
  every plane (K63). The structure names the functions; it does not remove the elimination. Same for the first
  target of (ii-a) with the five constant functionals on the 2-dimensional cover.
- What the structure does give for the decision: (a) for (ii-a) the five constant functionals are necessary
  conditions at EVERY jet with s = 0 (also where Omega_0 = 0), so "V9 + five constant-coefficient functions" is a
  sound necessary subsystem that needs neither M52's row c17 nor nr2-dependent pivots; (b) explicit exceptional
  loci of the linear algebra (s = 0, h = 0, Omega_0 = 0), all in parameter space or given by one named function;
  (c) meanings for CORE10's rows, e.g. the lowest-degree row core[8] is the fifth axis-derivative of the stage-5
  condition.

## 8. What failed, and what was not done

- M52's rows as constant combinations of the s = 0 functionals: false (rank 5 + 5 = 10); explained by the chart's
  non-constant pivots; only N17 = Omega_0 / nr2 and c15 were matched.
- A hand proof of the third-generation column X0 (pivot 2240 h s, Omega): not done; engine at two primes plus exact
  rational points only.
- A census pass with vdim(std(G + f)) per function was too slow (killed after 4 min for 8 points); replaced by
  gcd(C_f(T), minpoly(T)) (9 s per point).
- 40 of 110 random fibres mod 43 had vdim 535/534 or a non-reduced fibre and were skipped; this rate (about 1/3) is
  higher than the four known drop planes explain (not looked into).
- Not attempted: h = 0 in detail; d_x along the symmetry line; Lq, Lq'; the non-invariant sector; a second prime
  for the stage-9 and stage-11 structure runs.

## 9. What this says about the structure (graded)

1. (exact / CLAIM as in Sec. 4) Stage 10 over stage 9 is not "12 conditions against 12 unknowns" but a triangular
   system for the z-exponent filtration: level 9 reaches z^0, the z-independent level-8 directions z^1, the k-type
   level-8 direction z^2, the level-7 direction z^3; on harmonic data the leading terms are constant-coefficient
   operators with coefficients s, 2h+s, g, h, hs.
2. (exact) The obstruction count is forced by harmonicity: per z-exponent there is one harmonic polynomial of the
   right parity, so at most one dimension is absorbed per generation (plus x^5 by the one non-harmonic stream).
3. (CLAIM: M40's engine, (h,g,s) symbolic, one prime; `runs/e3_sym_stage9.txt`, `runs/e3_sym_stage11.txt`) **The
   same structure holds at stages 9 and 11**, with one universal pattern. For the free directions of level n = L - 2
   (and X0 of level n - 1) of stage L:

       g(f)      -> 8 s f_xxy z                                   (1680 s Re zeta^4, 2688 s Re zeta^5, 4032 s Re zeta^6)
       s(psi)    -> (-8 (2h+s) psi_xyy - g d_x Delta_2 psi) z     (harmonic: 8 (2h+s) psi_xxx; psi = x^n: -g n(n-1)(n-2) x^(n-3))
       kk(k)     -> -8 h k_xxy z^2 + (z^1 part)                    (960 h Im zeta^3, 1680 h Im zeta^4, 2688 h Im zeta^5)
       X0        -> (8/3) h s f_xxxy z^3 + (z^2, z^1 parts)        (960 h s Re zeta^2, 2240 h s Re zeta^3, 4480 h s Re zeta^4)
       (2h+s) g(f) - s s(conj) -> 0 on every z-type row;  nothing reaches z^4 and higher,

   (f = Im zeta^n, conj = Re zeta^n, k = Re zeta^(n-1); in the X0 line f = Im zeta^(n-1) and X0 is normalised as
   (2h+s) g(f) - s s(Re zeta^(n-1)) plus its stream compensation; values listed for L = 9, 10, 11)

   and the non-harmonic parts come with the same factors 2(h+2s) and 12(h+2s) (checked at stages 9 and 10). So V9
   is cut out of the stage-8 variety by the five analogous functionals ([z^5], [y z^4], [x^2z^3] + [y^2z^3], ...);
   each stage has 4 new free directions + 1 persistent one; stage 11 has 16 z-type rows of which 4 dimensions are
   absorbed: 12 new functions. The new functions of stage L are the axis derivatives of orders 1..(L-5) of
   essential z-free conditions of the earlier stages (heuristic beyond the three stages computed).
   Why the leading terms are harmonic: a constant-coefficient operator in (x, y) maps harmonic polynomials to
   harmonic ones, and each linear factor of the background is converted by the final Laplacian,
   Delta_2(x h) = 2 h_x for harmonic h (hand computation H4; heuristic as a general statement).
4. (CLAIM, two engines) CORE10's five functions are these axis derivatives; the (i) problem in M31's coordinates and
   in M40's coordinates is the same five functions on the same 536 points.
5. (heuristic) The difference between (i) and (ii-a) is visible in the pivots: at s = 0 the symmetric direction
   g(f) becomes invisible in the second generation (coefficient 8 s) and the c = 3 pivot 2240 h s vanishes; the
   elimination then needs q = 2 nr2 and Omega_0 as pivots, which is M52's nr2^k and N17.
6. (CLAIM) No functional is a unit on the cover; nothing in the structure found here replaces the elimination.

## 10. New ideas, and observations not explained

Ideas:
- **I-a. Axis-derivative tower.** Write the essential conditions as functions of the arclength l along the axis:
  a(l) := [x] C_1(l) gives the stage-6, 8, 10 functions a'(0), a'''(0), a^(5)(0) (= core[8]); similarly [xy] C_2,
  Delta_2 C_3, Delta_2 C_4. First test: identify a(l) with M37's Lemma H / Lemma C quantities at low order
  (is C_1 = 0 the axis lemma?). If the essential conditions close up as an ODE system in finitely many functions
  modulo the absorbed parts, (i) becomes a statement about that system; if they do not close, that is the reason
  each stage adds five new functions.
- **I-b. Predicted count for general jets** (a test of item 3 above outside the invariant sector): at general
  (non-symmetric) axis-type stage-9 jets the same bookkeeping gives 21 z-type rows, 9 free directions of rank 7,
  cokernel 14 at stage 10 (5 in the invariant sector + 9 in the odd one), and 8 new functions at stage 9. Test with
  M36's general jets (rho_10) or with the odd rows of M40's engine. Stage 11 in the invariant sector (12 new
  functions) is the relevant count for the pressure statements, which are decided at stage 11 (K6).
- **I-c. (ii-a) without the row c17 and without nr2-pivots**: export V9 and the five constant functionals from
  M40's model (they are necessary at every jet with s = 0) and measure the F4 cost on M52's lines against chart AN.
- **I-d. Weights from the structure**: the bigrading (transversal degree, z-exponent) is the natural candidate for
  the Kummer weights of K70 on CORE10 (the rows core[8], core[5], core[9], core[6], core[17] have z-exponents
  5, 4, 3, 2, 1 and degrees 7, 8, 9, 10, 11).
- **I-e. U3**: check that CORE10's eighteen pivot monomials are products of the leading coefficients s, g, h, hs of
  the lower stages (the same computation as `e3_freeblock.py` at stages 5-9).

Not explained:
- Why the non-harmonic parts come with the same factor: 2(h+2s) (K, c = 1 against c = 2) and 12(h+2s) (X0, c = 2
  against c = 3), at every stage computed; and the constant 8/3 in the third-generation pivot.
- What F8 = (chi = (2h+s) f, u = s grad f) means; 2h + s = 0 is one of M40's degree-drop planes.
- The affine factors Lq, Lq'; the exact identities for core[7], core[11], core[16].
- The high rate of degenerate fibres mod 43.

## 11. Suggested next routes; uses of the tools

- `e3_freeblock.py` gives the free block of any stage as polynomials with (h, g, s) symbolic in 40 s: run it one
  stage down (stage 9 over stage 8) to get the five equations of V9 in the same form, and one stage up when a
  stage-11 model exists.
- `e5_core10_match.py` / `e10_m52_match.py`: compare any two engines on a fibre as functions on the jets through a
  separating coordinate; usable for M50's core, X37's charts, pressure cores.
- `e6_census.py`: single-function or sub-family censuses in CORE10 at 9 s per point (which subsets of the five
  functions already have empty common zero set over F_p-points; pairs and triples were not run).
- `e7_indep.py`, `e8_indep3.py`: an independent exact engine for generation transfers at axis-type points (sympy,
  no jet library); extends to other levels by changing n.
- For a referee: Sec. 3 and the hand proofs H4 / item 8 of NOTES.md are short; Sec. 4's X0 row is the part that
  rests on one engine symbolically.

## 12. Files (all in `swarm/M63/`, in git; logs are `.txt`)

`NOTES.md` (derivations H0-H4, items 1-11); `m63lib.py`; `e1_explore.py` (`runs/e1_3_5_7_p32003.txt`);
`e2_columns.py` (`runs/e2_3_5_7_p32003.txt`, superseded by e3); `e3_freeblock.py` (`runs/e3_sym_p67108859.txt`,
`runs/e3_sym_p67108837.txt`, `runs/e3_3_5_7.txt`, `runs/e3_sym_stage9.txt`, `runs/e3_sym_stage11.txt`; the two
stage-10 logs were written before the last argument L was added and are unchanged by it); `e4_functions.py` (`runs/e4_3_5_7_p65521.txt`,
`runs/e4_2_m3_5_p65519.txt`, `runs/e4_1_6_0_p65521.txt`); `e5_core10_match.py` (`runs/e5_3_5_7_p65521.txt`,
`runs/e5_2_m3_5_p65519.txt`); `e6_census.py` (`runs/e6_census_p43.txt`, `runs/e6_census_p47.txt`);
`e7_indep.py` (`runs/e7_indep.txt`); `e8_indep3.py` (`runs/e8_indep3.txt`); `e9_theta.py`
(`runs/e9_theta_3_5_7_p65521.txt`); `e10_m52_match.py` (`runs/e10_1_6_0_p65521.txt`). The JSON files passed between
e4 and e5/e10 are in `work/` and are not committed (rebuilt by e4 in 90 s). No cluster request.
