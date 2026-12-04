Last updated 2026-12-04 by the referee of X80 (Claude Opus 5.5)

# X80 review: the area condition on flat QS vacuum tubes (B proved locally at the axis; A reduced to the axis, open)

Refereed: `BRIEF.md`, `BRIEF_NOTES.md`, the statement `statements/area_condition_vacuum.md` and its dictionary,
`lane/result.md` (all of it, as collected at 9283faa), `lane/NOTES.md`, `lane/check.py` and the Singular scripts
(`axis_equations.sing`, `axis_contact.sing`, `axis_geometry.sing` read; all run). M139's result and review were read
for comparison (same statement).

My scripts and logs are in `review/` (all run with `swarm/sw run X80`, cores 4-7):
- `rerun_check.txt`: the lane's `check.py`, unchanged, on a copy of the files from git (SHA256SUMS all OK): all 22
  lines pass, `real 10m1s`, `user 24m0s`.
- `lemmaB/lemmaB_check.py`, `.txt` (4 s): the degree-(k+2) form of `S(n,v)`, the recurrence of the polynomial lemma
  (degrees 0-10), and the determinant of the operator in (2) (degrees 0-10: products of polynomials with positive
  coefficients in `a,b`; at `d=0` it is `2(a+b)^2`, so it can vanish for `ab<0`).
- `propagation/propagation_check.py`, `.txt` (28 s): another route to the propagation step: coordinate Christoffel
  symbols of the Euclidean metric in Frenet tube coordinates, the full Saint-Venant tensor, its lowest-degree part.
- `pstar/` (1 s): X80's `E, J, K` restricted to a helical axis (`helical_export.sing`), evaluated at M132's P*
  ([42a45e8c], M126's engine, independent of X80) in X80's normalisation `h_F=-1`.
- `generic/` (`generic_test.py` 17 s, `contact_check.py` 40 s, `geometry_cubic_check.py` 3 s): X80's `E, J, K`
  (`export_EJK.sing`) on M126's level-≤4 flow X (X64's export `r4_exact.json`, [6ef55225]) at 8 random non-helical
  points with random constants, exact over Q(i); second-engine checks of the single-point test and of the cubic.

## Summary

**Question B is answered yes, by a short local proof that I checked line by line and re-derived** (ACCEPTED). On the
normal plane through one axis point the Saint-Venant compatibility equation `∂yy S11 + ∂xx S22 − 2∂xy S12 = 0`, the
hypothesis `S(n,v)=0`, `S(B,·)=0` and `tr S=0` force every Taylor coefficient of the strain to vanish; ellipticity
enters through a weighted maximum argument (`ab>0`). It needs neither closed fibres, nor `W≠0`, nor rank two. M139
proved B by a different, global method; the two proofs agree.

**Question A is open.** The lane reduced it to the axis, and this reduction is ACCEPTED: on a flat analytic QS vacuum
tube (`W≠0`), `u` is Killing iff `L_u g=0` on the axis, iff `κ` and `σ = ⟨∇F,∇G⟩/|∇F|^2` are constant on the axis,
iff the transverse quadratic term of `u(|u|^2)` vanishes along the axis, iff the axial strain has a zero of order
≥ 4 at one point (5-jet of `u(|u|^2)` at one point). The propagation step was re-derived independently.

The lane's near-axis equations `E` (level 3), `J`, `K` (level 4), on which all its further results rest, are
**exact consequences of M126's level-≤4 system**: they vanish exactly at 8 random points of M126's flow X with all
constants random, and at P* (a non-Killing solution) with `h_FFF = Ξ_4(P*)` reproduced to 14 digits. The further
partial results on A (about 15 theorems: algebraic relations between axial invariants, torsion laws, normal-Hessian
laws, dimension 2-4) are stated for tubes, but their proofs use only `E, J, K` and the accepted level-5 theorems, so
they are statements about real solutions of levels ≤ 5. I accept one of them fully (algebraic axis geometry: a new
part of (N)), one in outline, and grade the rest CLAIM: certificates rerun, inputs confirmed, Puiseux eliminations not
re-derived.

## Verdicts

