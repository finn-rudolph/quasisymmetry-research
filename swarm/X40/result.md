Last updated 2026-11-21 20:40 by X40

# X40 result: bounded full-jet closure, singular relative images, and contact transport

Exploration completed. No part of (AX)(i) or its analytic version is proved here. The new results distinguish three different operations: deforming a full pointwise stage-9 jet, taking the limit of its relative obstruction image, and re-centring a single solution. The first can be smooth while the second is singular and the third is obstructed.

Evidence labels: the general lemmas have complete written hand proofs, independently audited internally but **unrefereed**; their status is CLAIM pending a referee. Computations below are **CLAIMs using exact arithmetic**, with the parameter point, characteristic and engine stated. No numerical approximation is used. No knowledge-graph status was changed.

## 1. Bounded stage-9 closure can be answered without low-projection saturation

The conditional lemma in `closure_audit.md`, independently rederived in `closure_review.md`, is:

> On the line chart with k0=1 and g0 nonzero, if the full fixed-a=0 stage-9 fibre is smooth of dimension six at a crossing point, the full stage-9 projection to a is smooth there. Every such point admits bounded formal a-series; over R or C the corresponding local implicit-function statement is analytic.

The proof uses a **uniform ideal-generator bound**, not dimension equality alone. After (E0) eliminates a1, there are 43 fixed-a jet coordinates: 25 line derivatives and 18 higher harmonic coordinates. Harmonic pivots, which are units near a=0, eliminate the latter. The T-D syzygy leaves at most

    5 level-1 rows + 9 level-3 rows + 5 level-5 rows = 19

local generators in the remaining 25 coordinates. A smooth six-dimensional special fibre therefore supplies a nonzero 19 by 19 fibre-Jacobian minor, and the implicit-function theorem applies to the entire ideal. Equivalently there are at most 37 generators in 43 fibre coordinates. No division by a is used. The proof includes why the syzygy eliminates rows at the same nominal stage, rather than silently importing stage 10.

At the tested hgs-nonzero points the crossing engine has the form

    A_low[g5,k6,h6,g6,k7,h7],

where A_low is the five-coordinate crossing algebra. Geometric reducedness of a finite A_low certifies the lemma's hypothesis at **every sheet and every value of the six top coordinates**.

`cover_check.py` and `special_shapes.py` verify the following over F_65521:

| (h,g,s) | stratum | reduced finite length |
|---|---|---:|
| (3,5,7) | reference point | 536 |
| (3,5,3) | h=s | 535 |
| (4,3,-5) | 5h+4s=0 | 536 |
| (3,-16,7) | g-4h+4s=0 | 536 |
| (3,5,-6) | 2h+s=0 | 534 |

Every case has a squarefree univariate shape polynomial and four independent linear shape equations. Original rows reduce to the shape ideal, and equal finite colength proves equality of ideals. Adding one to a row fails the check. At the reference point the irreducible degrees are 1,4,10,13,81,197,230, agreeing with the earlier independent M63 census; that agreement is corroboration, not an independent identity check of these exports. Logs: `runs/cover_check.txt`, `runs/special_shapes.txt`.

Thus, at these sampled fibres, **all finite crossing sheets lie in the bounded full stage-9 closure**. On h=s the missing sheet belongs to the separate h-s degeneration at infinity studied by M46; none of the 535 finite sheets is excluded by this a-degeneration. No assertion about every point of any special plane follows from these samples.

This replaces the prior test's costly S-pair/saturation calculation for the full-jet question at smooth sheets. It does not finish that calculation for the projected seven-coordinate ideal. Its special fibre can have dimension at least two, unlike the finite crossing cover, because eliminated top coordinates can diverge. Recovering that larger projected limit would answer a different question.

## 2. Explicit bounded full-jet arcs, including every lower affine equation

The reference fibre has the rational point

    (k1,h1,k2,g1,g2)=(-5071,-14401,-19003,-31682,-27849) mod 65521.

`full_jet_arc.py` constructs two arcs through this sheet, holding the six top coordinates at zero and at (2,3,5,7,11,13), respectively. The 56 raw T,D rows have fixed-a Jacobian rank 37; adjoining the a column leaves that rank unchanged. With those six coordinates fixed, the same invertible minor solves successively through **a^7**. Every coefficient of every raw stage-9 residual vanishes through that order. A second arithmetic path evaluates the original untruncated M25 engine on the resulting polynomial jets and verifies the same coefficients. This checks the truncation implementation, not an independent PDE exporter.

