# M18 result: vacuum class (b) at stage 10 on the rank-two stratum, exact / structural route

Status: **stage 10 on U is not decided** (neither a nonexistence proof nor a non-symmetric zero on U). What is new:
two structural lemmas that make the stage-10 problem explicit (Lemma 1: the 28 conditions are the coefficients of
[Delta(u.grad|grad chi|^2)]_6; Lemma 2: the transfer rank is controlled by the strain at the point), a third lemma ruling
out discrete-symmetry coincidences on U, and a **certified** non-symmetric rank-two stage-10 jet just outside U (at
G = 0, stellarator-symmetric; Proposition 4). So M16's overdetermination is genuinely a statement about U: any proof
must use G != 0. The stellarator family is rigid (no branch into U) and does not reach stage 11 in the rank-two
interior (numerical).

Setting: M16's witness system (Delta chi = 0, div u = 0, [u, grad chi] = 0, u.grad chi = 1), jets at a point, M16's
levels; U = {dF^dG != 0, G != 0}, F = |B|^2, G = B.grad F.  Proofs in `theorem.md`, details in `NOTES.md`.

## 1. Proved (LEMMA)

**Lemma 1 (the genuine conditions are Taylor coefficients of one function).** On Z_{L-1}, the C(L-2,2) genuine
level-L conditions are exactly the degree-(L-4) coefficients of Phi = Delta(u . grad |grad chi|^2), computed from the
stage-(L-1) jet. Key identity: u.grad F = B.grad(u.B - 1) + B.[u,B] for curl-free B; the level-L unknowns enter
[u.grad F]_{L-2} only through 2 (u0.grad)(B0.grad) chi_L, which Delta kills. So stage 10 = {[Delta(u.grad F)]_6 = 0} on
Z_9: 28 cubic polynomials in the stage-9 coefficients, no projector, no level-10 unknowns (equivalently: the degree-8
part of u.grad F of a stage-9 jet must be harmonic). Proof complete; the spanning step uses X12's symbol lemma and an
integer rank check at B0 = e_z (L <= 10). X12 has adopted this form ("explicit 28").

**Lemma 2 (first-generation transfer).** In X3's normal form the level-n symbol kernel is stream (u = (psi_y, -psi_x, 0),
psi(x,y)) + A (chi 2D-harmonic in the plane perpendicular to B0) + B (chi invariant along u0, u = 0), and the transfer
into the level-(n+1) conditions is T(stream) = 2(H13 d_y - H23 d_x) Delta psi, T(A) in P(x,y),
T(B) = 4 sym(U) : grad grad d_z g. Hence for L >= 6, a != 0, (H13,H23) != 0 (both automatic on U):
**rank T_L = L-1 iff the base-point strain S_u(0) != 0, and L-3 iff S_u(0) = 0** (real data). The B-part (the
symmetric, u0-invariant kernel directions) is visible only through the strain. Over C the rank drops on the quadric
(a^2+2)^2 s^2 + 4(a^2+1) t^2 = 0. Proof for all n >= 5; exact symbolic checks n = 5..9.

**Lemma 3 (no discrete symmetry on U).** No non-trivial isometry fixing the base point can fix a jet in U (it forces
G(0) = 0, dF^dG = 0, or W = det(grad F, grad G, B) = 0).

## 2. Exact counts (CLAIM, exact mod p ranks)
Stellarator-symmetric reduction (rotation by pi, chi odd, u anti-invariant; `inv_counts.py`): symbol kernels
3,4,4,5,5,6,6,7,7,8,8, genuine conditions 0,0,0,0,2,2,6,6,12,12,20 (L = 1..11), transfer 0,2,2,3,3,4,4,5, junk 3,
gauge 3. Invariant stage 10 = 12 conditions on a 13-dim quotient (not overdetermined); stage 11 = 20 on 9 (by 11).
Symmetry-line points have G = 0 (G is odd), so they lie outside U: the involution does not shorten the stage-10
decision on U.

## 3. Numerical (CLAIM)
- A non-symmetric (sigma = |S_u(0)|/|grad u(0)| = .27), rank-two (|dF x dG| = 1.18), stellarator-symmetric (G = 0)
  stage-10 jet: float continuation with clean ranks (dim T Z_inv = 16,19,23,23,24,19,15 at L = 4..10 = the count;
  gap 1e-9 | 8e-17), refined at 60 digits to max residual 2e-58 on all 980 rows (shift 1.7e-12). `inv_cont.py`,
  `inv_spectrum.py`, `mp_refine.py`, `runs/inv_s1_L10*.`