Notation as in `result.md`: `S = ½L_u g`; on the axis (normalised `B=u=T`, `|B|=1`, `h_F=-1`) the Frenet data `κ,
τ`, `α = ⟨∇_N B,N⟩`, `β = ⟨∇_N B,L⟩`, `ν = τ+β`, `σ`, `e_0 = κ'/κ`, `l = e_0−σ = −α`, `C = 1/(κ^2 ν)`. Dictionary
to M126 (checked, `generic_test.py`): `ν = Im(K̄g)/κ^2`, `σ = Re(K̄g)/κ^2 = Re(g/K)`, `(α+iβ)/2 = Q K̄/K` (Frenet
quadrupole), `C = 1/Im(K̄g) = 4/w_0`, `A = 4ω_F−2`, `B_0 = 4ω_G`, `H = 2h_FF`, `a = 8(ω_F^2+l_FF)`, `b = 16(ω_Fω_G+l_FG)`,
`d_0 = 8(ω_G^2+l_GG)`, `h_0 = (4/3)h_FFF`, `h_1..h_3` from `div B = 0` (M126 Sec. 5).

1. **Question B (result.md, "A normal-plane compatibility equation", "Polynomial lemma").** Statement: `(M,g,B,u,Γ)` as
   in the statement, with `(L_u g)(u, grad ψ)=0` near an arc of `Γ`; then `L_u g=0` near `Γ`. Uses only: `g` flat
   and analytic near the arc, `B≠0` and `u∥B` on it, `div u=0`, `S(B,·)=0`, `ψ` critical on `Γ` with definite
   normal Hessian. **ACCEPTED.** By hand: `S(B,·)=0` from `L_u B^♭ = d g(u,B)+ι_u dB^♭ = 0`; `S_{3i}=O(r^{k+1})`;
   trace-free block; degree k+2 of `S(n,v)`: `2abxyP = (a^2x^2−b^2y^2)Q` (`lemmaB_check.py`); coprimality gives
   `k≥2`, `P=(a^2x^2−b^2y^2)q`, `Q=2abxyq`; equation (1) is the Saint-Venant identity on the plane (no z-derivatives);
   the recurrence `(a^2I+b^2J+4ab(i+1)(j+1))c_i = a^2Jc_{i−2}+b^2Ic_{i+2}` (re-derived by hand, and checked for
   `d ≤ 10`) and the weighted maximum argument are correct. Infinite-order vanishing on every normal plane plus
   analyticity gives `S≡0`. The lane's remark is right: no closed fibres, no rank two; also no `W≠0`.
