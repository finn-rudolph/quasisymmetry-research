Last updated 2026-11-21 10:20 by M63 (Claude Fable 5.2)

# M63 notes (lane memory)

**Status (10:20): FINISHED; `result.md` is written.** All three steps of the brief are explored: the degeneracy is
explained by structure (items 5, 7, 8, 12, 13 below), the five functionals are explicit and matched with CORE10 and
M52 (items 6, 10), the decision question stops (item 11). Time stamps "10:25", "11:20", "12:05" that appeared in
earlier versions of this file were guessed and ran ahead of the clock. A successor has nothing to resume; open
ends and ideas are in `result.md` Sec. 8, 10, 11.

## Plan (order of work)

1. Level-9 block A_9 by hand (done below, sec. H1) and check it exactly (symbolic h, g, s).
2. The z-type rows as "re-centring vector in the linearised odd system" (hand proof, sec. H2); the split of the z-type
   rows by z-exponent (sec. H3) and what it predicts for the free block; check in M40's engine.
3. The kernel of A and the left kernel in canonical kernel coordinates (stream / g / k types); where the ranks change.
4. The five functionals; match with CORE10; then the decision question.

## Hand derivations so far (to be checked by machine; evidence level: hand proof, unchecked)

Notation: axis-type normal form B0 = u0 = e_z, H = Hess chi(0) = [[-P, h, 1], [h, P, 0], [1, 0, 0]] (T = -h),
U = grad u(0) = [[u11, u12, 1], [u21, -u11, 0], [-1, 0, 0]], zeta = x + i y, Delta_2 = d_xx + d_yy.

