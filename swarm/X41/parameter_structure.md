Last updated 2026-11-22 17:01 by X41 (Codex), structural assistant

# Parameter structure of normalized resonance

Status: active continuation of the all-parameter problem. No fixed-pair theorem is repeated here. All computations and formulas below distinguish exact guarded elimination from candidate low-normal relations whose necessity is not yet established. Local resource limits do not settle the main elimination problem.

## 1. Compact low-normal candidates

Write h=h0, g=g0, A=a2 and use v_s0=1. Define

    rho=(g-4h)/2,
    H=1+h^2-2hg+g^2/2.

The proposed relations are

    v_nr2=rho,
    v_s1+v_ni2=H,
    v_nr3=(rho/2)*v_s1-h*H+2h+g/6.                           (C)

The first is v_nr2=a1 on the symmetric background, since a1|L=(g-4h)/2. With tau=g/2-h, the second coefficient is H=1-h^2+2 tau^2; tau is the axis torsion in M40's frame, while the constant 1 is the normalized curvature scale.

The original stage-5 row is exactly

    0=(16h+g)v_s1+(32h^2-16hg-4)v_nr2+(16h+2g)v_ni2
      +8A+56h^3-32h^2g+4hg^2-16h-6g.

Substituting the first two relations in (C) yields, using only g!=0,

    v_s1=(8A+8h^3-14h^2g+g^3+8h-6g)/g.                    (S)

The third relation becomes

    v_nr3=2(g-4h)A/g + N/(12g),
    N=3g^4-18hg^3-18h^2g^2+180h^3g-96h^4
      -16g^2+108hg-96h^2.

Conversely (S), v_nr2=rho and this v_nr3 formula, together with the stage-5 row, recover v_s1+v_ni2=H where 8h+g!=0. On 8h+g=0 the latter needs a separate row; that line is already outside the first guarded high-normal chart.

Evidence: these identities match the two saved rational bases and all sixteen additional rational pairs checked by the moving-family assistant (`runs/moving_family.json`, `runs/moving_fit.json`). The fit of N was checked on held-out pairs. This is strong discovery evidence, not an all-parameter proof. No unverified identity is imposed in the unconditional reduction of Section 2.

Geometric reading: M40 identifies q-(g-4h)s with kappa''/kappa, q=2nr2. Thus the first relation removes the first normal variation of this axis-curvature derivative. The known axis ODEs alone do not force it: M37's arbitrary half-plane curve formulation permits an arbitrary value of that variation. A proof via odd tangent geometry would need an additional statement that the odd projection Pi at the symmetric background lies in {du11=0}; such a statement was not found in the existing record.

## 2. Unconditional five-variable presentation

`affine_reduce.py` reads the exact guarded high-normal reduction, keeps all three low normal variables, and eliminates only affine background variables with coefficients depending on h,g alone. It imposes NO relation from (C).

For normalized s0=1, the original Jacobian already exhibits unit background coefficients:

| background | raw row | coefficient |
|---|---|---|
| a5 | stage 9 D[0,2,3] | 7680 g |
| a6 | stage 10 D[1,2,3] | 92160 g^2 |

These coefficients occur only in the s0 column, so normalizing s0 converts them into parameter-only affine pivots. Other raw rows give the same opportunity. After the high-normal elimination the script finds the following more economical sequence:

| background | reduced-row label | exact coefficient |
|---|---|---|
| a4 | stage 8 T[3,1,0] | h(8h+g)/15 |
| a5 | stage 9 T[2,1,2] | 5h^3 g(8h+g)^2/6112 |
| a6 | stage 10 T[3,1,2] | 15h^5 g^2(8h+g)^3/391168 |
| a7 | stage 11 D[2,2,3] | 21h^7 g^3(8h+g)^4/12517376 |

For a pivot C a_j+B, substitution is made by the polynomial identity

    f -> C^d f(a_j=-B/C),    d=degree_(a_j) f.