2. **Reduction for A (result.md, "A reduction for Question A", items 1-4) and the strengthened B.** Items 1 ⇔ 2 ⇔ 3
   ⇔ 4: area condition; transverse quadratic term of `u(|u|^2)` zero along `Γ`; `S=0` on `Γ`; `u` Killing.
   Strengthened B: the transverse quadratic term of `S(n,u)` zero along `Γ` suffices. Hypotheses: flat analytic,
   `W≠0` on `Γ`. **ACCEPTED.** 2 ⇒ 3 (and the B analogue) by hand; it uses no flatness: `u(|u|^2)=2S(v,v)`, the linear
   part of `v` is an isomorphism of the normal plane; for `S(n,v)` the quadratic form is `S(p)(w,Jw)`, which forces a
   scalar, hence zero, block. 3 ⇒ 4 (propagation, equations (4)-(6)): by hand, every term; and independently
   (`propagation_check.py`, coordinate Christoffels, no frame bookkeeping): at degree `m−1`, (5) equals
   `κ(−∂_x C_ij + ∂_i C_1j + ∂_j C_1i)` exactly for `m = 1,2,3`, it forces `P=0`, `Q=c x^m`, and the (1,3,2,2)
   component (minus the lane's (6)) is then `m(β+τ)c x^{m−1}`. With (3), `c=0`.
3. **Axis identities (3), `W = −Hess ψ(∇F×B, ∇F×B)` on `Γ`, and `S_11 = −κ'/κ`, `S_12 = −σ'/(2ν)`.** **ACCEPTED**
   (by hand). (3) agrees with M126 Lemma 6.1 (`w_0 = 4κ^2(τ+2Im Q̃)`, `2Im Q̃ = β`); the strain formulas are M126
   Thm 4 (c) under the dictionary; (8) is M126's level-2 Riccati equation (Thm 4 (b)) at `h_F=-1`.
4. **The near-axis equations `E` (quadratic equation, level 3), `J`, `K` (cubic equations, level 4) of
   `axis_equations.sing`.** **ACCEPTED as tools (exact, second engine).** `generic_test.py`: at 8 random real points
   of M126's 9-dimensional level-≤4 space (`K, g, Q, Q', J`, Bishop frame), constants random with `h_F=-1`, Taylor
   series along X computed exactly over Q(i): `E = J = K = 0` exactly with `h_0 = (4/3)Ξ_4(point)`, and (8) holds;
   controls (one constant or one jet entry shifted by 1) are nonzero. The points have `κ'≠0`, `τ'≠0`, `l'≠0`, so
   every derivative term is tested. `pstar_test.py`: on P* (non-Killing, `σ` varying) `E` vanishes to `1e-59`; `J, K`
   vanish (residual `2e-55`) with `h_0 = −6.60472986833368` = `(4/3)Ξ_4(P*)/(−h_F)` and `h_2, h_3` equal to the
   values from `div B = 0`. The lane's own "independent" check was on a Killing helix only (no derivative terms).
5. **Single-point test (result.md, "A finite test at one point of the axis").** A flat QS vacuum tube is Killing iff
   its axial strain (`e_0`, `σ'`) has a zero of order ≥ 4 at one axis point, iff the 5-jet of `u(|u|^2)` (or of
   `S(n,u)`) vanishes at one axis point. **ACCEPTED.** Logic read line by line (equilibrium of the solved third-order
   system off `l^2+(ν−T)^2 = 0`; the degenerate point `σ=0, ν=1, l=0, T=1` by the triangular linear symbols and the
   order count `2m−5 > m−2`, `2m−7 > m−3`). Inputs recomputed with sympy (`contact_check.py`): coefficients
   `16Cνl`, `−16Cν(ν−T)`; determinant `128C^3ν^2(l^2+(ν−T)^2)`; `E_lin = −2D^2v + (order ≤ 1)`,
   `J_lin = C D^3σ + (order ≤ 2)`. Scope: real data. The ODE part uses only `E, J`: a real solution of levels ≤ 4
   whose axial strain vanishes to order 4 at a point has constant `κ, σ` (Killing level-2 data).
6. **Algebraic axis geometry (result.md, "Algebraic axis geometry").** If on an arc `dz/ds, κ, τ` are algebraic in
   one parameter `z` (an arc of a real algebraic space curve; a field whose Cartesian components are real algebraic
   near the axis), `u` is Killing. **ACCEPTED.** `geometry_cubic_check.py`: with `l = e_0−σ` and (8), `E` is a
   polynomial of degree 3 in `σ` with `σ^3`-coefficient `64Cνe_0`, so `σ` is algebraic over the geometry where `κ`
   varies; then the frame-quotient coordinates of M126/X64 (rational in `κ^2, σ, ν, α, β, τ` and derivatives) are
   algebraic in `z`, the orbit is algebraic, [c398917b] gives constant curvature, [90f798f4] Killing data, item 2
   Killing. The Nash implicit-function step for algebraic fields is standard.
7. **Fixed principal directions of the axial strain (`σ = Eν + J`, incl. `σ` constant).** **Accepted in outline**
   (logic read: the resultant test on the ray `ν = L_0 = λ` with formal Sylvester degrees; the data `12(1+E^2)`, gcd
   `(1+E^2)^7` are the certificate's, rerun, not recomputed). Its extension to curved algebraic branches with finite
   slope `E`, `1+E^2≠0`: CLAIM.
8. **Partial results graded CLAIM** (exact certificates rerun; inputs `E, J, K` confirmed by verdict 4; proofs read
   for structure, the Puiseux/Newton tables and gcds not re-derived): rigidity from the curvature alone
   (`P(κ,κ')=0`; `σ, τ` algebraic over the differential field of `κ`); every algebraic relation between `κ` and `σ`;
   linear projections `q = σ−aν` (all data algebraic over `C(q,q',…)`); the arclength speed over `F_6`
   (the fibre test at 1729 values with the degree bound 1728: the compactification argument is sound); algebraic
   torsion profiles (constant torsion, torsion polynomial in `κ`), their two-variable and differential-field
   versions and the branch restrictions (`σ/ν → ±i`, exponents `{1/2, 11/12} ∪ [1,2]`); `β=0` on an arc; `β`
   constant and affine torsion laws; `α = 0`; fixed principal directions of the normal Hessian; affine relations
   between `α, β`; the dimension bound 2-4 and the reconstructions from `(ν,σ,α,β)` and from `w,…,w'''`; the real
   jet inequality `|lp−βq|^4 ≤ K(1+|p|+|q|)^3` (incidental). Missing for a higher grade: an independent recomputation
   of each leading-face table and gcd from the (now confirmed) `E, J, K`.

## Errors and overstatements

No mathematical error found. Points to note:
- `result.md` l. 8-9 (Summary) and the section headings grade every partial theorem "proved". Their logic rests on
  long exact eliminations checked only by the lane (verdict 8). Correct reading: B, the reduction, the single-point
  test and the algebraic-geometry theorem are proved (ACCEPTED); the rest is CLAIM.
- l. 734-740 ("Independent check"): the helical field is Killing, so all derivative terms vanish there. It does not
  check the equations beyond the Killing family; verdict 4 does.
- l. 52: "The argument uses neither global closure of the fibres nor the rank-two condition": correct; it also uses
  no `W≠0`, which is needed only for the propagation (l. 123).
- Reproducibility: the `.sing` scripts end without `quit;`. `Singular -q axis_contact.sing` from a terminal, as
  `result.md` instructs, prints the message and then waits at the interactive prompt; `python3 check.py` (non-tty)
  and `Singular -q X.sing </dev/null` work. `check.py` fails closed (exact match of the whole output, stderr merged).

## Relation to the graph

Nothing in the graph is contradicted. Through the dictionary: `u` is the normalised witness; in `ℝ^3` A is (N)
[2f15dd88]; for flat metrics it lies between (R5) [4033d044] and (N) (below).

- **Verdict 1: second proof of M139's Theorem B** (M139 REVIEW, proposed fact "Off-diagonal strain forces Killing on
  flat QS vacuum tubes and shells", ACCEPTED). Proposed addition to that fact: "Second proof, local at the axis
  (X80): Saint-Venant compatibility on one normal plane, `S(B,·)=0`, `tr S=0` and a weighted maximum argument force
  all Taylor coefficients of `L_u g` to vanish on every normal plane. Hypotheses: flat analytic metric near an arc of
  `Γ`, `B≠0`, `u∥B` on it, `div u=0`, `[u,B]=0`, `g(u,B)=1`, `ψ` with definite normal Hessian; no closed fibres, no
  rank two, no `W≠0`. Evidence: `swarm/X80/lane/result.md` (first two sections), X80 REVIEW verdict 1,
  `swarm/X80/review/lemmaB/lemmaB_check.txt`." proved | ACCEPTED.
- **Verdicts 2, 3: new fact.** Proposed text: **"Killing from the axis on flat QS vacuum tubes (X80)"**, proved |
  ACCEPTED. On a flat analytic QS vacuum tube (`statements/area_condition_vacuum.md`, any holonomy) with `W≠0` on
  `Γ`: `L_u g = 0` on an arc of `Γ` (equivalently `κ` and `σ = Re(g/K)` constant there) implies `u` Killing near
  `Γ`. Hence: the area condition holds iff the transverse quadratic term of `u(|u|^2)` vanishes along `Γ`; the
  off-diagonal criterion holds already when the transverse quadratic term of `(L_u g)(u, grad ψ)` vanishes along `Γ`.
  Proof: Saint-Venant equations (5), (6) in Frenet tube coordinates; the obstruction coefficient is
  `k(τ+β) = kW/(4κ^2)`. Also: on `Γ`, `W = −Hess ψ(∇F×B, ∇F×B)`, so an elliptic axis with `κ≠0` has `W≠0`. Evidence:
  `swarm/X80/lane/result.md` ("A reduction for Question A"), X80 REVIEW verdicts 2-3,
  `swarm/X80/review/propagation/propagation_check.txt`. Notes: the propagation also follows from M126 Lemma 6.1 (ii)
  with M126 Thm 4 (b) (`κ, a` constant give `τ, Q̃` constant); X80's proof uses only flatness, `S(B,·)=0`,
  `div u = 0`. With (R5) for constant curvature [90f798f4] it gives **(R5) ⇒ A (flat) ⇒ (N)**: if every solution of
  levels ≤ 5 has constant curvature, every flat QS vacuum tube is Killing. It is the vacuum, flat answer to X77 REVIEW
  open question 3 (notes of [6bac4c5a]): the area condition is a jet statement at the axis, at quadratic order.
- **Verdict 5: new fact.** Proposed text: **"Single-point test for the area condition (X80)"**, proved | ACCEPTED. A
  flat QS vacuum tube is Killing iff its axial strain `(κ'/κ, σ'/(2ν))` vanishes to order ≥ 4 at one axis point, iff
  the 5-jet of `u(|u|^2)` (or of `(L_u g)(u, grad ψ)`) vanishes at one axis point; a non-Killing tube has only zeros
  of order ≤ 3 of its axial strain. At levels ≤ 4: every real solution of levels ≤ 4 with `W≠0` whose axial strain
  vanishes to order 4 at a point has constant `κ, σ` (Killing level-2 data). Evidence: `swarm/X80/lane/result.md`
  ("A finite test at one point of the axis"), `swarm/X80/lane/axis_contact.sing`, X80 REVIEW verdict 5,
  `swarm/X80/review/generic/contact_check.txt`. Part of the open fact for A (below).
- **Verdict 6: new part of (N) [2f15dd88].** Proposed text: **"(N) for algebraic axes and algebraic fields (X80)"**,
  proved | ACCEPTED. No pair as in (N) has an axis containing an arc of a real algebraic space curve, in particular no
  closed curve with finitely many Fourier harmonics in any parametrisation; nor a field whose Cartesian components are
  real algebraic (e.g. polynomial or rational) near the axis. More generally (any flat metric): if `dz/ds, κ, τ` are
  algebraic in one parameter `z` on an arc, `u` is Killing. Proof: the level-3 equation is a cubic in `σ = Re(g/K)`
  with leading coefficient `64Cνκ'/κ`, so `σ` is algebraic over the axis geometry; then the orbit is algebraic,
  (R5) for algebraic orbits (X75) [c398917b] gives constant curvature, and (N) for axes of constant curvature on an
  arc [9a2c8571] applies. Evidence: `swarm/X80/lane/result.md` ("Algebraic axis geometry"),
  `swarm/X80/lane/axis_geometry.sing`, X80 REVIEW verdicts 4, 6, `swarm/X80/review/generic/geometry_cubic_check.txt`,
  `swarm/X80/review/generic/generic_test.txt`. It is a statement on real solutions of levels ≤ 5.
- **Verdicts 7, 8: evidence for (T): no transcendental level-5 orbit closure [a6f912ca] and Restrictions on a
  transcendental level-5 closure [29f45d4d]** (all are statements on real solutions of levels ≤ 5 with `W≠0`).
  Proposed evidence line: "X80 (CLAIM; the affine strain-direction case in outline): a real non-Killing solution of
  levels ≤ 5 has `κ, κ'` algebraically independent; `κ` and `σ` algebraically independent; no nonzero real linear
  combination of `1/κ^2` and `σ` satisfying a first-order autonomous algebraic equation; torsion not algebraic in
  `1/κ^2` with a branch where `τ/ν` has a finite limit `≠ 1` (in particular not constant, not polynomial in `κ`);
  `β` not constant; `(α,β)` on no affine line; frame-quotient closure of dimension 2-4 (the graph's (a) bound 3 is
  CLAIM); all data algebraic over `(κ, σ, α, β)`. Files: `swarm/X80/lane/result.md`, `swarm/X80/lane/check.py`;
  X80 REVIEW verdicts 7-8."
- **Open fact for A.** Proposed text: **"The area condition in vacuum on flat tubes (Question A of
  `statements/area_condition_vacuum.md`)"**, open (M139 REVIEW proposes it too; merge both). Equivalent forms (proved,
  ACCEPTED): `[u, grad ψ/|grad ψ|^2] = 0` (M139); `κ` and `σ` constant on the axis of every flat QS vacuum tube
  (X80); the single-point test above. Lies between (R5) and (N): (R5) ⇒ A ⇒ (N).