**H0. Symbol kernel at an axis-type point** (u0 parallel to B0; M18's Lemma 2 (i) is for a != 0 and degenerates here).
K_n = { chi = f(x,y) + z k(x,y), u = (z k_x + w_x, z k_y + w_y, -k) }, f in H_n(x,y), k in H_(n-1)(x,y) (2D harmonic),
(w_x, w_y) = (psi_y, -psi_x), psi in P_n(x,y). Canonical basis used here: stream s(psi) = (0, rot psi);
g(f) = (chi = f, u = 0); kk(k) = (z k, (z k_x, z k_y, -k)). dim = (n+1) + 2 + 2 = n + 5.
Half-turn parity (even = invariant): psi even in y, f odd in y (Im zeta^n), k even in y (Re zeta^(n-1)):
floor(n/2) + 3 even coordinates, as in M32.

**H1. First-generation transfer T_(n+1) on K_n** (M18 Remark 2: T = Delta[2 d_z(grad chi . Hx) + 2 (Ux).grad chi_z
+ 2 u_x]):
   T(s(psi)) = 2 d_y Delta_2 psi,   T(g(f)) = 0,   T(kk(k)) = 8 (u11 - P) k_xx + 8 (h + s) k_xy   (s = (u12+u21)/2).
All three are z-free, for every axis-type 2-jet. So the level-(L-1) kernel reaches only the z-free rows of stage L,
and the stream part alone is onto P_(L-4)(x,y) (parity: onto the y-odd part). Hence A_9: zero on the 9 z-type rows,
rank 3 on (5,1,0), (3,3,0), (1,5,0), for ALL (h, g, s): the rank of A_9 never changes. ker A_9 (4-dim): g(Im zeta^9),
s(Re zeta^9), s(psi_b) with Delta_2 psi_b = x^7, and kk(Re zeta^8) + s(psi_d), Delta_2 psi_d = -4 (h + s) k_x.
The same count at every level: ker T_(n+1) on K_n^even is 4-dimensional (n >= 3).

**H2. Translation identity.** Psi(y) := Delta(u.grad|grad chi|^2) for a polynomial pair y = (chi, u), Psi_k its degree-k
part. Translation covariance gives, identically in y:  d_z Psi_(k+1)(y) = D Psi_k(y)[d_z y]; with the Frenet correction
rho (infinitesimal rotation, rho.Psi_k(y) = D Psi_k(y)[rho y]) and D_z := d_z + rho:
   d_z Psi_6(y) = D Psi_5(y)[D_z y]   on Z_9 (where Psi_5(y) = 0).
D_z y is the re-centring vector xi(y) of M32 Lemma 5 / M37 Prop. T (odd, tangent to Z_8; second-jet part v(y)).
So the 9 z-type even stage-10 conditions are exactly the 9 stage-9 rows of M40's linearised odd system applied to
xi(y); the rows of stages <= 8 vanish on xi(y) automatically. Together with H1 (the 3 z-free rows are always
solvable by the level-9 stream coordinates):
   y in Z_9 invariant extends to an invariant stage-10 jet  <=>  M(y) xi(y) = 0  <=>  xi(y) in T_y^odd N_9.
The e9-dependence of xi is d_z(level-9 kernel) = g-type element of level 8, which T_9 kills (H1): this is why A_9 = 0
on the z-type rows.

**H3. z-exponent filtration (prediction, to be tested).** For a free direction delta_n in K_n that does not depend on z
(g-type and stream type), with induced level-(n+1) change delta_(n+1):
   d_z (D Psi_(n-2)[delta]) = D^2 Psi_(n-3)[delta_n, v] + T_(n+1)(eps_n),  eps_n = d_z delta_(n+1) + rho delta_n in K_n^odd,
and the first term vanishes (T on stream and g types does not depend on the 2-jet). By H1, T_(n+1)(eps_n) is z-free.
So the three z-independent free directions of level 8 reach only the rows of z-exponent exactly 1:
(5,0,1), (3,2,1), (1,4,1). The rows with z-exponent >= 2 (six rows) are reached only by the k-type free direction of
level 8 and by the free direction of level 7. This already bounds the rank on those six rows by 2, so coker >= 4 there.

## Done (result, evidence, file)

Tools: `m63lib.py` (canonical kernel bases s(psi), g(f), kk(k) in M40's engine; `Slice.system` = A_free, A_9, b and the
free directions in all coordinates), `e1_explore.py` (logs `runs/e1_3_5_7_p32003.txt`; the (1,6,0) run was printed only).

1. **H1 confirmed** (CLAIM, engine, two slices; hand proof above): A_9 in canonical coordinates = the hand formula.
2. **The five free directions of the stage-9 fibre, in canonical coordinates** (same at every orbit looked at):
   level 8: g(Im zeta^8), s(x^8) [non-harmonic stream, Delta_2 psi = 56 x^6], s(Re zeta^8) [harmonic stream],
   kk(Re zeta^7) + stream compensation; level 7: X0 = (2h+s) g(Im zeta^7) - s s(Re zeta^7) + level-8 stream compensation
   (at (3,5,7): ratio -13/7 checked; at s = 0 it is g(Im zeta^7)).
3. **The free block on the z-type rows is triangular for the z-exponent c of the row** (rows of z^c = polynomials in
   (x,y) of degree 6-c). Leading terms (constants = parameters only; fitted on two slices, g-term derived by hand):
   - g(f), f = Im zeta^8:     z^1 only:  8 s d_x^2 d_y f  (= 2688 s Re zeta^5).  Hand proof in H4 below.
   - s(psi), psi harmonic:    z^1 only:  8 (2h+s) d_x^3 psi (= 2688 (2h+s) Re zeta^5)   [fit: 16 at (1,6,0), 104 at (3,5,7)]
   - s(x^8):                  z^1 only:  c x^5, c = -2016 at (1,6,0), -1680 at (3,5,7)  [guess -336 g]
   - kk(k), k = Re zeta^7:    z^2: -8 h d_x^2 d_y k (= 1680 h Im zeta^4); z^1: point-dependent
   - X0 (level 7):            z^3: c0 Re zeta^3 (c0 = 0 at s = 0); z^2, z^1: point-dependent
   - no free direction reaches z^4, z^5.
   So: rows z^1 (x^5, x^3y^2, xy^4): the two HARMONIC directions g and s(Re zeta^8) both land on the one harmonic
   polynomial Re zeta^5 -> one combination is invisible:  f*_8 = (2h+s) g(Im zeta^8) - s s(Re zeta^8)
   = (chi = (2h+s) f, u = s grad f), f = Im zeta^8.  This is why the free block has rank 4, not 5, on the z-type rows,
   and f*_8 (+ level-9 stream compensation) is the fifth kernel vector of A. Its level-7 analogue is the free
   level-7 coordinate X0 (item 2). Rank count: z^1: 2 (Re zeta^5, x^5), z^2: 1 (Im zeta^4), z^3: 1 (Re zeta^3) = 4.
4. **Left kernel** (5-dim), at (3,5,7): [x z^5], [x y z^4], 3[x^3 z^3] + [x y^2 z^3] (= Delta_2 of the z^3 part),
   [x^3 y z^2] + [x y^3 z^2] - 204 [x^3 z^3] (constant), and one functional on the z^1 rows with ONE point-dependent
   coefficient. At s = 0 all five are constant: the four rows of z-exponent >= 3 and [x^3yz^2] + [xy^3z^2].
   Reading: one essential z-free condition per stage m = 5..9, differentiated 10 - m times along the axis.

5. **Symbolic structure (CLAIM: M40's engine, (h,g,s) and the low jet symbolic, identical integer polynomials at
   p = 67108859 and 67108837; `e3_freeblock.py`, `runs/e3_sym_p67108859.txt`, `runs/e3_sym_p67108837.txt`).**
   Free directions: G = g(Im z^8), SH = s(Re z^8), SB = s(x^8), K = kk(Re z^7) + s(-(h+s) r^2 Re z^6) (all in ker T_9
   identically), X0 = (2h+s) g(Im z^7) - s s(Re z^7) + level-8 stream compensation (its stage-9 column vanishes
   identically; g(Im z^7) and s(Re z^7) alone do not). Columns on the z-type rows of stage 10 (identities):
   - G:  z^1: 2688 s Re z^5.            SH: z^1: 2688 (2h+s) Re z^5.        SB: z^1: -336 g x^5.   Nothing at z^(>=2).
   - F8 = (2h+s) G - s SH: ZERO on all z-type rows (the fifth kernel vector of A, for all parameters).
   - K:  z^2: 6720 h (x^3y - xy^3) = 1680 h Im z^4;  z^1: (-1344 q + alpha) Re z^5 - 2688 h(h+2s) x^5 + 13440 h(h+2s) x y^4,
         alpha = 1344h^2 - 504hg - 6720hs + 1344gs + 2688s^2 - 168.
   - X0: z^3: 2240 h s Re z^3;  z^2: affine in q, with [x^3y] + [xy^3] = 26880 h s (h+2s);  z^1: 20 terms each (3-jet).
   - no column reaches z^4, z^5.
   Leading coefficients ("pivots"): 2688 s, -336 g, 6720 h, 2240 h s: MONOMIALS in the parameters (cf. ledger U3).
   Left kernel on the z-type rows (verified identically):
     l1 = [x z^5], l2 = [x y z^4], l3 = 3[x^3 z^3] + [x y^2 z^3], l4 = [x^3yz^2] + [xy^3z^2] - 12(h+2s)[x^3z^3],
     l5 = l5o - Omega/(2240 h s) [x^3 z^3],  l5o = [x^3y^2z] + 2[xy^4z] - 2(h+2s)([x^3yz^2] - [xy^3z^2]),
     Omega = 40320 h (s03 - s23) + 161280 s g3 + q (134400h^2 + 134400hs - 107520s^2) + 967680h^3s - 436800h^2gs
             + 322560h^2s^2 - 430080hgs^2 - 967680hs^3 + 13440hs - 10080gs
     (s03, s23, g3: canonical level-3 coordinates psi_3 = s03 x^3 + s23 x y^2, f_3 = g3 Im z^3; r = -6 s03; q = -2 k3 - 4hs).
   Consequences: for h g s != 0 the rank of the free block on the z-type rows is 4 and dim coker A = 5 at EVERY
   invariant stage-9 jet (no exceptional points on X9; exceptional loci are parameter loci only). At s = 0 (h g != 0):
   G and the z^3 term of X0 vanish; rank 4 iff Omega_0 := h (40320 (s03 - s23) + 134400 h q) != 0, and then the left
   kernel is [xz^5], [xyz^4], [x^3z^3], [xy^2z^3], [x^3yz^2] + [xy^3z^2]; where Omega_0 = 0 a sixth functional l5o
   appears. At h = 0: K falls into span(Re z^5 z), X0 loses its z^3 term: rank <= 3, coker >= 6.

6. **The five functions on V9 and the match with CORE10** (CLAIM: two engines, (3,5,7) mod 65521 and (2,-3,5) mod
   65519; `e4_functions.py`, `e5_core10_match.py`, logs `runs/e4_*.txt`, `runs/e5_*.txt`).
   F1 = l1 Phi_6, ..., F4 = l4 Phi_6, F5 = 2240 h s l5o Phi_6 - Omega [x^3z^3] Phi_6 (polynomial form of l5).
   - M40's engine, every orbit: F1..F5 do not depend on the free or level-9 coordinates (random second evaluation;
     l5o alone does); "all F_i = 0" agrees with M40's rank test rank [A|b] = rank A; none of the five vanishes at any
     of the 536 points of either fibre.
   - The minimal polynomial (degree 536) of T = nr2 + c ni2 over the fibre is the same in CORE10 (Singular, M31's line
     model) and in M40's engine (q/2, -r/2): the 536 jets are identified.
   - As functions on the 536 points: F1 = const * core[8]; F2 = const * core[5]; F3 in span(core[8], core[9]);
     F4 in span(core[5], core[6], core[8], core[9]); F5 is not in span CORE10, but Omega*F3 is in span(CORE10, F5):
     core[17] = a F5 + b Omega F3 + (constants) . (F1..F4), i.e. CORE10 used another combination of the two z^3 rows
     as pivot row. So the 5-dimensional span of CORE10's stage-10 normal forms IS span(l1..l4 Phi_6) + one version
     of the fifth functional: core[8] = [x z^5] Phi_6, core[5] = [x y z^4] Phi_6 up to constants.

