Last updated 2026-11-22 22:34 by X41 (Codex), structural assistant

# Generic completeness of the constructed stage-10 normalized resonance family

Evidence: exact rational identities, whole finite-algebra arithmetic over F_65521, and the complete finite/properness proof below. Independent source/arithmetic replay has PASSED; see `stage10_generic_audit.md`. No inference is made from an arbitrary modular unit ideal or a sample of background roots.

Let K=Q(r,z), with r=g/h, z=h^-2, A=a2/h^3 and B=a3/h^5. On the generic parameter field, every FULL original normalized stage-10 solution has the three candidate low-normal formulas. Equivalently, its three invertible low-normal offsets U,V,W vanish. The generic normalized stage-10 scheme is exactly the constructed reduced degree-nine family, together with its separately known free top-background coordinate. Sections 1–4 establish point completeness; Section 5 upgrades it to scheme equality. This statement does not classify exceptional parameter specializations.

## 1. Exact original source and exhaustive background cases

`stage10_background_probe.py` verifies that all17 rows of `scaled_offsets_stage10_filtered.json.gz` are IDENTICAL polynomials to the independently generated stage10-only `scaled_offsets_full10.json.gz`. No stage11 constraint is imported through the filter. These are the equivalent unconditional five-variable normalized source equations after the already recorded parameter-unit background pivots and invertible weighted offset change.

The no-product cubic module has six necessary linear equations M(A,B,r,z)*e=0, e=(U,V,W). Their exact source operations are retained in `scaled_offset_module_stage10_cubic.json.gz`. For its rows0,1,4,

    det M[0,1,4] = (27/5)*r^2*(r+8)^2*T*E,

where T is the explicit linear-A polynomial `T_scaled` and E is the1099-term polynomial `common_divided_by_T` in `stage10_linear_minors.json.gz`. `stage10_structure_probe.py` verifies the parameter-only quotient. Thus e!=0 forces T*E=0 over K. This uses one invertible scalar factor, not a multivariate-gcd-to-unit inference.

The first two coefficient rows are exactly the same stage9 rows used by `scaled_offset_scalar.py`. Their cofactor vector p is divided only by an existing parameter unit. Original zero-constant quadratic rows0,1,9 give scalar expressions

    f_i(delta*p)=c_i*delta*(L_i+delta*Q_i),

with c_i parameter units. All Q_i have a common574-term factor J. The two exact determinant identities are

    L0*Q1-L1*Q0 = (parameter unit)*J*R,
    L0*Q9-L9*Q0 = (parameter unit)*J*S,

where R and S have3829 and3258 terms. The parameter units and complete factor products are in `scaled_offset_scalar.json.gz` and `scaled_offset_scalar09.json.gz`.

These compatibilities are necessary even where p=0: there all L_i,Q_i vanish. Where p!=0, the two selected rows have rank two and e=delta*p; nonzero e gives delta!=0 and the displayed compatibilities. On J=0, the same argument gives L0=L1=L9=0; at p=0 those identities again hold automatically. Therefore every nonzero-offset point lies in at least one of the following exhaustive cases:

1. T=J=L0=0.
2. T=R=S=0.
3. E=J=L0=L1=L9=0.
4. E=R=S=0.

The cases deliberately include extra points. No J, cofactor coordinate, or background polynomial is canceled from a solution equation.

## 2. The local base and finite background covers

Set p0=65521 and

    O = Z[r,z] localized at (p0,r-6,z-1).

This is a local domain with fraction field K and residue field F_p0. Every rational coefficient used below is p0-integral. All original parameter guards are units at the closed point. A regular coefficient whose residue there is nonzero is a unit of O.

For the two T cases, T is linear in A and its A-leading coefficient is a unit at the closed point. Hence A=A_T is regular over O. For case1, J has B-degree3 after this substitution; for case2, R has B-degree6. Their degrees are preserved and their leading coefficients are nonzero modulo p0. Each becomes monic after multiplication by a unit, giving a finite B cover over O. The residue-field extended gcds of (J,L0) and (R,S) are1. The resulting finite O-algebras have zero residue and are zero by Nakayama. Thus cases1 and2 have no geometric generic point. All leading and gcd witnesses are in `stage10_tbranch_probe.json.gz` and `stage10_remaining_models.json`.