Files: `runs/full_jet_arc_order7.txt`, `work/full_jet_arcs.json`. The smoothness lemma supplies formal continuation beyond the checked order. These are arcs of **pointwise jets**, with h,g,s fixed. They are not asserted to be re-centrings of one solution.

## 3. U11 survives on an actual stage-9 arc, but its saturated image is not the bounded-input image

`moving_analysis.md` proves the needed lattice distinction. For regular matrices B,P over O=k[[a]], put K=ker_O B. Then

    I_cross = P(0) ker B(0),
    I_bounded = P(0)(K/aK),
    I_limit = reduction of ((P ker_F B) intersect O^r), F=k((a)).

The kernel lattice is saturated, and

    I_bounded is contained in I_cross intersect I_limit.

Output saturation allows a bounded residual to have a pole-valued input. It cannot replace the bounded-input problem. With an affine lower source, a Smith pivot a^nu requires the corresponding transformed source to vanish to order nu; retaining only the generic image loses these divisibility conditions.

First, `bounded_image.py` measures this distinction on X39's original Q(a) family at (2,3,5), stage 10. The bounded image has rank five, versus rank seven for both the crossing and saturated-limit images. The map on the regular input kernel has Smith exponents

    0,0,0,0,0,1,2.

Its cokernel therefore has free part O^5 and torsion O/(a) plus O/(a^2). This is an exact sample in X39's engine, not an actual stage-9 family.

The new actual-arc test then imposes all stage-9 equations. `arc_witness.py` reconstructs the Cartesian low witness from the saved arc, using u=N/W with W0=10. Both conversions satisfy the Cartesian witness equations through stage four modulo a^8. `arc_image.py` computes the complete three-level homogeneous fibre along the zero-top arc:

| object | dimension |
|---|---:|
| crossing lower kernel | 12 |
| regular lower kernel | 10 |
| bounded-input image | 5 |
| crossing image | 7 |
| saturated-limit image | 7 |
| span of crossing and limit images | 8 |

The saturated limit is **exactly the zero-strain coordinate image**, although the crossing has s=7. Lower-block singular pivots have orders 1 and 3; the output map again has positive Smith orders 1 and 2. Logs: `runs/arc_witness_order7.txt`, `runs/arc_image_0_order7.txt`. These are one-prime, one-sheet CLAIMs using X39's image engine.

`actual_arc.md` gives the precision argument. Universal first-transfer kernel directions bound the regular lower kernel below by ten and the final image above by seven. The measured nonzero pivots attain both bounds. Thus uncomputed higher coefficients cannot create a later rank change; the a^7 data determine the limit and its chart through a^2. A first attempt at a^4 correctly stopped at an insufficient-precision guard.

This answers an important part of I20/U11: merely restricting to the nonlinear stage-9 solution locus does **not** remove the image jump in this finite-field example. Smoothness of the whole variety and singularity of a projection with low coordinates held fixed are compatible.

## 4. The actual affine source was included; F5 was not identified as a single residue

`line_affine_export.py` uses the same actual arc and retains all 56 lower rows, 24 stage-10 rows, 48 remaining coordinates and the complete affine source. Its relative fibre freezes the five low line coordinates. This differs from the fixed Cartesian low-four-jet fibre in Section 3; no unverified identification of those cuts is made.

At the crossing the lower matrix has rank 32, the pooled matrix rank 42, and the affine augmented matrix rank 43. Thus this actual crossing jet is obstructed at stage 10. The finite-series reduction has lower pivots of orders 1,3 and output pivots of positive orders 1,2, with bounded/crossing/computed-limit image dimensions 8/10/10 and joined dimension 11. The actual constant source raises the latter to 12: in this finite-series comparison, failure is already visible in a shared obstruction direction, not solely in the exchanged direction.

The complete Schur source b_N-Hb_P is saved through a^2 in `runs/line_affine_reduce.txt`; its pivot reconstruction is checked. The regular kernel is exhausted by high directions starting at chi-degree eight, so the residual is affine in these directions through nominal stage 10. `actual_arc.md` and `line_affinity_audit.md` explain the degree argument and the distinction between certified finite-series computations and a conditional all-order rank interpretation of this second fibre cut.

The meaning of F5 at the crossing remains M63's explicit elimination: the X0 column has z^3 pivot 2240hs and lower-row coefficient Omega, giving

    F5 = 2240hs*l5o(Phi6) - Omega*[x^3 z^3]Phi6.