7. **Independent exact checks (no M16/M21/M40 code; sympy + flint fmpq; from Delta(u.grad|grad chi|^2) and the
   linearised equations).**
   - `e7_indep.py` (`runs/e7_indep.txt`), over Q with (h, g, s) and the general invariant 3-jet SYMBOLIC: H1 at n = 9;
     the z-type coefficients of the second-generation columns G, SH, SB, F8 (all zero), K equal the formulas of
     item 5; negative control s(x^6 y^2): level-9 equations unsolvable. EXACT, two engines.
   - `e8_indep3.py` (`runs/e8_indep3.txt`), over Q at 6 random rational points (random level-3/4 kernel coordinates):
     the third-generation column X0: nothing at z^4, z^5; [x^3z^3] = 2240 h s; [xy^2z^3] = -6720 h s; z^2 sum
     26880 h s (h+2s); l5o(X0) = Omega. Exact at points, two engines.
   - Intrinsic form of Omega (engine, symbolic): s03 = -[x^2]u_y / 3, s23 = [xy]u_x / 2, g3 = ([x^2y]chi - h + g/4)/3:
     Omega = -13440 h [x^2]u_y - 20160 h [xy]u_x + 53760 s [x^2y]chi + q (134400h^2 + 134400hs - 107520s^2)
             + 967680h^3s - 436800h^2gs + 322560h^2s^2 - 430080hgs^2 - 967680hs^3 - 40320hs + 3360gs.