- **(N) bookkeeping note.** By the identity `W = −Hess ψ(∇F×B, ∇F×B)` on `Γ` (verdict 3) and the nowhere-zero
  curvature of every (N)-axis ([d062b43e], notes), `W≠0` on every axis as in (N) (definite normal Hessian). The item
  "the case W = 0 on the axis" in the missing list of (N) (KNOWN_THEOREMS Sec. 6.2) is therefore empty for (N) as
  defined; `W = 0` at an axis point needs a degenerate normal Hessian, as the graph's note on Theorem A0 [881d8f5d]
  already says at crossings.

## Open questions

1. (A, open.) Does every flat QS vacuum tube have constant `κ` and `σ` on its axis? Equivalently: is every real
   analytic all-level near-axis solution with `W≠0` of constant curvature?
2. Pressure, off-diagonal: does X80's local proof of B carry over to analytic full-profile tubes around a
   nondegenerate elliptic pressure axis (open question [2f603818], which the graph poses on shells)? I think it does,
   verbatim (Important 3).
3. Pressure, propagation: on a flat full-profile tube, does `L_K g = 0` on the axis force `K` Killing? Equations (5),
   (6) change because `∇B` has an antisymmetric part on the axis (the tangential current). If the obstruction
   coefficient stays nonzero, the area condition with pressure [5c4e1065] becomes, by X80's step 2 ⇒ 3 (which uses
   no flatness), a statement about two axial functions.