On C!=0 this is an exact equivalence after retaining the pivot equation. Every removed polynomial parameter content is recorded as a guard; no content involving the retained unknowns is removed. Therefore these are reversible guarded reductions, not subsets of necessary conditions.

Authorized light runs completed without a solver:

- Stage 10: 1.96 seconds; 27 rows become 21 rows (17 distinct polynomials) in (v_s1,v_nr2,v_nr3,a2,a3), with 28,238 expanded terms. `runs/affine10.json.gz` is 234431 bytes; `runs/affine10.sing` is an unexecuted input for a subsequent authorized main run.
- Stage 11: 12.46 seconds; 56 rows become 49 rows (44 distinct) in the SAME five unknowns, with 157451 expanded terms. `runs/affine11.json.gz` is 1409956 bytes. The expanded Singular text exceeded the repository limit and was not saved; the compressed rows regenerate it.

These bounds are for expanded polynomials in h,g and the five unknowns. The original high-normal chart and every new content guard remain in force. The listed new pivot coefficients add only h,g,8h+g factors, but the complete guard list, including content removals, must be audited before simplifying the chart.

The exact low-formula necessity question can now be posed on this five-variable system. A useful change of variables is to the three deviations from the proposed formulas. Rows that become homogeneous and linear in those deviations may yield a much smaller module certificate than the original augmented-row search. A generic-point rank or a determinant with background zeros is not an all-background proof: its zero locus must still be checked.

## 3. Conditional cubic/quartic presentation and why nine appears

The moving-family assistant has substituted (C), eliminated a4,a5,a6 using parameter-unit pivots, and checked the resulting exact identities. On that candidate branch, stage 9 is one cubic F(X,Y)=0 and stage 10 adds one quartic G(X,Y)=0, where X=a2, Y=a3. Their exact polynomials and coefficient arrays are in `runs/quadratic_elimination.json`; the substitutions and pivot formulas are in `runs/candidate_presentation.json`.

This is an exact description of the branch satisfying the candidate low-normal relations, with the recorded guards. It is not yet an exact description of the entire normalized resonance scheme.

Both polynomials are quadratic in Y. Their relevant coefficients are

    F_3(X,Y)=X^2(alpha(h,g) X-24576 Y),
    [Y^2]F=-4608(6h+g),
    G_4(X,Y)=614400 g^2 X^4,
    [X Y^2]G=221184(2h-g),

where F_3 and G_4 denote the top forms in the BACKGROUND degree in X,Y. Other parameters have degree zero for this statement. Here

    alpha=49152h^2-88576hg+30464g^2-16384.

### Conditional exact degree theorem

For every characteristic-zero parameter pair satisfying

    g(6h+g)(2h-g)!=0,

the affine scheme defined by F=G=0 has length exactly nine. No genericity or random sampling is needed for this conclusion about these two polynomials.

Proof. Homogenize F and G to degrees three and four in projective coordinates [X:Y:Z]. Since g!=0, the degree-four top form of G forces X=0 at infinity Z=0; hence the only common point at infinity is p_infty=[0:1:0]. In the local chart Y=1, put x=X/Y and z=Z/Y, and let a=-4608(6h+g), which is nonzero by hypothesis. The local equations have expansions

    F_hom=a z-24576 x^2+alpha x^3+terms in (xz,z^2),
    G_hom=221184(2h-g) xz+614400g^2 x^4
          +terms in (z^2,x^2z,xz^2,z^3).

The first equation is smooth at the origin, and the formal implicit function theorem gives

    z=(24576/a)x^2+O(x^3).

Substituting in G_hom gives

    G_hom|_(F_hom=0)
      = [221184(2h-g)*24576/a] x^3+O(x^4).

Its leading coefficient is nonzero. Thus the local intersection multiplicity at p_infty is exactly three. In particular F_hom and G_hom have no common component through that point. Any projective curve component would meet the line at infinity, and the only possible meeting point is p_infty, so they have no common component anywhere. Bezout's theorem gives total projective intersection length 3*4=12, leaving affine length 12-3=9. QED, written proof unrefereed.

