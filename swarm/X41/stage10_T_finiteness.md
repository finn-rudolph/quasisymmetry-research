Last updated 2026-11-22 23:31 by X41 (Codex), structural assistant

# Finite-projection reduction for noncandidate stage10 points on T=0

Evidence: exact parameter resultants/factor products, whole finite-algebra checks, and the finite/properness argument below. Independent replay of this new exceptional-curve work is pending. The already independently audited generic completeness theorem is separate. This note does not finish the E=0 case or the Qc curve.

Retain the original weighted parameter guard

    r*z*(r+8)*(r+16)*(r-2)*(r-8) != 0.

Use the T,E,J,R,S,L0,L1,L9 notation of `stage10_generic_completeness.md`. Write q=2r-3z+6. On T=0,q!=0, A is fixed by T, and every nonzero normal-offset solution satisfies either J=L0=L1=L9=0 or R=S=0. No cofactor coordinate or J is canceled without that split.

## Exact curve container

`stage10_T_parameter.py` substitutes A=−Tconstant/(16q), clearing the appropriate q power in each polynomial. The recorded contents are1; no extra background factor is discarded. Its exact B-resultants factor, up to nonzero rational scalars, as

    Res_B(J,L0) = r*q^18*Qc*P1232,
    Res_B(R,S)  = H*q^63*Qc^4*P232*P4775,
    H = 7r+z−24.

The subscripts label term counts and distinguish these explicit polynomials. Their separate (r,z) degrees are

    Qc:    (25,19),
    P1232: (52,35),
    P232:  (21,16),
    P4775: (101,76).

All expanded resultants, factor products and source substitutions are retained in `runs/stage10_T_parameter.json.gz` and its named bounded coefficient shards. The R/S computation completed in388 seconds and426MB. An earlier completed arithmetic run failed only its combined-output size assertion; the rerun saved all coefficients in bounded shards. No conclusion depends on that serialization failure.

On q=0, T=0 forces

    z=(2r+6)/3,
    1515r³−6408r²+4484r+144=0.

Thus this stratum already projects to a finite set. `stage10_parameter_leading.py` checks the identity exactly. All three residue-field conjugates were checked together over the irreducible cubic extension of F65521: the full17-row source has quotient dimension9 and offsets zero. The exact Q cubic-field solver likewise printed dimension9 and zero offset normal forms, but its explicit source-membership lift reached the200MB auxiliary scheduling boundary. The latter remains an exact solver CLAIM; no certified all-fibre exclusion is claimed from that interrupted certificate attempt.

## Three parameter curves have no dominating noncandidate component

For W=P4775,P232,P1232, use

    O = Z[r] localized at (65521,r−6).

The exact z-degree of W is preserved at r=6 modulo65521, with nonzero leading coefficient. Hence after a unit normalization O[z]/(W) is finite free. The model manifest `runs/stage10_T_curve_models.json.gz` records these leading coefficients. It also proves that W has no factor depending only on r: modular univariate Bezout witnesses for its z-coefficients give gcd1, and at least one coefficient retains its r-degree with p-unit leading coefficient. A common characteristic-zero monic factor would be p-integral by monic factorization and survive reduction, contradicting those witnesses. Thus a positive-dimensional component contained in W=0 must dominate the r-line.

For P4775 and P232, add the exact necessary B equations R=S=0 after the T substitution. For P1232 add J=L0=L1=L9=0. In each case at least one original B-leading coefficient of its genuine generic degree is a unit on the ENTIRE closed W algebra. The stored inverse witness lifts to a unit of O[z]/(W) by finite-module Nakayama. Consequently the B quotient is finite over O. This is the required finite background model, not an inference from arbitrary modular emptiness.

For P1232 the complete closed background quotient is zero. Its exact Euclidean witnesses are in `runs/stage10_T_curve_JL_n1232_r6.json.gz`. Finite-module Nakayama excludes every generic background on this curve before introducing offsets.

For P4775 and P232 the complete closed background quotient has a linear B graph over the entire degree76 or degree16 algebra. The six original stage10 linear consequences have a unit2-by2 pivot there. Their3-by3 minors all vanish identically on T=0, as checked by `stage10_source_link.py`, so this pivot gives a regular kernel line on the finite background model. Write the offset as delta times its unit-normalized direction.

Substitute into ALL17 original stage10 rows. A row that has zero constant offset part identically over Q is divided by delta, valid for the nonzero-offset question. Each resulting scalar polynomial is homogenized using its ORIGINAL degree after this justified division, before reduction modulo p. The entire finite closed algebra has scalar gcd1, and its leading coefficients also generate the unit ideal. Thus the closed projective scalar model has neither affine points nor points at infinity. It is proper over O because its background is finite and its scalar coordinate is P1. An existing generic point would force a closed-fibre point by properness, a contradiction.

The complete finite-algebra/source/infinity witnesses are

- `runs/stage10_T_curve_RS_n4775_r6.json.gz`, degree76,1.5s/42MB;
- `runs/stage10_T_curve_RS_n232_r6.json.gz`, degree16,1.2s/41MB;
- `runs/stage10_T_curve_JL_n1232_r6.json.gz`, degree35,0.6s/44MB.

Since none of these W has a vertical factor, excluding the generic r-fibre excludes every positive-dimensional parameter image contained in it. Constructibility then makes the remaining parameter images finite. This does not give an explicit point list or assert those finite sets are empty.

## The H line and the unresolved rank-one curve

The H factor in the nominal R/S resultant comes from a B-degree drop. After substituting z=24−7r exactly, R has degree5 in B and S has degree4. Their TRUE affine resultant is a nonzero polynomial of degree252 in r, saved in `runs/stage10_T_Hline.json.gz`. Therefore any actual noncandidate solution on this line projects into its finite root set. The earlier modular background gcd1 alone was not used without this degree audit.

Only Qc remains as a possible curve of parameter values on the T branch. The closed degree19 background model has rank ONE for the stage10 linear offset matrix. Its R/S B-gcd has a repeated quadratic factor; passing to reduced geometric support gives a linear B graph, while both genuine generic B-leading coefficients remain units. Two offset variables must therefore be retained. The degree19 manifests record this open rank case explicitly; no scalar-kernel-line argument is applied to it.

Subject to independent replay, the noncandidate T-branch parameter projection is thus finite away from Qc=0, with q=0 and H=0 already finite. Proving or disproving a dominating noncandidate component over Qc, and controlling the separate E branch, remain open.