For case3, let Q(A)=Res_B(E,J). The exact Sylvester degree matrix gives the universal bound deg_A Q<=24. At(r,z)=(6,1), the rational resultant has degree24, and its leading coefficient stays nonzero modulo p0. Thus Q has a unit A-leading coefficient in O. Also E has B-degree4 with leading coefficient independent of A and nonzero at the closed point. The quotient by E,J is therefore finite over O: first A is integral via Q, then B is integral via E. Adding the three L_i preserves finiteness. `stage10_jbranch_model.py` checks all source coefficients, both unit leading coefficients, and the complete residue-field resultant projection.

For case4 use Q(A)=Res_B(E,S). Its coarse A-degree bound is44. Put t=A^-1 and b=B/A^2. The weighted top forms of E and S have weights8 and11 and share an exact factor of positive degree one in b. Their9-by9 Sylvester matrix over K[[t]] has corank at least one at t=0, so its determinant is divisible by t. The scaling identity

    Res_b(t^8 E(t^-1,b/t^2), t^11 S(t^-1,b/t^2))
      = t^44 * Res_B(E,S)(t^-1)

therefore proves deg_A Q<=43. This is an exact generic bound, not an observed specialized degree. The rational fibre resultant attains43 and its leading coefficient is nonzero modulo p0. Together with the same unit B-leading coefficient of E, this makes the quotient by E,S finite over O; adding R again preserves finiteness. The common-factor quotients and leading-unit witnesses are retained in `stage10_leading_corank.json.gz` and `stage10_remaining_models.json`.

## 3. Whole finite fibres for the E cases

In case3 the necessary A-resultants have exact gcd degree7 in the closed fibre. The source equations then give a monic linear B graph over the WHOLE degree7 residue algebra. In case4 the resultant gcd has degree14, with the same degree7 geometric support; the repeated factor is retained, and the computation explicitly works on the reduced support only to exclude geometric points. The B equations again give a linear graph. Nilpotents are not assumed absent from the original finite O-model.

Every possible geometric closed-fibre point is therefore included in these small finite algebras. Neither irreducibility nor rationality of a root is assumed. Nonunit coefficients trigger a recorded coprime split, never an unrecorded division. The modular projection gcds are checked directly; no rational Bezout identity with a potentially bad denominator is used implicitly.

At all these background points the full six-row matrix M has rank two with a certified unit2-by2 minor. Its3-by3 minors vanish identically on E=0. The pivot consequently lifts to a unit on the finite background model (units modulo the nilradical remain units, and Nakayama applies to its finite multiplication cokernel). The kernel is a regular line e=delta*w there.

Substitute this direction into ALL17 original stage10 rows. Individually homogenize each scalar polynomial to its ORIGINAL offset degree, before any modular reduction, obtaining a closed subscheme of the finite background model times P^1_O. Both E-case certificates give scalar gcd1 on the entire finite residue algebra, and the original top scalar coefficients also generate the unit ideal. Hence neither affine scalar points nor points at infinity occur in the geometric closed fibre.

The model is proper over O, since its background base is finite and its scalar coordinate is projective. If it had a geometric generic point, its closed image in Spec(O) would contain the generic point and therefore the closed point. This contradicts the empty geometric closed fibre. Thus cases3 and4 have no geometric generic point. This proof works over the local ring O; no DVR, flatness, or reducedness assumption is required.

The complete finite-fibre arithmetic is in `stage10_jbranch_fibre.json.gz` and `stage10_ers_fibre.json.gz`. Both computations take about two seconds and less than43MB. The whole coefficient audit counts35005 p0-integral input coefficients.

## 4. Consequence and remaining specialization problem