The extra line 6h+g=0 was introduced to make this local proof simple. It need not be a true degree-drop locus: there F loses its linear z term, so a separate local intersection calculation is required. The line 2h-g=0 is a genuine candidate for escape or degree drop, since it also annihilates the nonic leading coefficient below. No conclusion on either line is claimed here.

## 4. Primitive a2, finite presentations and Gamma11

The exact quadratic resultant calculation gives

    Res_Y(F,G)=2654208 g^2 P(X),
    degree_X P=9,
    leading_X P=30923764531200(2h-g).

An exact first subresultant is U(X)Y+V(X), with degrees three and four in X. If U is invertible modulo P, then Y=-V/U gives a monogenic representation of the candidate algebra. A safe finite-free chart in parameter space additionally inverts Res_X(P,U), all reconstruction denominators, and the previously recorded guards. On that chart P can be made monic and the candidate algebra is rank nine over the parameter ring. The identity gcd(U,V)=1 in the full polynomial ring alone does NOT show U is invertible modulo P at every parameter; use the resultant or explicit Bezout identity over Q(h,g).

The degree proof in Section 3 does not need this monogenic-coordinate guard. It explains the degree and gives every-fibre length on its stated chart, while the resultant presentation supplies an explicit multiplication algebra on a possibly smaller chart. Finite morphism/flatness over a larger parameter domain should be certified through a basis or a projective-family argument, not inferred merely from the word "nine".

Once low-formula necessity and a rank-nine finite presentation of the full Sigma10 are certified, Gamma11 has a small exact description. The affine a7 pivot makes every stage-11 condition a class r_j in the rank-nine algebra A. Multiplication by r_j is a 9-by-9 matrix M_j. The projection of the common-zero locus is the support of

    A/(r_1,...,r_m),

presented as a module over the parameter ring by the block matrix [M_1 ... M_m]. Thus its support is cut out by the 9-by-9 minors (the zeroth Fitting ideal). This computes the projection using finite algebra rather than a large elimination with all background variables.

For a cheaper explicit container, one nonzero norm det M_j gives a curve containing Gamma11 on the finite chart. Two such norms with no common curve component force Gamma11 to be finite there. Each possible parameter zero must still be checked against the full block matrix, and all excluded parameter guards remain separate cases. A zero norm for one row means that row vanishes at SOME sheet; different rows can vanish at different sheets, so intersecting their norm zero sets gives only a container until the common-sheet condition is checked.

## 5. Suggested next certificates

1. Prove the three low-normal candidate relations on the unconditional five-variable ideal. Try exact linear-offset rows before a full Groebner calculation. The original generic run is still meaningful and should continue under its authorized long limit while these light simplifications are checked.
2. Independently check the affine pivot transformations and the F/G substitution identities in a second engine. Then the conditional nine-sheet family becomes reviewable without trusting an output basis.
3. Use X=a2 as primitive variable; the old a6 nonic produces unnecessarily large inverse-coordinate coefficients. A border basis of size nine is an alternative if the primitive coordinate degenerates.
4. Reduce the stage-11 residuals modulo the finite algebra, then form norms or the Fitting presentation to obtain an explicit curve container and isolate the possible finite projection.
5. Audit 2h-g=0, 6h+g=0, h=0 and all original high-normal pivot loci explicitly. A chart denominator is not evidence for a genuine exceptional component.

All outstanding necessity and guard questions remain open in this note. The new exact information is the unconditional five-variable reduction and the degree-nine mechanism for the explicitly defined conditional cubic/quartic family.

## 6. Finite locally free rank nine without the primitive-coordinate discriminant

The degree argument above gives a stronger family statement, suggested by the parent and checked here. Let

    S=Q[h,g,1/(g(6h+g)(2h-g))],
    A=S[X,Y]/(F,G).