The four other functionals are shared with the observed saturated-limit annihilator, whose fifth coordinate functional is [x^3 z^3]. However, the bounded-input problem has **two** positive output Smith orders and also the lower-block source conditions. The calculations do not identify F5 as the first a-residue of one regular-side function. That prediction requires the full affine change between the two fibre cuts and the contact velocity. The sampled source already has nonzero shared obstructions, so it cannot isolate a hypothetical F5-only failure.

“Zero-strain limit” describes the homogeneous saturated image. It does not make the nonlinear affine system independent of strain.

## 5. Lower line equations, special planes, and higher contact orders

`fuchsian_analysis.md` records a useful all-stage calculation from X39's accepted canonical image. Project its four normalized columns onto the four rows of transverse levels 1 and 3. With m=L-7 their determinant is

    (m+2)(m+1)^2/2.

The raw scales add only h,g,s and integer falling-factorial factors. Thus h=s, 5h+4s=0, g-4h+4s=0 and 2h+s=0 introduce no additional parameter resonance in this correction block while hgs is nonzero. This is not a characteristic polynomial for the entire nonlinear singular vector field.

The chi-only finite L13 coordinate-minus-equation count is eleven when the four lower pivots are full. The tested truncations realize five persistent low data and six transient top coordinates. `l13_numeric_tail.py` verifies at one other low-data point, over F_65521, that levels 1 and 3 through stage 12 leave no compatibility row after the five data are fixed; the six top coordinates move upward at every stage. This supports the recursion picture. Unique formal L13 completion and convergence are not proved: the full-fibre identity must be connected to arbitrary L13-only backgrounds and eventual stabilization of the transient tail. The rational regular chart has a and a^2 poles, so a nonsymmetric regular-singular theorem cannot simply be borrowed from M27's symmetric Lemma F.

The special-plane conclusions are limited but definite:

- **h=s:** a'(0)=g/2 is nonzero; this is not the tangency locus. The circular flux Hessian explains the degeneration of the frozen constant-operator presentation. The sampled finite crossing sheets remain in bounded a-closure. No causal explanation of M46's cusp escape is obtained.
- **5h+4s=0:** cancels the known frozen fifth inverse-x defect, but is neither a lower-level resonance nor a sampled loss of bounded finite sheets. Its nonlinear geometric meaning remains open.
- **g-4h+4s=0:** is first-order tangency to a=0. The sampled cover remains reduced; physical a-parametrization may be ramified.
- **2h+s=0:** changes a convenient harmonic pivot, while the hgs correction block retains rank. The sampled degree drops to 534 without loss of bounded continuation of finite sheets.
- **s=0 and h=0:** are genuine rank-chart changes. The symmetric component on s=0 is an excess component; the 338-point construction concerns a nonsymmetric chart. The five-coordinate reducedness argument must not be applied to those whole fibres unchanged. No new closure classification on either locus was obtained.

For a physical solution of the lower line system, write the five level-5 functions as e(X). Stage 9 imposes e(0)=0 and stage 10 imposes e'(0)=0. Stage 11 adds e''(0) and seven level-7 values; stage 12 adds e'''(0) and their first derivatives. No identity here makes these later conditions automatic. The all-stage lower-block rank calculation supplies no deciding-stage bound.

## 6. What this implies for finite and analytic (AX)(i)

The correct normalized contact derivative of a coordinate of dilation weight w is

    D_tau fbar_j = fbar_(j+1) - (w+j) kbar_1 fbar_j,

so Da=a1, Dh=h1-k1*h, Dg=g1-2*k1*g, and Ds=s1-k1*s. Our fixed-parameter arcs do not impose these relations. A smooth family of pointwise jets is therefore no solution of the physical line evolution.

| proposed implication | valid scope |
|---|---|
| finite (AX)(i) implies analytic (AX)(i) | yes; converse needs an extension theorem |
| analytic (i) replaces finite (i) in M27 Theorem A | yes, retaining parts (ii-a),(ii-b), or their analytic substitutes |
| exclusion from total full-jet regular closure implies analytic nonexistence | yes if a is not identically zero; any finite vanishing order is allowed |
| exclusion only in a frozen-(h,g,s) slice implies analytic nonexistence | no; a genuine re-centring varies those parameters |
| membership in ordinary stage-9 closure implies a contact solution | no |

With grad psi=u cross B, psi' along the symmetry line is a. Strict-extremum axis geometry excludes a identically zero and forces an odd finite vanishing order of a. A definite transverse Hessian forces a'(0) nonzero. These observations remove the extra tangency cases for the original elliptic-axis application, but not for M27's more general local theorem. The unrestricted a-identically-zero branch was also inspected: (E0) gives g=4k(h-s), and an exact restriction of L13 leaves nontrivial differential equations, not an immediate strain-zero conclusion (`a_zero_reduction.py`, `runs/a_zero_reduction.txt`).