The four cases exhaust every nonzero-offset generic point and all are excluded. Thus U=V=W=0 at every geometric generic solution. Substitution of these low formulas gives the exact constructed F,G equations already established elsewhere in this lane; their generic fibre has nine geometric points. The invertible weighted change and finite extension adjoining h from h^2=1/z transfer the conclusion to Q(h,g).

This establishes generic POINT completeness with a complete finite/properness mechanism. It does not say that the same four models remain finite at every parameter specialization. Their new leading coefficients and other local units may vanish elsewhere. The full exceptional-parameter classification remains a distinct task. Section 5 supplies the additional scheme argument.

## 5. Equality of the generic schemes, including multiplicities

Let I be the ideal of all17 original reduced stage10 equations in K[U,V,W,A,B], and let R=K[U,V,W,A,B]/I. Every geometric maximal point of R has zero offsets by Sections 1–4, and its background belongs to the constructed degree-nine family. We now show that T*E is nonzero at EVERY such candidate point, generically.

The constant parts of original rows4 and14 generate the candidate F/G algebra by the direct identities in `runs/stage10_zero_offset_link.json.gz`: C4=r²(r+8)³*Fscaled/38400 and C14=−r(r+8)^4*Gscaled/4454400. Here Fscaled and Gscaled are obtained termwise from the canonical F,G by dividing their h-weights11 and14. Every other nonzero original constant row is an explicitly retained polynomial multiple of Fscaled. Thus the ideal equivalence uses only old parameter units. `stage10_candidate_rank.py` also computes their generic resultant directly: it has A-degree9, with parameter-only leading coefficient that is a unit in O. Row4 is quadratic in B, again with parameter-only leading coefficient a unit in O. Their quotient is consequently finite over O, without any graph-coordinate assumption. All five nonzero original constant rows are retained.

The complete closed fibre has a squarefree degree-nine A polynomial and a linear B graph. In this entire finite algebra, both T and E have explicitly verified inverses. The multiplication cokernel of T*E in the finite O-algebra therefore has zero residue, so Nakayama makes it zero. Thus T*E is a unit in the candidate generic algebra. The retained finite-algebra witnesses are in `runs/stage10_candidate_rank.json.gz`; the computation takes less than one second. The source rows, both integral leading coefficients, the resultant, the B graph, and all unit/Euclidean witnesses are recorded.

It follows that T*E belongs to no maximal ideal of R. Indeed a maximal ideal over the finitely generated K-algebra has a geometric point after a finite algebraic extension, and point completeness places it among the candidate points just checked. Hence T*E is a unit of R. The exact three selected linear consequences are equations M_0 e=0 in R, with determinant a parameter unit times T*E. Multiplying by the adjugate proves U=V=W=0 AS ELEMENTS OF R, not only in its reduced quotient.

Therefore I=(U,V,W,F,G), with the previously recorded parameter-unit normalization of F and G. To prove generic reducedness carefully, the candidate integral model C is finite over O, has known generic dimension9, and has closed fibre dimension9. Lifting a closed-fibre basis gives a surjection O^9 -> C by Nakayama. Its kernel has generic rank zero and is a submodule of a free module over the domain O, hence is zero. Thus C is O-free of rank9. Its squarefree degree-nine closed-fibre polynomial and linear B graph make the closed fibre etale. The trace discriminant of this free algebra is consequently a unit at the closed point, and in particular nonzero over the fraction field. Hence the generic candidate algebra is etale. Finite plus a reduced closed fibre alone is not being used without this rank argument. Thus full generic Sigma10, after quotienting the known free top-background factor, is a reduced degree-nine scheme. The field extension from Q(r,z) to Q(h,g), with r=g/h and z=h^-2, preserves this equality.

The complete source replay `stage10_source_link.py` checks every polynomial row operation producing the six linear consequences, the single determinant factorization, the original scalar substitutions, both JR/JS identities, and all local parameter-unit divisions. The corresponding manifest is `runs/stage10_source_link.json.gz`. The separate independent checker has replayed this source chain, both true resultant bounds, every finite model and entire closed algebra, all matrix/scalar/infinity checks, candidate TE units, and the canonical F/G identity. Its completed audit is `stage10_generic_audit.md`.
