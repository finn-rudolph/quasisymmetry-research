# Panel answer (Claude Opus)

**Stance.** Every parametric run so far asks msolve for `[1]` at stage 10. That answer exists only if the stage-10
exceptional set E_10 (parameters off the guards over which a non-symmetric stage-10 jet exists over the algebraic
closure) is empty. E_10 has been probed by rational slices, which cannot see it (K20), and by two one-parameter lines
(M25's s-line at (3, 5) for (i), the guard line 8h0 + g0 = 0 for (ii-a)); and in all four comparable cases (K7) the
first deciding stage had finitely many exceptional parameters that vanished one stage higher. Theorem A needs (AX) at
*some* stage. So: locate E (1), compute at the stage where it is empty in coordinates that respect the gradings (2),
and run two cheap structural tests in parallel (3, 5).

## 1. Locate the exceptional set first: lines with eliminants and an exhaustive F_p census (stages 10 and 11)

- **Idea.** (a) One-parameter lines in general position, eliminated to the line parameter: the eliminant is E_L ∩ line
  over the algebraic closure, rigorously mod p; a general line meets every codimension-one component (curves for
  (ii-a), surfaces for (i)). (b) A census of *every* point of F_p² for (ii-a) (p ≈ 1000) and of F_p³ for (i) (p ≈ 100):
  a component of E of dimension d defined over Q has about p^d points at most primes, a finite E of the K7 type a few
  points at some primes. For (i) also one s0-symbolic line per (h0, g0) ∈ F_p² (p ≈ 50): it sees the projection of E.
- **Why here.** Slices cost 0.1–3 s and the parametric raw conditions over Q take seconds (qexp.py: 9 s for (ii-a), 30 s
  for (i)): a census point is substitute → constant-pivot elimination → msolve, 10^6 points ≈ 300 core-hours. AXP2b
  shows that (ii-a) lines are feasible (6–10 h, up to 200 GB per target). The guard line h0 = 0 (AXP2h: 7.8 h per
  target without answer; H9 at stage 9: out of memory at 128 GB; yet two slices decide at stage 9) is the first place
  to look for a finite E_10: all 6.5·10^4 values of g0 at p = 65521 cost about 20 core-hours.
- **First test (≤ 1 h).** Locally: (ii-a) census at p = 101 (10^4 points), stages 10 and 11, from one symbolic qexp.py
  export (slices.py's stage-pure passes over nmod), calibrated by the stage-9 non-symmetric degree (338 at random
  points, 337 on g0 = h0; K24). In the same hour submit the h0 = 0 census at p = 65521 and the lines (hours each):
  (ii-a) on g0 = 6 and g0 = −5 (h0 symbolic), (i) on an h0-line and a g0-line (the s-line covers the third direction):
  `swarm/M35/ax1.py --vac 1 --pelim 1 --plast 1`, then `msolve -e`.
- **Most likely failure.** The (ii-a) lines at stage 10 are as heavy as AXP2h (then approach 4 on them). Also:
  small-prime artefacts (confirm each hit at a second prime and over Q); finite E without F_p-points.
- **Deliverable.** E_10 and E_11 mod p. Empty: go-ahead for `[1]` runs at that stage. Non-empty: explicit exceptional
  parameters (lifted by CRT and rational reconstruction), then stage 11 and reality tested there. A complex E without
  real points is K8's case and names the positive form to guard; a real one is a counterexample to (AX)_10.

## 2. Restate (AX) at stage 11 and give msolve graded coordinates

- **Idea.** Four knobs, tested separately. (a) *Stage 11*: by transfer the 8 level-10 kernel coordinates enter the 20
  new invariant conditions linearly, so about a dozen conditions join the same core unknowns, which typically lowers
  the F4 solving degree; if E_10 ≠ ∅ there is no `[1]` at stage 10 anyway. (b) *Gradings*: each condition is weighted
  homogeneous for the dilation (k0, h0, s0: 1; g0: 2; a_n, n_n: n; s_j: j + 1), so k0 = 1 is only one chart; the
  chart g0 = 1 (over R: ±1) moves the only inverse from g0 to the guard k0 (F' ≠ 0) and changes every parameter
  degree. More generally, search the Newton polytopes for a unimodular monomial change lowering total degrees, as X35
  did (degrees 17–24 → 11–18; 34 min → 75 s). (c) *Guard the loci where the stage-9 covers lose points to infinity*
  (M31): h0 = s0, 4h0 + 5g0 = 0, g0 = 2h0 for (i) (2h0 + s0 is already a guard); g0 = h0, g0 = 3h0 for (ii-a). A
  parametric certificate's target must vanish there anyway (the guide's degree-1342 target against the true
  (4θ − 13)^4); each locus is a statement with one parameter fewer. (d) *M25's line-function variables* (s-line:
  191 s / 650 MB; the eliminated core: killed at 2.9 GB); append decided targets (K19.3).