Then A is a finite locally free S-module of rank nine. This is a theorem about the explicit conditional cubic/quartic family; identifying it with full Sigma10 still requires the low-normal necessity proof and the recorded jet reconstruction guards.

Proof of finiteness. The Sylvester adjugate identity gives Res_Y(F,G) in the ideal (F,G). Since 2654208 g^2 is a unit of S, the polynomial P(X) belongs to this ideal. Its leading coefficient 30923764531200(2h-g) is also a unit, so X satisfies a monic equation of degree nine over S. The coefficient of Y^2 in F is -4608(6h+g), a unit of S; dividing F by it gives a monic degree-two equation for Y over S[X]. Thus A is finite over S; for example the eighteen monomials X^i Y^j with 0<=i<9 and 0<=j<2 span it.

Proof of local freeness. Section 3 proves that every geometric fibre has length nine, including the generic fibre. Let m be any maximal ideal of S. The minimal number of generators of A_m over S_m is the dimension of A_m/m A_m, namely nine. Lift a residue-field basis and apply Nakayama to obtain a surjection

    S_m^9 -> A_m.

Its kernel K has rank zero over the fraction field because the generic fibre has rank nine. But K is a submodule of a free module over the domain S_m, hence torsion-free. A torsion-free module of rank zero over a domain is zero. Therefore A_m is free of rank nine. As A is finite over the Noetherian ring S, local freeness at every maximal ideal proves that A is finite locally free of rank nine. QED, written proof unrefereed.

Consequently the E41 factor in Res_X(P,U) marks possible failure of the particular graph coordinate Y=-V/U, not failure of finiteness or flatness of this algebra on S. Work in the rank-nine algebra without dividing by U when examining E41. The Fitting-ideal projection method of Section 4 remains valid there. A globally chosen nine-element basis may require charts, but locally free rank nine is enough for the intrinsic determinant/norm and Fitting constructions.

## 7. Light deviation analysis completed

`affine_offsets.py` shifts the unconditional five-variable system by the candidates; this is an invertible coordinate change on g!=0, not an imposition of the candidates. It sets

    u1=v_nr2-rho, u2=v_s1-(S), u3=v_nr3-(candidate),

clears only powers of 12g and recorded parameter content, and records every resulting polynomial in `runs/affine_offsets.json.gz`. The run took about one second and 43 MB. Sixteen listed rows vanish at zero offsets; they are generally mixtures of offset degrees, not homogeneous polynomials in that grading.

Only two displayed rows are directly linear in the offsets, and they are the SAME polynomial: T[2,3,0] and D[1,5,0]. Thus this inspection supplies one linear relation, not three. Nine distinct zero-constant rows with at most 900 terms were exactly factored by `offset_factors.py` (0.10 seconds, 43 MB). Each remained a single irreducible factor of offset degree one or two. No simple product splitting was found. Files: `runs/affine_offsets.txt`, `runs/offset_factors.{txt,json}`.

A next light possibility is to eliminate the six quadratic offset monomials from the coefficient matrix of the eight distinct degree-two, zero-constant rows, together with the one linear row. If their quadratic coefficient block has sufficiently small rank, polynomial row combinations can expose more linear offset equations. A rank over Q(h,g,a2,a3) would only prove a background-open statement; all new determinant loci would need separate treatment.

## 8. Exact dense-background necessity, with explicit exceptional divisors

The proposed light elimination has now been performed. Let X=a2 and Y=a3. The coefficient of u3 in the sole directly linear row factors, up to a nonzero rational scalar, as (8h+g)C, where

    C = 416h^5-2024h^4g+1684h^3g^2+208h^3-413h^2g^3
        -392h^2g+288h^2X+116hg^2-192hgX-28h+9g-16X.

