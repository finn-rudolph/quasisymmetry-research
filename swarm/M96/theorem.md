Last updated 2026-11-26 10:07 by M96 (Claude Fable 5.2)

# M96: the stratified Cramer rule of stage 10 of (AX)(i)

Evidence words as in `rules/COMMON.md`. Nothing here has been read by a referee. "Proved" below means: a complete
argument written here, resting on the named refereed statements and on Lemma 1, which is a set of polynomial
identities over Q checked by `q2_exact.py` (this lane, exact, unrefereed). Statements about jets are not statements
about fields.

## 0. Setting

Everything is at an invariant stage-9 jet at the crossing over (h, g, s) with **h g s != 0**, over a field k of
characteristic 0 (primes: Sec. 5), in M40's model (`swarm/M40/theorem.md` Sec. 0) in its exact form, M56's Q-model.

- **The free family.** F(y): the invariant stage-9 jets with the same levels <= 6 as y. It is an affine space of
  dimension 5 in the 13 even coordinates of levels 7, 8 (f306189d, 176699ef; K45). The level-9 coordinates (k^7)
  enter no stage-9 condition. A point of F(y) x k^7 is written y~.
- **The odd system.** M(y~) = [C | c_P | c_u], 28 x 32: the Jacobian of the 28 odd conditions of stages 4..9 with
  respect to the 30 odd kernel coordinates o (levels 3..8), P and u11, at y~. Rows are labelled "stage: a b c" (the
  coefficient of x^a y^b z^c). The nine rows of stage 9 are 500, 320, 140 (no z) and 311, 131, 302, 122, 113, 104.
  M does not involve level 9.
- **Stage 10.** On F(y) x k^7 the 12 invariant stage-10 conditions are affine: Phi_6(y~) = A z + b (z: 5 + 7
  coordinates). Nine of the 12 rows have z-exponent c >= 1 ("z-type").
- **R.** The map from the nine z-type coefficients of Phi_6 to k^28: (R Phi)_(9: a b c) = (c + 1) [Phi]_(a, b, c+1),
  zero on the rows of stages <= 8.
- **v.** v(y) = (v_P, v_u) = (q + 4hs, -q + (g - 4h)s), q = d_x^2 u_z(0) (a function of the 3-jet); v_P + v_u = g s.
- **F1..F5.** M63's functions F_i = l_i(Phi_6) (f306189d): l1 = [x z^5], l2 = [x y z^4],
  l3 = 3[x^3 z^3] + [x y^2 z^3], l4 = [x^3 y z^2] + [x y^3 z^2] - 12(h+2s)[x^3 z^3], and l5, the only one with
  non-zero coefficients on z^1 rows ([x^3 y^2 z], [x y^4 z]).

Refereed inputs:

- **(RC)** Re-centring (d23b8cb5 (b), with M40 Lemma 1; both ACCEPTED). For every y~ in F(y) x k^7 there is a vector
  xi(y~) in k^32 with

      M(y~) xi(y~) = R Phi_6(y~),        (xi_P, xi_u11) = v(y).

  (In M40's coordinates this was checked at points by M63's `e9_theta.py`, CLAIM, and is re-checked by every run of
  `e2_cramer.py` here.)
- **(LK)** Left kernel of A (f306189d, ACCEPTED, exact). The linear functionals on k^12 that vanish on the columns of
  A are exactly the span of l1, ..., l5.
- **(FAM)** F(y) is an affine space whose directions have level-7 part proportional to one vector d7 (176699ef:
  e7_4 is the only free coordinate of level 7; 584ee5f0: the direction is X0 = (2h+s) g(Im zeta^7) - s s(Re zeta^7)
  plus a level-8 compensation).

## 1. Lemma 1: three facts about M (exact; `q2_exact.py`, `runs/q2_exact.txt`)

As polynomial identities over Q in the 33 even kernel coordinates and h, g, s:

- **(T1)** The six level-8 odd columns o8_0..o8_5 of M vanish outside the rows 9:500, 9:320, 9:140. On these rows the
  columns (o8_1, o8_2, o8_3) form the block [[-12, -12/5, 0], [0, -24, -40], [0, 0, -20]] (determinant -5760).
- **(T2)** The column o7_0 of M is 960 s (e_311 - e_131) plus entries on the rows 9:500, 9:320, 9:140.
- **(T3)** M is affine in the 13 even coordinates of levels 7, 8, and its derivatives with respect to them contain
  no jet coordinate. dM/de8_k = 0 for k != 6; dM/de8_6 is supported on the rows 500, 320, 140 (columns Pp, q11).
  With d7 = (2h+s, -7s, 105s, -105s, 7s, 0) on (e7_0, ..., e7_5), the matrix D := sum_k d7_k dM/de7_k is supported
  on the rows 500, 320, 140, 311, 131 (columns o3_3, Pp, q11), and its rows 311 and 131 add up to zero
  (row 311: -13440 s on Pp, -13440 h on q11).
