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
4. **B4 needs no global joint family and no Fourier series outside B4.5.** The local assertion is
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
| J2 reduced to one inequality (★★) on the one-parameter cubic family | reduction internally checked; (★★) holds at the five samples (numerical); its proof quotes the M186 shell check, whose two integral identities are not re-derived | [proofs/B4.5_shear.md Step D](proofs/B4.5_shear.md) |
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
  ODE with estimates. Existing and sufficient: smooth flows and ODE uniqueness, Gronwall, Fourier
  coefficients on the circle, inverse function theorem.
* **`lean-pressure`:** a generalization of `contDiffOn_orbit` and the `RegularAction*` lemmas to an
  arbitrary integral vector (B4.1a); restriction and label-reversal lemmas for bands and families;
  a setting weaker than `ZeroJoinSetting` shared by 34, B4.4 and B4.5; the reference frame of
  `ZeroJoinMeridian*` with source terms.

## Unfinished and pending

No run is going and no cluster request is pending. The lane's only program is `shear_check.py`
(mpmath, 30 digits, seconds).

## Not expanded, and what I would do next

A follow-up mathematics lane (about one lane each, no cluster) should expand, in this order:

1. **J2, shear, the remaining part.** Steps A–C of [B4.5_shear.md](proofs/B4.5_shear.md) are
   written. Still open: the two integral identities D4, the covariance inequalities D1 and D3 as
   step lists, the reduction to unit strength, the transfer from the rows $c_i$ to the return angle.
   J2 blocks S, E1c, E2a and E2b.
2. **E1b**, the meridian estimates (8)–(11) of rotation.md §3, against rows.py.
3. **E2b body**, (25)–(29) of sources.md §5.
4. **O.1, O.4**: the recursion for the observation rows in $C^{18}$ and the formulas (22).
5. **Proposition A of M181 at nonzero pairing**, written against the Lean route of `ZeroJoinHigh`
   (failure sequences), which does not build the degree-21 polynomial.
6. A program check that an equilibrium of order exactly two with zero shear exists (a
   Cauchy–Kovalevskaya series for Grad–Shafranov near a cubic-family curve with $A'(0)$ set to the
   zero-shear value of `shear_check.txt`; minutes of sympy). It does not affect the route.

Ideas not pursued: the two-point elimination of $h$ for order $\ge2$; a family-free definition of
flatness by `iteratedFDeriv` of $|B|^2-f\circ s$, which would need a jet-transfer lemma and brings
nothing to the proofs.
