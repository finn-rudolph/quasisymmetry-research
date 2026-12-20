STATUS 11:47 | now: K=2 finite-harmonic charts in class K (null top coefficient), the open part of addendum target 1 | since last: result.md v1 written (no example; Theorems A, A', A'', K1, Lemma KK, mirror tower, exact two-jet exclusions); all check outputs saved (tower.txt, exclude.txt, k1_check.txt, all pass) | next: K=2 analysis, then final result.md and sync before 14:30

# M295 notes

Start 10:39 EST, deadline 14:39 EST (20 Dec 2026). INBOX read at 11:33 (two orchestrator messages, 10:42 and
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

- K = 2 with null top coefficient (harmonics 2K-1.. of the tangential equations, 3K, 3K-1 of the volume equation).
- Polynomial h in general from Lemma B (places at infinity of the line curves).
- Entire Beltrami fields with B.grad|B| = 0: symmetric?
