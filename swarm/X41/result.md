Last updated 2026-11-22 16:00 by X41 (Codex)

# X41: symmetric resonances and the local obstruction

Status: finished exploration; no active runs and no cluster requests. The global parameter projection Gamma11 and a minimal generic presentation of Sigma9/Sigma10 remain open. No FOUND is claimed.

The main result is a local statement at a fixed parameter pair: at nine explicitly constructed stage-10 resonant lower backgrounds over (h0,g0)=(1,6), every sufficiently nearby stage-10 solution is symmetric, for every a7. Exactly one of these nine backgrounds is real. At stage 11 the same backgrounds have an injective normal Jacobian for every a7,a8. These statements have exact arithmetic and written proofs in [theorem.md](theorem.md); they remain **CLAIM pending referee review**, with exact rather than numerical evidence. Completeness of the nine is explicitly not claimed.

## 1. Exact reduction and its hypotheses

Write F_L(a,x) for the cumulative adapted-coordinate conditions, with F_L(a,0)=0, x=(s0,s_j,nr_j,ni_j), and J_L=D_x F_L(a,0). Normalize a prospective kernel vector by v_s0=1.

The fraction-free reduction in [reduce.py](reduce.py) leaves only

    u=(v_s1,v_nr2,v_nr3),       A_L(h,g,a)u+b_L(h,g,a)=0.

Its exact polynomial rows, all pivots and all discarded parameter factors are stored in [runs/reduced_L11.json.gz](runs/reduced_L11.json.gz). Keep residual rows whose stage label is at most L. The resulting sizes are:

| L | high normal variables eliminated | remaining affine equations | lower background variables in residual system | free top background |
|---|---:|---:|---|---|
| 9 | 12 | 12 | a2,...,a5 | a6 |
| 10 | 15 | 27 | a2,...,a6 | a7 |
| 11 | 18 | 56 | a2,...,a7 | a8 |

**Exact relative to the saved qexp linearization:** this is an equivalent normalized kernel system on the chart

    D=h*g*(g+8h)*(g+16h)*(g-2h)*(g-8h) != 0.

Each elimination replaces a row R by pivot*R-coefficient*pivot_row, keeps the pivot equation, and divides only by recorded units. Reversing the pivots reconstructs all eliminated coordinates uniquely. Thus this is a scheme-level equivalence on D!=0, not just a necessary filter. The parameter factors are guards of this particular reduction, not a computed exceptional set. Equations on D=0 require separate charts.

This gives an explicit low-mode replacement for the missing j=0,1 indicial block, but it does **not** give the requested minimal three/five background equations over Q(h,g). The generic residual ideal calculation timed out. The coefficient matrix and affine column, rather than a universal scalar indicial factor, encode the background dependence.

At (h,g)=(1,6), a polynomial left inverse B of the stage-9 matrix A9 was constructed at multiplier degree five. Exact FLINT multiplication and independently written Singular multiplication both check B*A9=I3; a deliberately corrupted B fails. Therefore J restricted to s0=0 is injective at **every** background at stages 9,10,11 for this fixed pair. This is an exact certificate relative to the recorded high reduction, not an all-parameter result. See [runs/bounded_inverse_certificate.json.gz](runs/bounded_inverse_certificate.json.gz), [verify_inverse.py](verify_inverse.py), and [runs/verify_inverse.txt](runs/verify_inverse.txt).

The identity

    (A*u+b) = (u+B*b, (I-A*B)*b)

then eliminates the low normals scheme-theoretically at this fixed pair. Its proof and a general left-inverse criterion are in [structural_analysis.md](structural_analysis.md), Section 5. The resulting nonminimal residual coefficients grew very large; their stored inverse certificate is compact, but this approach did not supply a useful generic minimal presentation.

## 2. Nine constructed characteristic-zero resonances

[runs/shape_1_6.json](runs/shape_1_6.json) specifies a monic irreducible degree-nine polynomial P(T), T=a6, rational polynomial maps a2,...,a5, and a normalized normal vector v. Coefficients are exact rational strings in ascending powers. Its SHA256 is

    fe828e988ced1b31a0e103dcab53b5a0bb56b6dd917fba1fd603918fce67df10.

**Exact construction:** [shape_check.py](shape_check.py) substitutes these maps into all 55 ORIGINAL saved J10 rows in Q[T]/P; all vanish. The nine roots are distinct. Exact Sturm counting gives exactly one real root, with

    5458216592/987 < a6 < 6824153267/1234.

The decimal display is approximately (5530107.995947315,5530107.995948136); the result uses the rational endpoints. All the other coordinates are real at this root. The parameters satisfy g(g-4h)=12>0, so this constructed real resonant line is relevant to the elliptic boundary in the mission.

The small characteristic-zero solver reported nine points at both (1,6) and (3,5), and an empty stage-11 locus at (1,6). Those are **solver CLAIMs**. Direct substitution certifies the nine constructed points at (1,6), but it does not prove reverse ideal inclusion or completeness. No geometric interpretation of their large algebraic coefficients was found.

## 3. Higher-order rigidity and the exact free coordinate