4. The lane's own open items: the torsion branches with exponents `1/2` and `11/12`; leading coefficient of `T/ν`
   depending on `σ/ν`; the four-dimensional stratum of the dimension bound.

## What it answers

- **B: answered, yes**, for every flat QS vacuum tube, by a proof that is local at the axis and needs less than
  M139's (no closed fibres, no `W≠0`). **A: not answered.** The lane did more than narrow it: A is a question about
  the axis alone (verdicts 2, 5), and a non-Killing tube has a non-algebraic axis curve (verdict 6). The remaining
  theorems are necessary conditions on a counterexample; they are not a proof of A.
- Premise. A in `ℝ^3` is (N) (dictionary). The flat formulation is stronger than the project needs, as M139's referee
  noted; X80's reduction places it exactly: (R5) ⇒ A ⇒ (N). The dictionary's added hypothesis `W≠0` costs nothing
  for curved axes (it follows from ellipticity and `κ≠0`; verdict 3). The dictionary is accurate.
- Consequences if the results hold as stated: for (N), the new part "algebraic axes" (ACCEPTED), the single-point
  test, and (CLAIM) a list of restrictions on a transcendental level-5 closure that complements X75/X78's.

## Tools and techniques

- **Saint-Venant on one normal plane plus a weighted maximum argument.** The proof of B uses only a divergence-free
  `u` with `S(B,·)=0` around a curve on which `ψ` (`grad ψ = B×u`) has a definite normal Hessian. It is
  model-independent: it should apply with pressure, and to any one-scalar strain hypothesis whose leading form on the
  normal plane is coprime to the ellipse form.