- **(F)** d7 is the level-7 part of the free direction of (FAM): the even conditions of stage 8 do not see level 8
  and are killed by d7; the even conditions of stage 9 are affine in levels 7, 8, their level-8 block is constant, and
  along d7 they lie in its image identically in the jet (and vanish on the z-type rows).

Where these come from (hand reading, not part of the proof): (T1) is the first-generation transfer
T_9(s(psi)) = 2 d_y Delta_2 psi, T_9(g(f)) = 0, T_9(kk(k)) = 8(u11 - P) k_xx + 8(h+s) k_xy (M63 Sec. 2, hand proof
H1), which has no z for every 2-jet; it also gives dM/de8. (T2) is the second-generation formula of 584ee5f0 applied
to the odd element g(Re zeta^7): 8 s f_xxy z is a multiple of s Im zeta^4 z = 4 s (x^3 y - x y^3) z. (T3) for d7: a
z-independent harmonic element of level 7 reaches the z^1 rows of stage 9 only through harmonic polynomials, and
Im zeta^4 is the only one that is odd in y.

## 2. Lemma 2: the free family acts on M through Z

Let Z := span(e_500, e_320, e_140, e_311 - e_131) in k^28 (stage-9 rows).

**Lemma 2.** Let s != 0 and y~, y~' in F(y) x k^7.
 (i) Z lies in the column space of C(y~).
 (ii) Every column of M(y~') - M(y~) lies in Z.
 (iii) C(y~') and C(y~) have the same column space, hence the same left kernel
       K(y) := { kappa in k^28 : kappa^T C = 0 }; every kappa in K(y) is orthogonal to Z, that is

           kappa_500 = kappa_320 = kappa_140 = 0,      kappa_311 = kappa_131;

       and kappa^T M(y~) = (0, ..., 0, kappa.c_P, kappa.c_u) with kappa.c_P, kappa.c_u independent of the point y~
       of the family.

Proof. (i) By (T1) the columns o8_1, o8_2, o8_3 span e_500, e_320, e_140. By (T2) the column o7_0 is
960 s (e_311 - e_131) modulo these, and s != 0.
(ii) M does not involve level 9. By (FAM) and (F) the points differ, in levels 7 and 8, by t d7 in level 7 and some
vector w in level 8. By (T3) M is affine in these coordinates with constant derivatives, so
M(y~') - M(y~) = t D + sum_k w_k dM/de8_k = t D + w_6 dM/de8_6. The columns of dM/de8_6 lie in span(e_500, e_320,
e_140), those of D in Z.
(iii) By (ii), C(y~') = C(y~) + (a matrix with columns in Z), and Z lies in the column space of C(y~) by (i). So the
column space of C(y~') is contained in that of C(y~), and conversely. A kappa in K(y) kills the column space, hence
Z; by (ii) then kappa^T M(y~') = kappa^T M(y~).  QED

Consequences already known by other means, now with a reason: rank C, rank M, Pi(y) = {(a, b) : a c_P + b c_u in the
column space of C} and "v in Pi" are constant on the free family, on H as well as off it (176699ef proved this for
Pi by elimination). The reason is that a move in the free family changes M only by columns that C already contains.

## 3. Theorem 1: the Cramer rule

**Theorem 1.** Let y be an invariant stage-9 jet over (h, g, s) with h g s != 0. For every kappa in K(y):

    (kappa.c_P) (q + 4hs) + (kappa.c_u) (-q + (g - 4h)s)
         = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4,                         (CR)

and kappa_302 = 3 kappa_122 - 8 (h + 2s) kappa_311. F5 does not occur.

Proof. Let phi := kappa^T R, a linear functional on the nine z-type rows of Phi_6, extended by zero to k^12:

    phi = 5 kappa_104 [x z^5] + 4 kappa_113 [x y z^4] + 3 kappa_122 [x y^2 z^3] + 3 kappa_302 [x^3 z^3]
          + 2 kappa_131 [x y^3 z^2] + 2 kappa_311 [x^3 y z^2] + kappa_140 [x y^4 z] + kappa_320 [x^3 y^2 z] + kappa_500 [x^5 z].

By Lemma 2 (iii) the last three terms vanish. Apply kappa^T to (RC) at an arbitrary point y~ of F(y) x k^7:

    phi(A z + b) = kappa^T M(y~) xi(y~) = (kappa.c_P) v_P + (kappa.c_u) v_u.

By Lemma 2 (iii) the right-hand side does not depend on z. So phi vanishes on the columns of A, and
phi(b) = (kappa.c_P) v_P + (kappa.c_u) v_u. By (LK), phi = m_1 l1 + ... + m_5 l5. Compare coefficients: l5 is the only
l_i with a term on [x^3 y^2 z], and phi has none, so m_5 = 0; then [x z^5], [x y z^4], [x y^2 z^3], [x^3 y z^2] give
m_1 = 5 kappa_104, m_2 = 4 kappa_113, m_3 = 3 kappa_122, m_4 = 2 kappa_311, and [x^3 z^3] gives
3 kappa_302 = 3 m_3 - 12 (h+2s) m_4. Finally phi(b) = sum m_i l_i(b) = sum m_i F_i.  QED

Remarks.
- In one line: R Phi_6(y~) = v_P c_P + v_u c_u modulo the column space of C(y). The stage-10 obstruction, moved to
  the stage-9 rows, is the velocity of (P, u11) modulo what the odd kernel coordinates can absorb; the quotient is
  two-dimensional, and the class of R Phi_6 in it depends on F1..F4 only.
- No rank assumption is used: (CR) holds for every kappa in the left kernel of C at every jet of the cover with
  h g s != 0, and it is the same identity on every stratum. It is the re-centring identity (RC) read on the rows that
  eliminate all components of xi except the two with a closed formula (M40 Lemma 1).
- Why F5 is absent: F5 lives on the z^1 rows of Phi_6, which are the z-free rows of stage 9, and these are filled by
  the level-8 odd coordinates (T1). The odd system is block triangular: level 8 and the three z-free rows split off.
- The multipliers are polynomial in the jet after clearing a denominator (K(y) is spanned by vectors of maximal
  minors of C); they are not written out. The identity holds at every point of the cover, so as an identity of
  polynomials it holds modulo the radical of the stage-9 ideal.

## 4. Corollaries: the strata

Let rank C(y) = 26 (always <= 26, bcdabf6c; = 26 at every orbit tested, Sec. 5). Then dim K(y) = 2. Choose a basis
kappa^1, kappa^2 and put

    S := [ kappa^j.c_P , kappa^j.c_u ]  (2 x 2),      L := [ 5 kappa^j_104, 4 kappa^j_113, 3 kappa^j_122, 2 kappa^j_311 ]  (2 x 4).

S is the Schur complement of M on (P, u11): rank M = 26 + rank S and Pi(y) = ker S (definition of Pi).

**Corollary 2 (S v = L F).** With F = (F1, F2, F3, F4)^T:   S(y) v(y) = L(y) F(y).
 (a) *Rigid layer* (rank S = 2, off H): v = S^-1 L F, and g s = (1, 1) S^-1 L F. So F != 0 where g s != 0.
 (b) *Layer on H* (rank S = 1): if a^T S = 0, a != 0, then mu := a^T L satisfies mu.F = 0 (a^T kappa is the left null
     vector of M); and for a row (w_P, w_u) of S, sigma := w_P v_P + w_u v_u = (the same row of L).F. Here (w_P, w_u)
     is a linear form with kernel Pi(y), so sigma is M40's (R_A) function up to a factor.
 (c) *On E_T* (S v = 0): L F = 0.

**Corollary 3 (the quadruple).** If h g s != 0 and F1(y) = F2(y) = F3(y) = F4(y) = 0, then S v = 0 for the whole of
K(y), that is v(y) in Pi(y): y lies in E_T. (No rank assumption.) So the common zeros of the four
constant-coefficient functions on the stage-9 cover lie in E_T. This sharpens M40's Theorem 2 at invariant jets with
h != 0: four of the five functions suffice to force v in Pi.

**Corollary 4 ((i) at stage 10 on E_T).** rank L(y) = 2 unless some kappa != 0 in K(y) is supported on the rows of
stages <= 8 (then kappa_302 and kappa_131 vanish too, by Theorem 1 and Lemma 2). Where rank L = 2, on E_T the vector
F lies in the plane ker L(y) of k^4. So for h g s != 0, (AX)(i) at stage 10 over (h, g, s) is equivalent to: at no
jet of E_T over (h, g, s) do the two coordinates of F in ker L(y) and F5 vanish together. Three functions on a curve.

## 5. Evidence at points (exact mod p, M40's engine; CLAIM; one engine)

`e2_cramer.py` tests at every orbit: rank C = 26, Lemma 2 (iii) (kappa on the rows 500, 320, 140, 311, 131), the
relation for kappa_302, and S v = L F with M63's functions. Runs and counts: `result.md` Sec. 2. Characteristic p:
the constants that must not vanish are 960 and 5760 (Lemma 1), 2688, 336, 1680, 2240 (f306189d) and 2, 3, 4, 5 (R):
p >= 11. That M40's engine mod p is the reduction of the Q-model is M70's check (REVIEW verdict 2), not repeated.

## 6. Not proved here

- That M40's model describes N_9 and that its rows and columns carry the normalisation used in (RC): the footing of
  M40's and M63's theorems, checked at points only.
- rank C = 26 and rank L = 2 at every jet of the cover: observed at every tested orbit; bcdabf6c proves <= 26.
- Lemma 1 has one engine (the Q-model is M40's engine lifted to Q). A referee should re-derive (T1)-(T3) from the
  transfer formulas or with an independent engine (JetSys, the M63 referee's engine).