**Written conditional lemma, unrefereed:** if J has a one-dimensional normalized kernel, the full normalized resonance SCHEME is smooth of the expected codimension, and

    Q(v,v) not in im[J | D_a J*v],

then the local solution set is the symmetric family. Here Q is the homogeneous normal-degree-two term, one half of the Hessian. The proof uses implicit functions twice and a unit after dividing the residual by s0. It excludes all analytic, Puiseux and formal nonsymmetric arcs, including tangential square-root motion. Smoothness of the support alone is insufficient: F=t*y^2+t^2 is a counterexample. See structural_analysis.md, Section 1.

**Exact product consequence of the accepted M64 raw column identity:** for stages covered by that identity (in particular 9–11), let n=L-3. On h!=0 set

    Z_s=s_(n-1)+n*s0*a_n/(2h),
    Z_i=ni_n-s0*a_n/(2h).

Then F_L is independent of a_n in these coordinates. This is an isomorphism of the full finite-stage schemes, preserving s0 and the symmetric family. At stage 10 every intrinsic higher-order obstruction is therefore constant along the transported a7 factor. The brief's proposed isolated a7 tuning cannot occur. A full proof, source scope and the h=0 caveat are in structural_analysis.md, Section 7; the independent exporter also checks the full polynomial identity on the tested slice.

At all nine constructed backgrounds the following characteristic-zero ranks are exact:

    rank J10 = 18,
    rank[J10 | D_a J10*v] = 23,
    rank[J10 | D_a J10*v | Q(v,v)] = 24.

[algebra_quadratic.py](algebra_quadratic.py) checks both qexp and the independent e50 exporter over EVERY factor of P modulo 65521 and 65519. Factor degrees are respectively (1,1,1,1,2,3) and (5,2,2). All rational denominators are units at these primes; selected minor indices and row labels are saved in [runs/algebra_quadratic_p65521.json](runs/algebra_quadratic_p65521.json) and [runs/algebra_quadratic_p65519.json](runs/algebra_quadratic_p65519.json).

These modular checks are used through an exact finite-algebra lemma, not extrapolated from samples. For A=Z_(p)[T]/P, the ideal of the selected minors is the unit ideal modulo p. Since A is finite over Z_(p), Nakayama makes it the unit ideal already in A. This lifts rank lower bounds to every characteristic-zero root. The exact normalized vector and product identity supply the matching upper bounds. The proof is in structural_analysis.md, Section 8.

Rank five in the lower background derivatives gives five independent compatibility equations. Their implicit-function graph is exactly the constructed free a7 line, so the FULL local resonance scheme is smooth and reduced there, without a global completeness claim. The conditional lemma therefore applies: **at each of these nine backgrounds and every a7, the stage-10 solution set germ is exactly symmetric**. The local scheme may still have nilpotent normal directions. Moving h,g is not covered; total-space smoothness would need its own proof.

## 4. The stage-11 exclusion at those backgrounds

After the high normal pivots, the new reduced equations are affine in a7 over Q[T]/P. The reduced rows descending from T[0,0,7] and D[0,0,7] are

    A(T)*a7+B(T)=0,       C(T)*a7+D(T)=0,

and direct exact arithmetic gives gcd(P,A*D-C*B)=1. The row coefficients and witness are in the shape JSON. These two REDUCED equations together with the high-pivot equations are incompatible for every a7 over every constructed lower background. The assertion is not about two isolated raw equations.

There is consequently no normalized stage-11 kernel there. Any kernel with s0=0 vanishes by the lower-stage injectivity and the three new nonzero high pivots. Hence **J11 has full column rank 22 at these nine lower backgrounds, for all a7,a8**. This is exact relative to the saved reduction and original qexp rows; the stage-11 residual formula has not been independently re-exported. Theorem.md gives the argument and its precise scope.

The mechanism is concrete: the next odd level produces two incompatible affine requirements on the previously free a7. It does not yet compute Gamma11 or prove that these are all possible stage-10 backgrounds.

## 5. Case table and unresolved scope

| Case | Established or unresolved |
|---|---|
| D!=0, general h,g | Exact three-normal affine reduction; no minimal generic resonance presentation or projection theorem |
| h=1,g=6, every background | Exact injectivity of J restricted to s0=0, stages 9–11 |
| h=1,g=6, nine constructed lower backgrounds | Exact ranks and written local stage-10 rigidity proof; stage-11 rank22 for all tails |
| h=1,g=6, other lower backgrounds | Not excluded by the construction; completeness and full stage-11 emptiness remain solver CLAIMs |
| D=0, including h=0 | Not settled by this chart; h=0 has the separate invisible top normal direction |
| h,g allowed to move near (1,6) | Fixed-fibre theorem does not establish total resonance smoothness or exclude these arcs |
| Unbounded top a_n with h!=0 | Algebraic product gives exact coordinate transport, but no uniform Euclidean neighborhood width |
| Unbounded lower a-coordinates | Escape and weighted compactification remain unresolved |

No result here decides the interior of Z intersect D_ell, sheets ending at nonsymmetric s0=0 jets, or escape to infinity. No finite-stage result constructs an actual nonsymmetric analytic equilibrium.