8. **Hand proof of the stream term** (same method as H4): for delta_n = s(psi) with d_y Delta_2 psi = 0 the level-(n+1)
   response is X = -(z^2/2) psi_y + z m + X0, and eps_n = g(m) + kk(-psi_y) + stream with u_x = m_x - R0x + tau d_y d_theta psi,
   R0x = (-Px + hy) psi_xy + (hx + Py) psi_yy + P psi_y + h psi_x; hence
   T_(n+1)(eps_n) = -8 (2h+s) psi_xyy - 2 (h + tau) d_x Delta_2 psi + 4P (psi_xxy - psi_yyy) - 8 (u11 - P) psi_xxy.
   At invariant jets tau = g/2 - h: -8 (2h+s) psi_xyy - g d_x Delta_2 psi; psi harmonic: 8 (2h+s) psi_xxx; psi = x^8: -336 g x^5.
   Both agree with the engine and with e7. So the pivots s, 2h+s, g are: the strain, 2h + strain, and 2(h + torsion) = W(0)/2.

9. **H2 checked inside M40's engine** (`e9_theta.py`, `runs/e9_theta_3_5_7_p65521.txt`; CLAIM, one slice, 5 orbits,
   two random fibre points each): solving M(y) x = (0; c [Phi_6]_(z-type)) gives (x_P, x_u11) = (q + 4hs, -q + (g-4h)s)
   = v(y), with rank M = 28. So the z-type rows are the stage-9 rows of the linearised odd system on the
   re-centring vector, and v is the image of the obstruction class under a rank-2 map Theta_y (defined where
   rank M = 28): v in Pi carries 2 of the 5 dimensions.

10. **s = 0 and M52** (`e4_functions.py 65521 1 6 0 --c 0`, `e10_m52_match.py`; logs `runs/e4_1_6_0_p65521.txt`,
    `runs/e10_1_6_0_p65521.txt`; CLAIM, one fibre). At (1,6,0), chart q != 0: the five constant functionals [xz^5],
    [xyz^4], [x^3z^3], [xy^2z^3], [x^3yz^2] + [xy^3z^2] are fibre-independent, none vanishes on the 338 jets, rank A = 7,
    Omega_0 != 0 everywhere, criterion = M40's rank test. Against M52's chart AN (prior/work/an_1_6.ms): the minimal
    polynomial of nr2 over the fibre is the same (338 jets identified); M52's rows are NOT constant combinations of
    the functionals (the chart has nr2- and s1v-dependent pivots; only c15 lies in span{nr2^k F_j, |k| <= 1}); but
    **M52's non-unit coefficient N17 (a6v-coefficient of the dropped row c17) times nr2 is a constant multiple of
    Omega_0 on the 338 points**: N17 is the coefficient of the last free direction in the z^1 rows at s = 0.