On smooth crossing fibres, ordinary stage-9 closure exclusion is unavailable. Imposing the prescribed contact tangent restores the five complete stage-10 functions, exactly the common-zero problem of K71. Higher-stage closure could give a stronger necessary condition for analytic germs, but no smaller all-parameter condition or finite exceptional set is produced here. In particular the open (ii-a) first target is not removed by replacing only (i) with an analytic assertion.

## 7. What this says about the structure

**Hand proof, unrefereed:** the full stage-9 family is smooth over a at every smooth six-dimensional crossing point. The phase-coordinate poles and the exchange of two low directions for two top directions can occur inside this smooth family. Singular elimination coordinates need not mean singular total geometry.

**Exact sample CLAIM:** all finite sheets at the five tested fibres have bounded continuation. The actual-arc image nevertheless jumps to the zero-strain saturated image. The map from the bounded-input lattice has a cokernel with torsion of orders one and two. The nonlinear lower equations do not erase U11; they do not erase the strain from the affine source either.

**Hand consequence / exact sample:** closure and physical propagation are different. The first physical compatibility remains stage 10; the actual source was nonzero already at order zero in the sample. Neither smoothness nor the Smith orders decide (AX)(i).

New ideas and unexplained observations for the ledger:

1. Use crossing-fibre reducedness plus the uniform syzygy generator bound instead of global regular-chart saturation when the question is bounded full-jet closure.
2. Track the input kernel lattice and affine divisibility, not just the saturated output image. The actual arc has lower orders 1,3 and output orders 1,2. Their precise relation to the regular ODE's a,a^2 pivots remains unexplained.
3. The uniform projected CF determinant removes U9/U10 from the candidate resonance list for the four lower frozen correction rows. Their significance, if any, lies in the higher affine constraints or global cover geometry.
4. The promising next calculation is a source-preserving identification of the two fibre cuts, followed by the **prescribed contact** derivative. The tools here make that a small finite-series block calculation. A rank comparison alone cannot identify F5 or shrink the common-zero problem.
5. Singular/nonreduced crossing fibres remain the place where ordinary closure could add information. A failed Jacobian test there is not itself a nonclosure certificate.

## 8. Files, reproducibility, failures, and stop reason

Proofs and analysis: `closure_audit.md`, `closure_review.md`, `moving_analysis.md`, `actual_arc.md`, `line_affinity_audit.md`, `fuchsian_analysis.md`.

Principal reproductions, from the repository root with outputs redirected inside X40:

    swarm/sw run X40 swarm/X40/cover_check.py
    swarm/sw run X40 swarm/X40/special_shapes.py
    swarm/sw run X40 swarm/X40/full_jet_arc.py 7
    swarm/sw run X40 swarm/X40/arc_witness.py
    swarm/sw run X40 swarm/X40/arc_image.py 0
    swarm/sw run X40 swarm/X40/line_affine_export.py
    swarm/sw run X40 swarm/X40/line_affine_reduce.py
    swarm/sw run X40 swarm/X40/l13_numeric_tail.py --L 12

`arc_linear.py` is reusable truncated-series Schur/kernel/image code with explicit precision loss. `bounded_image.py` reproduces the rational-family comparison. Exact arc coefficients, compact matrix data, and special-fibre inputs are in `work/`; the named `.txt` outputs are in `runs/`. All new evidence is below the 2 MB limit and is included by the final swarm sync. No cluster request was made.

Failures were retained plainly: the first arc run used the wrong flint coefficient API; serialization then needed integer conversion; the L13 support audit initially treated the degree -1 of the zero polynomial as a used variable. All were fixed and their relevant checks passed. The insufficient-series-precision guard caused a controlled stop, resolved by extending the arcs to order seven. Recomputing a deliberately altered shape basis timed out; reducing degree-535 shape rows backward was unnecessary and stopped. Forward inclusion plus equal colength supplies the simpler complete verification. No global saturation or plane campaign was repeated.

The lane stops because the full-jet closure question at smooth sheets, the actual-arc U11 test, the bounded-input distinction, and a complete affine source sample have been explored and checked. The remaining gaps require a new source/contact identity, a singular-fibre argument, or a formal-extension theorem. Further repetitions at ordinary parameter points would not establish those statements. Finite (AX)(i), analytic (AX)(i), a general nonsymmetric Fuchsian theorem, and the identification of F5 as a specific residue remain open. No computation remains active.