- **Why here.** K7 (4 of 4), K18 (only reformulations ever finished), K19. AX's F4 log (degree 21 after 24 h, 0.5 new
  pairs per 1000) shows a high solving degree, which is what extra equations lower.
- **First test (≤ 1 h; msrun.sh; peak RSS and maximal F4 degree from `msolve -v 2`).** Benchmarks with baselines:
  (ii-a) on g0 = 6 (ax9_post.py: killed at 3.1 GB after 244 s); (i) on (1, 6, s0) (core_line.py: killed at 2.9 GB after
  550 s). Variants: stage 11 (`qexp.py --L 11`, elim_explore.py); guards s0 − 1, s0 + 2 on the s-line; M25 variables
  (par_pt.py). For (b) compare degrees and term counts of the 25 (ii-a) conditions in both charts (lines with g0
  fixed are merely rescaled by (b)).
- **Most likely failure.** Stage-11 exports grow several-fold in terms and parameter degree and eat the gain.
- **Deliverable.** A formulation in which the two-parameter (ii-a), then the three-parameter (i) runs finish: (AX)_11
  (i), (ii-a) mod p for all parameters, guard loci as one-parameter runs. Over Q: K23 (a, d) on the guard lines; a full
  two-parameter Q certificate probably needs the structure from 3 and 5.

## 3. Part (i): does det M vanish on the *real* stage-9 variety?

- **Idea.** M32 proved E ⊂ π(V_9 ∩ {det M = 0}) (V_9: invariant stage-9 jets with gs ≠ 0; M: the square linearized odd
  system). M37 noted that this hypersurface has real *parameter* points (degree ≈ 536·34 on a line), but Theorem A needs
  real *jets* only: the relevant set H_R = π(V_9(R) ∩ {det M = 0}) was never examined. If H_R = ∅, (i) holds for all
  real parameters (guard loci apart) by stage-9 data alone, explained by a sign condition: real invariant stage-9 jets
  are transversally rigid, so the axis cannot leave the symmetric type at the rate gs. If H_R ≠ ∅, stage 10 is needed
  only over the real surface H_R: one parameter fewer.
- **Why here.** TR_9 held at all 10 rational slices (at all complex points) and at M36's 8 real invariant jets (M37);
  55 of 536 points are real at (1, 6, 1); the exceptional loci met so far lacked real points because they lay on
  positive definite forms (K8).