On C!=0, with the previously recorded parameter guards, solve that linear equation for u3 and substitute into the eight zero-constant rows of offset degree at most two. Their remaining quadratic block in (u1^2,u1*u2,u2^2) has rank exactly TWO over Q(h,g,X,Y). Polynomial row operations therefore give additional linear consequences. In particular, after the recorded normalization,

    row(T[4,1,0]) - h^2 row(T[0,2,3])

is linear in (u1,u2). No background content is discarded in obtaining this consequence: the only common factor removed is g. A second independent linear consequence follows by eliminating the two quadratic columns. Every content removed before the two linear rows appear depends only on h,g and is explicitly recorded in the certificate; no unnoticed background localization is used.

The two coefficient rows have term counts (233,146) and (640,440). Their 2-by-2 determinant is a nonzero rational multiple of h^2*g*(8h+g)*C*E, where the irreducible polynomial E(h,g,X,Y) has 1553 terms and separate degrees (29,19,9,4). Exact factor multiplication and all polynomial row operations were checked. The full coefficients, factorization and derivation are in `runs/offset_linear_certificate.json.gz`, `runs/offset_rowrank.json.gz` and `runs/offset_rankfactors.json.gz`; the defining E is stored as the 1553-term determinant factor.

Guard audit: the general Gaussian log also normalizes an UNUSED duplicate row 13 by g*(h+g/4). The factor g+4h is not an original guard. The actual certificate has been trimmed to the dependency graph of rows 0,1,3,11, whose four exact operations divide only by g and h+g/8. These operations were independently replayed as polynomial identities m*row-n*pivot=content*new_row. All base guard polynomials and all four used contents were exactly factored; every irreducible factor belongs to {h,g,g+8h,g+16h,g-2h,g-8h}. Thus g+4h is NOT inverted in the stated dense-background theorem. It remains visible in the broader exploratory Gaussian log to avoid silently hiding that optional division.

Consequently, on the explicit open chart C*E!=0 and the recorded parameter guards, every normalized stage-10 resonance satisfies u1=u2=u3=0. This proves the three proposed low-normal formulas on that chart, independently of rational-slice sampling. Any additional component of the full normalized system on the original parameter chart must lie in C=0 or E=0. Neither divisor is asserted to contain an actual extra component. The nonzero-constant rows and higher-offset-degree rows have not yet been used to exclude them.

The C=0 divisor is linear in X with coefficient 16(18h^2-12hg-1); any elimination of X on this divisor must separately retain the parameter locus 18h^2-12hg-1=0. The E divisor is not a parameter-only exceptional set, and generic-parameter specialization alone cannot remove it.

All these runs were light polynomial arithmetic, with no Groebner solver: u3 elimination 0.76 s / 45 MB; quadratic-block elimination about 0.3 s / 40 MB; content factorization 0.22 s / 41 MB. They are finished. This is a meaningful reduction of the unresolved necessity problem, not a completeness theorem for Sigma10.

## 9. A second exact chart meets every component of E

The authorized degree-three coefficient calculation included the zero-constant cubic rows and u1/u2 multiples of quadratic rows. No Groebner computation was used. The final dependency-minimal certificate needs only three stage-9 rows q0=T[0,2,3], q1=T[2,0,3], q3=T[4,1,0] and four of their u1/u2 multiples. Thus the cubic rows are unnecessary for this particular result.

Thirteen polynomial row operations give an equation u2=0 and a linear equation L1*u1+L2*u2=0 after inverting explicitly listed contents. Inverting L1 then gives u1=0, and the previously solved u3 equation gives u3=0. The contents and L1 factor into original parameter factors, C, and four background factors of 199,233,965,3829 terms, respectively. Let H be the product of those four background factors. Each factor has exact gcd one with E. Hence gcd(E,H)=1; C also has gcd one with E.

The complete, dependency-minimal proof is `runs/offset_degree3_certificate.json.gz` (about 730 KB), generated and exactly replayed by `offset_degree3_audit.py`. It stores all seven input rows, the thirteen operations, final equations, all content factorizations and their sources. Factor products were checked, and E was never inverted. The broader exploratory trace is preserved in `runs/offset_degree3.json.gz` and its bounded `offset_degree3_steps_*.json.gz` shards; no individual file exceeds 2 MB.