The stage-9 sheet problem was not duplicated from M68. A small additional observation is that stage-9 submatrices at the nine constructed stage-10 points have ranks (15,18,19) for J, [J|DaJv], and [J|DaJv|Q] in both exporters over every factor at both primes. This is **exact modular evidence only**: a characteristic-zero upper bound18 for the middle matrix and a smooth stage-9 resonance scheme were not certified. It does not prove stage-9 local rigidity or identify how many of the 536 sheets reach L.

## 6. Failed approaches and practical limits

| Attempt | Outcome and exact scope |
|---|---|
| Generic reduced stage-9 ideal over Q(h,g) | Singular elimination timed out at480s; no conclusion about the ideal. [runs/smallgb9.txt](runs/smallgb9.txt) |
| Polynomial row-module inverse at(1,6) | Identity reached and checked, but its large nonminimal residual GB timed out at180s. [runs/module9_1_6.txt](runs/module9_1_6.txt) |
| Bounded polynomial inverse | Degrees<=4 inconsistent; degree5 succeeded. Large derived residual files were removed, with regeneration hashes in [runs/bounded_artifacts.txt](runs/bounded_artifacts.txt) |
| Cramer chart for the three low normals | Exact but not simplifying: denominator degree6, residual degrees up to12; it adds a background-dependent chart guard. [runs/schur_1_6.json](runs/schur_1_6.json) |
| Simple low-normal relations as module combinations | No certificate at multiplier degree<=2 over Q or <=4 modulo65521. This only rejects the tested supports. [runs/low_relations.txt](runs/low_relations.txt), [runs/low_relations_mod.txt](runs/low_relations_mod.txt) |
| Exact unit-certificate lift at stage11,(1,6) | Singular lift timed out at60s; no certificate. [runs/lift11.txt](runs/lift11.txt) |
| One reduced h=1 line probe modulo37 | Timed out at60s, about644MiB; NO ANSWER. Moreover one residual denominator is divisible by37, so only the primitive integral model was tested. [runs/reduced_line37.txt](runs/reduced_line37.txt) |

All timed-out subprocesses were killed and reaped. The mod37 audit checks all 89 stored guards/pivots and finds them nonzero at the prior g=19 control, but no eliminant was returned, so the positive-control test and projection inference are unavailable. See [runs/guard37_audit.txt](runs/guard37_audit.txt). The earlier mod31/mod37 census does not establish a finite characteristic-zero Gamma11 or show that the mod37 hits lift.

## 7. What this says about the structure

**Exact with written proofs, pending review:** the apparent top background freedom is a coordinate product of the whole nonlinear system. First-order resonance at stage10 can represent a nonreduced normal thickening of L with no nearby nonsymmetric branch. Smoothness of the full resonance scheme makes the quadratic obstruction decisive even for ramified arcs. The stage11 calculation gives a specific next-level incompatibility at the constructed points.

**Exact source comparison:** M63's generic fifth polynomial obstruction has zero first derivative on L, since it is a sum of products involving s, Omega and Phi6, all vanishing there. At L the special z-row cokernel has dimension six, not the generic five. Consequently the resonance equations cannot simply be the five generic functionals differentiated along L. Also, a rank increase by one after adjoining Q does not make its cokernel class a scalar obstruction. See structural_analysis.md, Sections 2–4.

**Heuristic explanation:** the curve/nine-points/empty pattern reflects successive compatibility conditions on a small low-normal system, with the top a-coordinate factored out. The exact computation supports this picture at one parameter pair but does not derive the degree-seven curve, explain the number nine, or determine the parameter exceptional set.

New ideas and unexplained observations to carry forward:

1. Derive the candidate identity v_nr2=(g-4h)/2 on normalized resonance from the horizontal projection or curvature geometry. It matches the simple low-normal relation at(1,6) and the separate(3,5) solver output. Known axis identities alone do not prove it; the bounded module membership attempts failed. If true, it could simplify the generic system before elimination.
2. Seek a certified finite flat degree-nine presentation over a guarded parameter ring, then use the two reduced level-seven rows to compute a parameter resultant. This would address Gamma11 without another full normal-variable elimination. Completeness and all denominators must be certified.
3. At stage9, certify the compatibility ideal and its obstruction module locally on the resonance curve. The modular(15,18,19) observation suggests nonzero quadratic obstruction already at some stage9 resonances. A scalar continuation criterion is proved conditionally in structural_analysis.md, Section6; its generator count and transversality still need verification.
4. Use the exact product before any compactification. It removes the top background coordinate algebraically, but escape in the remaining quotient coordinates is a separate problem.
5. The very simple low-normal relations coexist with large degree-five inverse coefficients and large degree-nine algebraic backgrounds. No geometric reason for this contrast, or for the unique real root, was found.

The reusable tools are guarded high-mode elimination, a polynomial-left-inverse certificate with an independent checker, exact shape verification against original rows, and all-factor finite-algebra rank lifting. They can check other explicitly proposed resonant families without assuming a solver's completeness claim. The two-prime cross-checks and written conditional lemmas are the useful outcome of this lane; the remaining generic tasks need a new structural simplification rather than repetition of the bounded eliminations above.