- **First test (≤ 1 h).** Continue the real invariant jets of `swarm/M36/runs/symtype.npz` (Gauss–Newton, jetlib) along
  real segments in (h, g, s); on each branch record the smallest singular value of the odd part of the stage-9
  Jacobian on the essential directions (zero exactly where TR_9 fails) and the sign of its determinant in a fixed basis
  (M37's a4_tr.py machinery). A zero or sign change is a point of H_R; confirm it exactly with gx7_export_sym.py +
  gx10_lin.py.
- **Most likely failure.** det M changes sign on real branches; tracking through real discriminant points needs care.
- **Deliverable.** Either (i) reduced to one sign statement for a degree-34 polynomial on a three-dimensional real
  variety, with a structural meaning (c), or the real surface on which (i) needs stage 10.

## 4. Black-box elimination: interpolate norms over the stage-9 covers

- **Idea.** For random combinations f1, f2 of the stage-10 conditions the norm N_f = Π f(x) over the stage-9 points
  (536 for (i); the 338 non-symmetric ones for (ii-a)) is canonical, rational in the parameters, and its numerator
  vanishes on E. Per sample point: `msolve -P 1` (RUR of the cover mod p, seconds), N_f as a resultant (python-flint).
  Interpolate N_f1, N_f2 on a line (rational reconstruction, early termination) and take the gcd: all exceptional
  values on the line, with no symbolic parameter in any Gröbner basis. Bivariately, plus a resultant: (ii-a) for all
  (h0, g0).
- **Why here.** Slices are cheap and complete, parametric runs fail; unlike certificate multipliers (CRT did not
  converge, K23) norms involve no choices; embarrassingly parallel.
- **First test (≤ 1 h).** On the (ii-a) line g0 = 6: N_f(t) at a few hundred t from the qexp.py export, to bound its
  degree D; or D directly as the degree of {stage 9 on the line, f = 0} with t a variable.
- **Most likely failure.** D ≈ 10^4: lines stay feasible (2·10^4 slices), the bivariate (ii-a) (D²/2 slices) does not.
  Without a degree bound the interpolation is probabilistic; degree-drop fibres need separate treatment.
- **Deliverable.** Complete line decisions where line Gröbner bases fail (supports 1); if D ≲ 3000, the first
  all-parameter result for (ii-a) mod p.

## 5. Tangent cone along the symmetric family: Lemma F at j = 0, 1 with level 5

- **Idea.** In the adapted variables the symmetric jets form the linear space L = {s_j = n_j = 0}, a_n free; with s0 an
  unknown, (i) and (ii) are one system. The linear part J of the stage-10 conditions in (s0, s_j, nr_j, ni_j) along L is
  a matrix over Q[h0, g0, a_n]; where J has full column rank, no non-symmetric jet is near L. J completes Lemma F's
  indicial table at j = 0, 1, where its level-3 factors j(j − 1), (j − 1)j(j + 1)(j + 2) vanish: it shows what level 5
  contributes and why nominal stages 9–10 decide first.
- **Why here.** At every slice the stage-10 ideal at s0 = 0 is the reduced linear ideal (M31), so J has full rank there;
  the (ii-b) proof began with relations of this kind, with coefficients in (h, g) alone ((16h + g)s1;
  12(1 + 4hg − 8h²)nr3 − 6(8h + g)ni3 − 2(16h + g)s2; ...).
- **First test (≤ 1 h).** `qexp.py --L 10 --s0 sym` (30 s); ε-linear part along L; fraction-free elimination over
  Q[h0, g0, a]; maximal minors give the degeneracy set Σ.
- **Most likely failure.** It is local: the 536 / 338 isolated stage-9 points away from L are untouched.
- **Deliverable.** An exact theorem over Q, (AX)(i), (ii-a) near the symmetric jets for all (h0, g0) outside Σ; the
  level-5 rows of Lemma F's table; Σ as a target list for 1.

## What I would not try

- More time or memory for the stage-10 `[1]` runs (AX, AXP1, AXP2, the queued 48 h reruns) before 1 has looked at
  E_10: degree 21 without convergence (K18), and under K7's pattern there is no `[1]` to find.
- Homotopy continuation or numerical irreducible decomposition (M31: 396 of 535 points at one slice; K25); for now also
  certified numerics on an open parameter box: its completeness step (no fibre points from infinity: 536 against mixed
  volume 628) is the toric analysis M31 could not do.
- Positivstellensatz / SOS certificates: degree ≈ 30 in about ten variables, and reality is not what decides at generic
  points (stage 10 is empty over C at every slice); keep positivity for a complex E found by 1.
- Whole-system lifts over Q, CRT of multipliers (K23), elimination into a dense core (K19.2; M31 Sec. 6).
- Detours through statements with more parameters ((AXG_10), (A*_10), (P_G); (AXG'_9) is false), "one slice implies
  generic" properness tests (generic validity is not all parameters), more random slices or fibre point counts (K20).
