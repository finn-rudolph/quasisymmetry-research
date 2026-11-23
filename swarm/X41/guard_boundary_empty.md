Last updated 2026-11-22 22:02 by X41 (Codex), structural assistant

# Complete original guard-line exclusion through exact degree-drop cancellation

Evidence: exact rational identities, finite-algebra modular certificates with complete finite/properness proofs, and the exact final cancellation below. The zero-offset part has passed independent Singular replay. Independent replay of the newer off-support, on-support complement, and degree-drop arithmetic is requested; formal referee grading remains separate.

The complete conclusion is established for all four lines g=-16h, g=-8h, g=2h and g=8h, with h!=0: the FULL original normalized stage-11 incidence has no point over Qbar on any of these punctured parameter lines. Every final rational calculation has finished. Nothing here uses generic-chart specialization in place of the separately reduced original line equations.

## 1. Exhaustive reduction to one rational factor

Every original solution has either zero or nonzero offsets in the invertible weighted source coordinates. The former case is excluded on all four lines by `guard_zero_finite.md`, including every parameter. For the latter, `guard_off_finite.md` shows that all actual module maximal minors force the exact support L_r(A,z)=0, including its finite exceptional fibres. The separate r=2 support is retained, not replaced by the generic-chart universal T.

On that support, D(z)A+C(z)=0 and gcd(D,C)=1, hence A=-C/D with D nonzero at every affine point. The universal raw-cofactor compatibility of `guard_on_finite.md` introduces no kernel-pivot guard. The exact core parameter bound then splits into verified rational factors. The finite/proper certificates with suffix `_sans38` or `_sans37` exclude the complement of the named rational degree38/37 factor. These are complete closed finite models for that complement, with every leading-degree and cofactor degeneration treated.

It remains to consider roots of one explicit squarefree rational polynomial W(z): degree38 for r=-16,-8,8, and degree37 for r=2. The following argument closes this last case for each completed exact run.

## 2. Exact finite-algebra graph at the degree-drop factor

Let K=Q[z]/(W), without any assumption that W is irreducible. The driver `guard_on_exact_exception.py` first verifies that the parameter content previously removed from the necessary cubic B polynomial is a unit in K. Thus that cubic P(B) remains necessary on every W-root. The universal compatibility H(B) is also necessary by the cofactor argument; its construction did not divide a possibly zero cofactor.

Every division in the Euclidean calculation in K[B] has an explicit inverse and Bezout witness modulo W. The complete trace gives

    gcd(P,H)=B-B0(z).

Consequently every original point at a W-root has B=B0. The exact D inverse gives A=A0=-C/D. No parameter root or extension-field B-root is selected; this is an identity over the entire finite algebra K.

## 3. Exact kernel and a unit linear original row

Evaluate the ORIGINAL necessary linear-module matrix at A0,B0 over K. The modular computation is used only to choose n-1 promising rows and a cofactor coordinate; the final calculation recomputes their cofactors over Q, proves that the chosen coordinate is a unit in K, and checks all matrix pairings exactly. Hence the matrix kernel is exactly the free line spanned by the normalized vector w, and every original offset vector is e=delta*w.

Now substitute this vector, A0 and B0 into an ORIGINAL shifted equation. At r=-16,-8,8, source row0 becomes exactly

    f_0(delta*w,A0,B0)=c(z)*delta,

where c(z) is a unit in K. The coefficient of delta squared is exactly zero in K, not merely zero modulo65521. Its unit linear coefficient has an explicit Bezout witness with W. Thus delta=0 at every geometric K-point, contradicting the nonzero-offset case. Together with Section1, this proves the full normalized original incidence empty on the line.

At r=2, the exact forcing equation is source row1. Row0 vanishes identically on this finite background algebra, so it is not used as a forcing equation. The same exact unit-linear conclusion follows from row1.

The modular projective test alone could not justify this step: its degree38 component had a point at scalar infinity because the highest degree disappeared after reduction. The exact characteristic-zero cancellation is the additional fact which permits using the lower-degree equation.

## 4. Artifacts and completed scope

The decisive final artifacts are `runs/guard_on_exact_g_m16_d38.json.gz`, `runs/guard_on_exact_g_m8_d38.json.gz`, `runs/guard_on_exact_g_2_d37.json.gz`, and `runs/guard_on_exact_g_8_d38.json.gz`, manifests for bounded compressed chunks. They retain W, all coefficient inverses and Bezout polynomials, normalized Euclidean divisions, A0,B0, selected cofactor rows, the exact kernel vector, the original forcing polynomial, and its unit linear coefficient. The matching logs record322.5 seconds/98MB,215.1 seconds/90MB,139.4 seconds/92MB, and172.3 seconds/85MB. All runs are complete.

The additional all-coefficient audits in `guard_full_integrality.py` pass on all four lines. These check every rational lower coefficient of every finite-cover generator, including generators skipped after an early Euclidean unit, as well as all original source and module coefficients. They make the p-integrality hypothesis of the preceding finite models explicit without changing the frozen arithmetic certificates.

The source and earlier exhaustive proofs are `guard_zero_finite.md`, `guard_off_finite.md`, `guard_on_finite.md`, and their named certificate artifacts. The final proof concerns normalized resonance v_s0=1. Any separate s0-zero tail kernels and statements about arbitrary nonlinear jets must be treated with the scope already recorded in the lane's main theorem.

The scalar delta used here parametrizes offsets among the remaining NORMALIZED tangent-incidence coordinates after the exact background pivots. It is not the physical normal amplitude s0 of a nonlinear jet branch. The exact row cancellation therefore classifies normalized first-order resonances on these parameter lines; it is not itself a second-order nonlinear-jet obstruction.