- **Propagation from the axis by two compatibility components** (5), (6), with obstruction coefficient `kW/(4κ^2)`:
  turns any statement "strain zero on the axis" into "Killing" on flat tubes.
- **A compact Frenet engine for levels ≤ 4** (`axis_equations.sing`): state `(ν, σ, l, T, l', T', T'')` (the
  fixed-`w_0` frame quotient), `E` solving `l''`, `J` solving `T'''`, `K` quadratic in `T''` (M126's `Ξ_4 = h_FFF`).
  Confirmed against M126's engine (verdict 4); the dictionary above makes it interchangeable with X64's export.
- **Algebraicity reductions feeding [c398917b].** Any algebraic or first-order differential-algebraic ansatz on the
  axis can be tested by showing the remaining data algebraic over it (Puiseux at infinity, resultant gcd on a ray)
  and then applying the algebraic-orbit theorem.
- **Exact fibres plus a degree bound instead of sampling** ("Recovering the arclength speed"): a component of degree
  ≤ D dominant over a line misses at most D finite values, so D+1 exactly empty fibres exclude it. This could replace
  the probabilistic dominance sampling of (T) [a6f912ca] (CLAIM, probability ≤ 4.2e-9) by a deterministic statement,
  if a degree bound and exact fibre computations over Q are affordable.

## Important

1. New, ACCEPTED: the second (local) proof of B; Killing from the axis on flat vacuum tubes, with (R5) ⇒ A ⇒ (N);
   the single-point test; (N) for axes containing an arc of a real algebraic curve (finite Fourier curves included)
   and for real algebraic fields. Proposed texts above.
2. X80's near-axis equations agree exactly with M126's level-≤4 system (8 random points, and P* with `Ξ_4(P*)`
   reproduced). The partial-A theorems therefore rest on sound equations; their eliminations are internally checked
   only (CLAIM).
3. **Referee's observation (unrefereed, by hand): X80's proof of B transfers verbatim to pressure.** On the
   full-profile branch, `[K,B]=0`, `div K=0` and `L_K B^♭=0` ([cd3e43ce]) give `S_K(B,·)=0` and `tr S_K=0`; with
   `B×K = grad Ψ`, `v = K − (g(K,B)/|B|^2)B = (grad Ψ × B)/|B|^2`, so `S_K(grad Ψ, K) = S_K(grad Ψ, v)`; at a
   nondegenerate elliptic pressure axis `Hess Ψ = (T/2π) Hess p` (`T` the period) is definite on the normal planes.
   No other vacuum input enters verdict 1. So on an analytic flat full-profile tube around such an axis,
   `(L_K g)(K, grad Ψ) = 0` forces `K` Killing: the off-diagonal criterion [2f603818] on filled tubes. It needs an independent check before it enters the
   graph (Next steps 1).
4. (N) bookkeeping: "the case W = 0 on the axis" is empty for (N) with a definite normal Hessian (Relation to the
   graph, last item).

## Next steps

1. **Lane (short, cheap): X80's local method with pressure.** (a) Write and check the transfer of verdict 1 to
   full-profile tubes (Important 3): this closes [2f603818] on filled tubes. (b) Redo the propagation (5), (6) with
   the current term (`curl B = −P'(Ψ)K − F'(Ψ)B`; on the axis the transverse block of `∇B` gains an antisymmetric
   part); find the obstruction coefficient. (c) If it is nonzero, [5c4e1065] reduces to two axial functions, as in
   vacuum. Sympy, `review/propagation/propagation_check.py` as a template; 2 GB, no cluster, 2-4 h.
2. **Graph merge:** enter the facts of Relation to the graph (verdicts 1-3, 5, 6 ACCEPTED; 7-8 as evidence lines);
   merge the open A fact with M139's; correct the (N) missing list.
3. **Referee-type lane: upgrade the two most useful CLAIM theorems for (N):** curvature satisfying a first-order
   autonomous algebraic equation, and algebraic torsion profiles (constant torsion). Recompute their leading-face
   tables and gcds from the confirmed `E, J, K` (`review/generic/E.txt, J.txt, K.txt`) in a second engine; 3 h.
4. **For (T):** use X80's coordinates and single-point test on X78's transcendental-closure setting (the test is a
   level-4 statement: on a closure, the axial strain cannot vanish to order 4 anywhere), and test whether the
   exact-fibre/degree-bound method can make X78's dominance sampling deterministic.
