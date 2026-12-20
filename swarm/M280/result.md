# M280 result · B4 split into companions, with proofs

## Important

1. **The split is written and the easy proof lanes can start now.** B4 is an assembly of B4.1a–d,
   B4.2, B4.3, B4.4, B4.5 ([split.md](split.md)). B4.1a–d, B4.2 and B4.3 have complete step-by-step
   proofs. They use only 01, 02, 35 and the existing atlas lemmas.
2. **Part 3: the finite-order join has no short proof of its own, and the flat frontier absorbs it
   only from transverse order 3.** At order 2 the shear input is not available: the 1-jet leaves
   $A'(0)$ free, and in unit strength $\Theta'(0)=A'(0)I_1+A_0(a_0P_0-2K_0)I_2$ with $I_1>0$
   (formula numerical to 3e-13 against the return angle's derivative; that an equilibrium of order
   exactly two realizes the zero is a CLAIM by Cauchy–Kovalevskaya, not checked by a program).
   At order 1 the pivot $J$ can vanish and the pairing can be zero. So B4.4 uses M181
   (Propositions A and B) for every finite order, behind a new short common-line lemma.
   [B4.4 §1](proofs/B4.4.md#1-verdict-on-part-3).
3. **No gap found** in X186, M181 or M186 at the depth of this expansion. Not every step was
   expanded; the list is in [expansions §9](proofs/B4.5_expansions.md#9-what-a-follow-up-mathematics-lane-must-still-expand).
4. **A shorter route for the shear input (J2), new and not refereed.** The accepted proof passes
   through an analytic model shell built with Cauchy–Kovalevskaya, which Mathlib does not have.
   [B4.5_shear.md](proofs/B4.5_shear.md) proves J2 by pointwise algebra on the frontier surface plus
   one-variable calculus on $[0,\pi]$: an explicit shear formula and a transport lemma for integrals
   over the cubic. It should be refereed before a Lean lane relies on it.
5. **B4 needs no global joint family and no Fourier series outside B4.5.** The local assertion is
   stated in one family, which 01 supplies around the frontier surface, and flatness is a statement
   about $t$-derivatives of $|B|^2$ in that family.

## Results

| Result | Evidence | File |
|---|---|---|
| Companion statements B4.1a–d, B4.3, B4.4, B4.5 with three new definitions (`IsFamilyTranslation`, `HasFluxStrengthJet`, `FrontierSetting`), dependency graph, sizes | statements of ACCEPTED mathematics; the cut is mine | [split.md](split.md) |
| B4.1a–d: the translation in a family, the rotation as a translation, symmetry from agreement, identities (1) with $\lambda$ in place of $h_a$ | ACCEPTED mathematics (X186 §1–2, check §§1–2); step lists internally checked | [proofs/B4.1.md](proofs/B4.1.md) |
| B4.2: the assembly by a maximal interval | same | [proofs/B4.2.md](proofs/B4.2.md) |
| B4.3: varying frontier from 01, 02, 35 and B4.1c | same | [proofs/B4.3.md](proofs/B4.3.md) |
| B4.4a: common line at finite order by Taylor expansion, no Fourier coefficient; B4.4 from B4.4a–c | internally checked | [proofs/B4.4.md §§3–4](proofs/B4.4.md#3-proof-of-b44a) |
| Verdict on part 3, with the table of joining inputs against the transverse order | reading of accepted proofs, internally checked; the failure of shear at order 2 is a CLAIM (explicit formula below, existence of the order-two equilibrium by Cauchy–Kovalevskaya, not checked) | [proofs/B4.4.md §1](proofs/B4.4.md#1-verdict-on-part-3) |
| Shear formula at the join in unit strength, $\Theta'(0)=A'(0)I_1+A_0(a_0P_0-2K_0)I_2$, with the profile equations derived pointwise on $S_0$ | derivation internally checked; numerical (to 3e-13) at five members of the cubic family, 30 digits | [proofs/B4.5_shear.md](proofs/B4.5_shear.md), [shear_check.py](shear_check.py), [shear_check.txt](shear_check.txt) |
| J2 (shear) in full: Steps A–C′, Lemma T (transport of integrals over the cubic), D0–D5, transfer from the rows | CLAIM: complete natural-language proof, internally checked, not refereed; its polynomial and rational identities exact (sympy, 25 with those of (22) and $j_u$); its two integral identities numerical (to 3e-13, five shapes); the chain of Step D numerical (to 1.5e-10 relative, 25 shapes) | [proofs/B4.5_shear.md](proofs/B4.5_shear.md), [shear_algebra.py](shear_algebra.py), [shear_algebra.txt](shear_algebra.txt), [shear_scan.py](shear_scan.py), [shear_scan.txt](shear_scan.txt) |
| J1: the seven items of the join geometry as step lists; the normal force balance; the first-order facts and $j_u$ (X155 (22)), also to infinite order | ACCEPTED mathematics; step lists internally checked; the $j_u$ identity exact (sympy) | [proofs/B4.5_J1.md](proofs/B4.5_J1.md) |
| O.4: the formulas (22) in general strength, the circuit integral by the exact phase, facts 1–2 | ACCEPTED mathematics; step list internally checked; the three formulas exact (sympy, same script) | [proofs/B4.5_O4.md](proofs/B4.5_O4.md) |
| E1b: the six rows, an explicit inverse of the leading matrix (no compactness), (9), (10), (11), propagation, $j_1=7$ | ACCEPTED mathematics; step list internally checked against rows.py's assertions | [proofs/B4.5_E1b.md](proofs/B4.5_E1b.md) |
| E2b body (25)–(29) in three cases with the exact phase, and the recursion (19) (O.1) | ACCEPTED mathematics; step list internally checked | [proofs/B4.5_E2b.md](proofs/B4.5_E2b.md) |
| B4.5: twelve sub-companions with exact statements; the error classes $\mathfrak L,\mathfrak Q,\mathfrak E^\kappa$ with closure rules; interpolation I1–I3; the table of all choices in order | ACCEPTED mathematics; classes and orders internally checked | [proofs/B4.5.md](proofs/B4.5.md) |
| Expansions: level map, rows, transverse estimate, last torus with circle interpolation, components without Fourier series, observations at chosen points (ten steps), final integration, summation, table of compactness uses | internally checked | [proofs/B4.5_expansions.md](proofs/B4.5_expansions.md) |

## What this says about the structure (heuristic unless marked)

* The only global object of B4 is the maximal symmetric interval. Everything else is local at one
  surface in one chart family. (Proved in B4.2's step list.)
* The three frontier cases are the three values of one integer, the least order at which the
  transverse derivative of $|B|^2$ is not constant on the surface. Persistence of a nonzero Fourier
  coefficient is a Taylor expansion with a remainder uniform on the torus.
* With the exact phase of check §5 the source transport has no error. The remaining error calculus
  has three classes and six closure rules; all thresholds are chosen in a fixed order
  ([B4.5 §4](proofs/B4.5.md#4-the-order-of-the-choices)).
* The leading six-by-six matrix of the meridian estimate has an explicit inverse: on the pair
  $(d,u)$ the determinant of a row and its second iterate is $\beta((1+\eta)r_d^2+\rho^{-2}r_u^2)$.
  The compactness argument of rotation §3 is not needed (internally checked, by hand).
* The shear of an isodynamic rotational join is
  $\Theta'(0)=A'I_1+A(aP_0-2K_0)I_2$ in unit strength, and the profile equations are equivalent to
  one identity $G^2f_\psi+ff_\rho+a'f/2-\rho=0$, which transports every integral over the cubic
  (Lemma T). (CLAIM, with the checks listed above.)
* Shear enters B4.5 in four places: $h_a=0$ or its flatness off $\mathcal O$ (S.1, S.2), the
  second case of the last torus (E1c), the recovery of $h_n$ (E2a Step 9), and the order-18 zero at
  alignment (E2a Step 5). First-order shear suffices in all four.
* The Lean proof of 34 has zero pairing in its `Join` structure, so its high-mode and fixed-mode
  files do not transfer to nonzero pairing. Its analysis lemmas do. (Inferred from grep.)

## What failed, with scope

* **Absorbing the finite-order join into the flat frontier.** Shown: the common-line rotation
  estimate reads shear, which the jets give only for order $\ge3$; at order 2 it can vanish (CLAIM);
  at order 1 $J$ is not bounded away from zero. What might still work: for order $\ge2$, a two-point
  elimination of $h$ that needs neither shear nor the polynomial
  ([B4.4 §6](proofs/B4.4.md#6-an-idea-not-pursued)); not checked, and it would not remove M181 at
  order 1.
* **Direct reuse of 34's `ZeroJoinSetting` lemmas in B4.5.** They require `IsRegularAngularAction`
  and $A(t_0)=0$. A common weaker setting is needed first
  ([expansions §10](proofs/B4.5_expansions.md#10-library-gaps-for-b45)).
* I could not open the X316 worktree; the orchestrator's copy in `x316_drafts/` (at `ef144ed`) was
  used. If the review changes B4, only `FrontierSetting` and B4.2 are affected.

## Library gaps

* **Mathlib:** interpolation between $C^j$ norms on a product slab (I3; the one-variable core is in
  `ZeroJoinInterpolate`); chain-rule bounds for compositions with a near-identity map (rules 3 and
  6); $C^k$ bounds for inverses of matrix-valued functions; smooth dependence on parameters of linear
  ODE with estimates; the covariance inequality for two monotone functions (shear file, D0).
  **Cauchy–Kovalevskaya is not in Mathlib**: the accepted proof of the shear input builds an
  analytic model shell with it; the route of [B4.5_shear.md](proofs/B4.5_shear.md) does not need it.
  Existing and sufficient: smooth flows and ODE uniqueness, Gronwall, Fourier coefficients on the
  circle, inverse function theorem, differentiation under the integral sign.
* **`lean-pressure`:** a generalization of `contDiffOn_orbit` and the `RegularAction*` lemmas to an
  arbitrary integral vector (B4.1a); restriction and label-reversal lemmas for bands and families;
  a setting weaker than `ZeroJoinSetting` shared by 34, B4.4 and B4.5; the reference frame of
  `ZeroJoinMeridian*` with source terms.

## Unfinished and pending

No run is going and no cluster request is pending. The lane's programs are `shear_check.py`
(mpmath, 30 digits), `shear_algebra.py` (sympy) and `shear_scan.py` (mpmath, 25 digits), each a few
seconds; all exit 0 and their transcripts are in git. In `shear_algebra.py` three expected forms
were wrong in sign or scale on the first runs, and one block failed because sympy did not combine
square roots of symbols not declared positive; I corrected the test expressions (not the formulas
of the proof) and rewrote that block with rational quantities. The transcript is the final run.

## Not expanded, and what I would do next

A follow-up mathematics lane (about one lane each, no cluster) should expand, in this order:

1. **A referee for [B4.5_shear.md](proofs/B4.5_shear.md)** (Lemma T, D4, Step C′). J2 blocks S, E1c,
   E2a and E2b.
2. **Proposition A of M181 at nonzero pairing**, written against the Lean route of `ZeroJoinHigh`
   (failure sequences), which does not build the degree-21 polynomial.
3. The rows R.1–R.6 as Lean identities (they are assertions of rows.py; no step list exists).
4. S.5, the uniform bounds in the slope $r$ of the normalized phase quantities, as estimates.
5. A program check that an equilibrium of order exactly two with zero shear exists (a
   Cauchy–Kovalevskaya series for Grad–Shafranov near a cubic-family curve with $A'(0)$ set to the
   zero-shear value of `shear_check.txt`; minutes of sympy). It does not affect the route.

Ideas not pursued: the two-point elimination of $h$ for order $\ge2$; a family-free definition of
flatness by `iteratedFDeriv` of $|B|^2-f\circ s$, which would need a jet-transfer lemma and brings
nothing to the proofs.
