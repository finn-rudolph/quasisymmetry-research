STATUS 13:36 | now: done; final message | since last: numerical cross-check of the K=3 line classification (k3_classify_check.txt: 200 random points all in F1..F3d, kernel dimensions as claimed); result.md final | next: return

# M295 notes

Start 10:39 EST, deadline 14:39 EST (20 Dec 2026); after the Fable usage stop (12:19-12:24) resumed on Opus at 12:35, new deadline 14:49:54 EST. result.md of the first part is result_1.md. INBOX read at 11:33 (two orchestrator messages, 10:42 and
10:47; nothing newer). The addendum in BRIEF.md (10:45) sets the primary target: type (R) in class K, zero shear,
constant pressure, finitely many line-time harmonics, force-free preferred; smooth closed forms count.

## State

No closed-form example found (analytic or smooth). result.md has the full statements and proofs. Summary of what
is established, with level and file:

1. **Theorem A / A-mirror / A' / A''** (CLAIM, by hand, result.md §2). Wire + entire harmonic h: a closed line
   that is a trig polynomial in line time has h constant on it; in the reflection class one torus of such lines
   forces grad phi; without mirror an open set of such lines forces grad phi; in any entire field such a line has
   |B| constant. Proof idea: e^{2i h(L(t))} is a rational function without zeros or poles on C^*.
2. **Theorem K1** (CLAIM; algebra exact in k1_check.py part 1). One line-time harmonic in class K, any smooth
   lambda: grad phi or confocal ellipses.
3. **Lemma KK** (CLAIM). Harmonics <= K: q = c_K.c_K obeys d_i q = 2iK beta_i q; q != 0 means vacuum with |q|
   constant and no (R) line; lambda != 0 or one (R) line means c_K null everywhere.
3b. **Theorem K2** (CLAIM; jet identities exact in k2_check.py parts 1-3). Harmonics <= 2, any smooth lambda:
   on an (R) curve c_2 = 0 and the lines are uniformly run circles; harmonics 2, 1, 0 of the volume equation on the
   curve plus the symmetry of second derivatives of c_0 give gamma_s * mu = 0, so the plane normal is constant
   and S_C is a torus of revolution. No analyticity used.
   First run of k2_check.py had two failing lines; both were mistakes in the check lines (a conjugate in the
   stated first harmonic of X_n.X_tau; a sympy subs pattern that did not match), fixed, all 22 pass.
3c. **Structure for K >= 2** (identity exact, k2_check.py part 6): with c_K = f n(s) null, either
   c_K.c_{K-1} = 0 or (dlog f + iK beta)^ds = 0. Planar fields x+iy = g(r e^{i tau}), g polynomial of degree K,
   are finite-harmonic charts for every K (part 4). Constant-speed closed curves with 3 harmonics exist that are
   not circles (part 5), so the K2 proof does not extend verbatim.
3d. **Theorem K3** (CLAIM; result.md §3). At most three harmonics, any smooth lambda: every (R) torus is of
   revolution. (a) Closed constant-speed curves with top harmonic 3: six one-parameter families F1, F2, F3a, F3b,
   F3c, F3d (hand classification; constant speed checked in k3_lines.py). (b) Variations along C solve
   (i) X_s.X_tau const, (ii) X_s,tau.X_tau const: only multiples of X_tau for F2, F3b (p != 0), F3c, F3d (all p in
   (0,2)); span(X_tau, W2) for F1, F3a (all p > 0) (k3_lines.txt, k3_shape.txt). (c) I = |d3|^2/|d1|^2 has
   nonzero derivative along W2 (512(p^2+4)/(p^4(p^2+8)^2) on F1, -256/p^6 on F3a), so at its maximum on closed C
   it is 0: all lines circles. (d) Circle case: first order allows tilting (k3_circle.txt: eps2 absorbs gamma_s),
   but the order-n tangential equation in direction s gives i gamma_s eps2 = 0 (harmonic 3) and
   i(aR conj(B0) + l D - gamma_s b3 + 3 conj(gamma_s) eps2) = 0 (harmonic 1), and then gamma_s mu R = 0
   (k3_circle2.txt). No analyticity used.
   k3_normal.py (first-order normal test for F1, F3a; it does not exclude them) is superseded by (c); its output
   was not saved and result.md does not cite it.
   k3_circle2.py first version used a lex Groebner basis in 16 variables and hit the 600 s limit; replaced by the
   three explicit elimination identities, which run in seconds.