11. **Decision test: single functionals** (`e6_census.py`, `runs/e6_census_p43.txt`; exact mod 43 at 70 random
    parameter points with reduced fibres of degree 536): each of core[8], core[5], core[9], core[6], core[17] has a
    zero on V9 at some points (3, 3, 1, 2, 1 points; about 1.6 expected for a hypersurface); never all five. So no
    single functional is a unit on the stage-9 cover. Mod 47 (`runs/e6_census_p47.txt`), 47 usable points: 2, 1, 1, 1, 0
    points; never all five.

12. **The same structure one stage down** (`e3_freeblock.py 67108859 0 0 0 1 9`, `runs/e3_sym_stage9.txt`; M40's
    engine, (h,g,s) symbolic, one prime; CLAIM). Stage 9 over stage 8, free directions of level 7 (G, SH, SB, K) and
    level 6 (X0): G: z^1: 1680 s Re z^4 (= 8 s d_x^2 d_y Im z^7); SH: 1680 (2h+s) Re z^4; SB: -210 g x^4;
    (2h+s) G - s SH: zero on all z-type rows; K: z^2: 960 h Im z^3 (= -8 h d_x^2 d_y Re z^6), z^1 non-harmonic part
    = 2(h+2s) times the z^2 pivot; X0: z^3: 960 h s Re z^2, z^2 non-harmonic part = 12(h+2s) times the z^3 pivot.
    So the five equations of V9 over the stage-8 variety are the functionals [z^5], [y z^4], [x^2z^3] + [y^2z^3],
    [x^2yz^2] + 3[y^3z^2] - 12(h+2s)[x^2z^3], and one on the z^1 rows: the structure, the pivots s, 2h+s, g, h, hs and
    the factors 2(h+2s), 12(h+2s) are the same at both stages.

13. **Stage 11 over stage 10** (`e3_freeblock.py 67108859 0 0 0 1 11`, `runs/e3_sym_stage11.txt`; 94 s, about 1.5 GB;
    CLAIM, one prime): level-9 directions G: 4032 s Re z^6, SH: 4032 (2h+s) Re z^6, SB: -504 g x^6 (z^1 only);
    (2h+s) G - s SH: zero on all 16 z-type rows; K: z^2: 2688 h Im z^5; X0 (level 8): z^3: 4480 h s Re z^4; nothing at
    z^4..z^7. So 16 - 4 = 12 new functions at stage 11, and the general pattern is
    g(f) -> 8 s f_xxy z, s(psi) -> (-8(2h+s) psi_xyy - g d_x Lap psi) z, kk(k) -> -8 h k_xxy z^2, X0 -> (8/3) h s f_xxxy z^3.

**H4 (hand proof of the g-term).** delta_n = g(f). Level-(n+1) response X = -(z^2/2) f_x + z m + X0 (Delta_2 m = 0,
Delta_2 X0 = f_x), w = grad X - z R0 - (z^2/2) R1 - c(x,y), R0 = (u11 f_x + u12 f_y - (u11 x + u12 y) f_xx - (u21 x - u11 y) f_xy,
u21 f_x - u11 f_y - (u11 x + u12 y) f_xy - (u21 x - u11 y) f_yy, -f_x), div_2 R0 = 0. Then
eps_n = d_z delta_(n+1) + rho delta_n = g(m + tau d_theta f) + stream with u = (m_x - R0x, m_y - R0y, 0), k-part 0, and
T_(n+1)(eps_n) = -2 Delta_2 R0x = 8 u11 f_xxx + 8 s f_xxy. At invariant jets: 8 s f_xxy. The engine gives exactly
-(1/8) 2688 s = -2352 at (3,5,7) for e8_0 = -(1/8) g.

## Dead ends

(none yet)

## Next steps

- e2: the free-block columns as POLYNOMIALS in the low jet (differentiate the stage-10 polynomials along the canonical
  directions; no orbit needed): which rows vanish identically, which are constants, dependence on (h,g,s) by slices.
- all orbits / more slices / special loci (s = 0, 2h+s = 0, h = 0, E_q points, (1,3,39) mod 53): where leading
  coefficients vanish = where the ranks change.
- independent exact check of the leading terms (sympy from Delta(u.grad F), no M16/M40 code).
- decision question: degree of the zero set of F1 (= core[8]) alone over a line (msolve on CORE10: I_9 + core[8]).
- H2 check in the engine through Theta: solve M x = (0, c b_z) and compare (x_P, x_u11) with v(y).
- s = 0: the five constant functionals at (1,6,0); M52's chart through T = nr2.
- independent exact check of the second-generation terms (sympy from Delta(u.grad F), no M16/M40 code).