- It lies on M16's generic component (full T Z_9 = 33). The stage-10 conditions there: anti-invariant block rank 10
  on a 14-dim tangent with kernel = 2 rotations + 2 junk only (gap 3e-4 | 2e-14). So near this family the stage-10
  zero set is just its gauge/junk orbit, all with G = 0: no branch into U (`inv_branch.py`).
- **Certified (Proposition 4, `certify_inv10.py`, computer-assisted as X3's certificate):** a real stage-10 jet (all
  980 rows) with G0 = 0, grad F x grad G = (0, .2189, 1.1595), strain component -.1052, non-zero Killing minor of the
  chi 4-jet; box radius 1e-40, contraction 1.02e-5. Referee review requested.

## 4. Stage 11 along the stellarator family (numerical CLAIM)
Invariant stage 11: 20 conditions on a 9-dim quotient (count: overdetermined by 11). `trace_inv.py` follows the
1-parameter family (gauge B0 = e_z, |X_2| = 1, parameter p = u0_y) and computes the exact affine least-squares
stage-11 obstruction r11 (levels <= 8 fixed, 9..11 free). Calibration: at symmetric invariant jets (seeds 2, 3)
r11 = 4e-16, 3e-15 (they extend). On the non-symmetric family r11 = 1.6e-5 .. 3e-4 while |dF x dG| >= .10 (gauge |B0| = |X_2| = 1); in one
direction the family runs into strain -> 0 with blow-up (Lemma 2's singular regime), in the other r11 falls only as the
family turns into the rank-one stratum (|dF x dG| .16 -> .024, r11 ~ |dF x dG|^3.4, coefficients blow up), where X7's
exact magnetically symmetric solutions live. Seed 4 sits on the rank-one stratum (r11 ~ r10 ~ 1e-12, uninformative).
No rank-two, non-zero-strain invariant stage-11 jet was found.
Conditional consequence (not a theorem): if no invariant stage-11 jet with dF^dG != 0, S_u != 0 exists, then for an
analytic stellarator-symmetric vacuum class-(b) field the analytic functions |dF^dG|^2 and |S_u|^2 restricted to a
symmetry line have vanishing product, so one vanishes identically there: F constant along the line, or dG = 0 on it, or
S_u = 0 on it (u parallel to B on the line is impossible with |B| varying on irrational tori). These degenerate cases
were not analysed.

## 5. What this means for the stage-10 question on U
- Known zeros of the stage-10 conditions on Z_9: the symmetric locus, and the stellarator family at G = 0. Both are
  explained (a continuous, resp. discrete, symmetry). Lemma 3 shows no discrete symmetry is available on U, and on U a
  magnetic symmetry forces u Killing (X7). A non-symmetric zero on U would need an unexplained coincidence.
- Any proof that stage 10 forces symmetry must use G != 0: with dF^dG != 0 and S_u(0) != 0 alone it is false
  (the stellarator family).
- Strategy remark: by Lemma 2 the near-symmetric regime is singular (the symmetric kernel directions are absorbed with
  coefficients ~1/strain); this is where X12's continuation (K -> 0) operates. Over C the transfer degenerates on a
  quadric that has no real points, so a purely complex-algebraic (Groebner over Q) proof may meet complex solutions;
  positivity of (a^2+2)^2 s^2 + 4(a^2+1) t^2 is the natural real ingredient.
- Not achieved: an exact elimination of the 14 net stage-10 conditions on the 9-dim quotient (sizes: 17 variables,
  22 rational equations of high degree after the linear eliminations; not attempted beyond estimates). Structure that
  any such computation can use: stage-9 jets are (2-jet, 2 level-3 directions, 5 level-8 junk, level 9) with levels
  4..7 determined (M16's projections, reproduced on the invariant family); Lemma 2 gives the level-(L-1) elimination
  in closed form (stream part by inverting (H13 d_y - H23 d_x) Delta, B-part by a 2x2 system with determinant
  ~ (a^2+2)^2 s^2 + 4(a^2+1) t^2).
- Suggested next steps: (1) referee Proposition 4 and Lemmas 1-3; (2) the second-generation transfer (how the 5 junk
  directions enter two levels up) in closed form, like Lemma 2, to see whether it has a real degeneracy locus on U;
  (3) X12's searches: keep the G guard (the G = 0 stellarator zeros are genuine attractors) and report the strain at
  endpoints (small strain is Lemma 2's singular regime).

## Files
`theorem.md` (Lemmas 1-3), `NOTES.md`, `inv_counts.py`, `phi_lemma.py`, `transfer_sym.py`, `inv_cont.py`,
`inv_spectrum.py`, `inv_branch.py`, `mp_refine.py`, `trace_inv.py`; logs and jets in `runs/`.