3f. **Theorem KC** (CLAIM, induction by hand; circle_general.py K -> circle_general.txt, K = 3..6 all pass).
   Circle lines on C, any K: on U1 = {gamma_s != 0}, descending in k: volume harmonic k = 2 gamma_s x_k, tangential
   order-n harmonic k = (k-2) i gamma_s z_{k-1}; at the end l*H1 + aR*T1 = gamma_s mu R. So the planes cannot turn.
   For K >= 4 only non-circular lines remain open.
3h. **K3 classification cross-check** (NUMERICAL, k3_classify_check.py -> k3_classify_check.txt): 200 random
   points of the constant-speed variety with top harmonic 3 all lie in the six families (F1 60, F2 42, F3a 43,
   F3b 25, F3c 11, F3d 19), kernel dimension 2 exactly on F1, F3a.
3g. **K = 4 survey** (NUMERICAL, k4_survey.py -> k4_survey.txt). Generic constant-speed curves with top harmonic
   4: kernel of (i), (ii) = span(X_tau) at 20 random points; a minimisation found one curve with a second
   variation, |d_1..d_4| ~ (0.514, 0.094, 0.0027, 1.414). First run printed nothing (output buffered, killed at
   500 s); rerun with flushed output and fewer trials finished in ~90 s. A 40-trial rerun was not done (that
   Bash call was denied; not retried).
3e. **Harmonic-morphism charts** (hm_chart.py). zeta - t^2 conj(zeta) + 2 t z = t h(t), Phi = arg t: polynomial h
   of degree d gives d+1 harmonics, beta = 0, null top coefficient. Degree 1 exact: mu = (1+r^2)/(2r), harmonic 2
   of |X_tau|^2 is -4 h1^2 r^6/(1+r^2)^6, so no (R) line unless h1 = 0. First version (sympy trig integrals) and
   the degree-2 case of the rewritten version (Laurent arithmetic) both stopped at 900 s.
4. **Mirror tower** (tower.py, exact on 6 random jets; derivation by hand). 1/|B| = w + N2 tau^2 + N4 tau^4,
   N2 = -w^2 Lap w/2, N4 = (w^2 K3 + w^3 (Lap w)^2)/4.
5. **Two-jet exclusions** (exclude.py -> exclude.txt, exact). All h of degree <= 2; the three homogeneous cubic
   modes; all two-term mode-2 seeds b r^2 + c r^2(6z^2 - r^2); two circle-seed rays: no (R) torus at any
   amplitude. General cubic and three coplanar wires: 8 random rational slices each, no common factor.
6. **Class H** (CLAIM). Degree-0 homogeneous potentials have no candidate without symmetry.
7. **Family P** (identities exact, k1_check.py part 2). B = grad psi x x, psi = Re(e^{-i Theta(rho)} G(xi))/rho is
   force-free with lambda = +-Theta'(rho); no tori unless Theta is constant.
8. Conformal Killing fields: B = xi/|xi|^2 has curl B x B = 0, div-free iff Killing (exact, k1_check.py part 3).

## Dead ends (with reason)

- Homogeneous (scale-invariant) fields: candidates come in open families of lines, so a shell, so symmetric.
- Fields with all lines circles and |B| constant on each: the torus is a normal-circle surface of a centre curve;
  no handle on the interior continuation.
- B = B_sym + (term vanishing on S): in the elliptic classes (vacuum, linear Beltrami) unique continuation kills it.
- Harmonic w = 1/|B| on the mirror plane (makes the first tower condition empty): regularity across x = 0 forces
  w = x.
- Round S^3 model with great-circle congruences: Jacobi determinant has harmonics {0,2}, sqrt F has {0,1}.
- Coplanar straight wires: parallel is planar, concurrent is class H.
- Smooth gluing in class K to an azimuthal piece: trivial by X167 ends.md Theorem 3.
- sympy `cancel` on the rational K3 expression exceeds 3 GB for two-term families; exclude.py now uses exact
  arithmetic on fractions P/D^m (class Frac) and runs in seconds.

## Corrections made on the way

- dPhi does not have a pole where a complexified line meets x +- iy = 0; these are Darboux polynomials of
  r^2 grad Phi (Lemma B).
- Single-mode polynomial mode-2 z-even seeds of degree <= 6 have no oval in the first-order curve; the `circle`
  family was built to show the two-jet test is not vacuous.

## Next steps

- K = 4, type (R): line shapes only (result.md §10 item 1); the circle case is done for all K (KC).
- Polynomial h in general from Lemma B (places at infinity of the line curves).
- Entire Beltrami fields with B.grad|B| = 0: symmetric?