Therefore the low-normal candidates are necessary on the second open chart C*H!=0, using only stage-9 conditions and the old parameter guards. Combined with Section 8, any additional stage-10 component must lie in

    {C=0} union {E=0 and H=0}.

This does not exclude extra components that dominate parameter space: E=H=0 is a codimension-at-least-two background locus in the four variables (h,g,X,Y), and could still project dominantly onto the parameter plane. The nonzero-constant equations remain necessary. The statement only reduces the exceptional locus; it is not global necessity or a classification of Sigma10.

The degree-three arithmetic took about 5-7 seconds and peaked below 100 MB. Exact replay, dependency trimming and factor audit took about 5 seconds and 64 MB. All these runs finished.

## 10. Exact weighted form of the C divisor

On h!=0 put r=g/h, z=1/h^2, A=X/h^3, B=Y/h^5. Direct termwise substitution gives

    C/h^5 = 416-2024r+1684r^2-413r^3
            +(288-192r-16z)A
            +(208-392r+116r^2)z+(-28+9r)z^2.

Thus the C chart solves A linearly unless 18-12r-z=0. That parameter/background divisor must be retained separately. The candidate formulas normalize to

    rho/h=(r-4)/2,
    S/h^2=[8A+8-14r+r^3+(8-6r)z]/r,
    R/h^3=2(r-4)A/r
           +[3r^4-18r^3-18r^2+180r-96
             +(-16r^2+108r-96)z]/(12r).

These formulas are polynomial in z after inverting r, and affine in z. Their algebraic validity follows from the explicit formulas, without assuming that all other equations have the same weight parity.

## 11. Additional stage-11 linear consequence

The unconditional affine stage-11 system was shifted by exactly the same invertible offset change. Of its new rows, T[2,5,0], D[0,6,1], D[2,5,0] have zero offset constant and degree two; D[0,7,0] has degree one and is exactly the already known linear relation. The new T[2,5,0] row produces, after the same two quadratic-column eliminations, another linear equation with coefficient term counts (234,147).

Pairing this new equation with the first old linear equation gives determinant

    nonzero rational scalar * h^2*g*(8h+g)*C*K,

where K has 691 terms and separate degrees (h,g,X,Y)=(22,15,7,3). Exact gcd(E,K)=1. The four-operation proof and factorization are in `runs/offset11_linear_certificate.json.gz` (about 32 KB); the gcd is checked in `runs/offset11_difference.json.gz`.

An explicit guard audit matters here. Cleaning the unused D[0,6,1] row after u3 substitution introduces the additional factor g-5h. This is not an original guard. That row is not used in the selected proof. `offset_eliminate.py` now records cleaning guards row by row, and the stage-11 certificate includes only the used inputs 0,3,11,27. Its input guards and removed contents have all been exactly factored against the original six factors {h,g,g+8h,g+16h,g-2h,g-8h}; the audit passes. Thus this stated result does not require g-5h!=0. The broader exploratory row matrix explicitly retains the optional g-5h localization.

On the original parameter chart and C!=0, every stage-11 solution outside E=K=0 must therefore satisfy all three candidate low-normal formulas. The joint exceptional locus is sharper than the earlier E divisor. Since E and K are coprime as polynomials in Q[h,g,X,Y], they are also coprime after passing to Q(h,g)[X,Y]; their intersection is zero-dimensional over the generic parameter field. This only makes the candidate extra backgrounds finite over that field. It does not show that no extra solution exists, and it does not make the projection finite in parameter space. The C=0 chart, all nonzero-constant stage-11 rows and all excluded parameter strata remain necessary.

The full stage-11 offset extraction took about seven seconds and 70 MB; the low-degree linear algebra took under two seconds and 52 MB. The certificate replay and factor audit completed. No process from these calculations remains running.
