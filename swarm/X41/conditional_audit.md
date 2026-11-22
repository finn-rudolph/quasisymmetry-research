Last updated 2026-11-22 16:55 by X41 (Codex), parameter-input assistant

# Independent conditional degree and finite-flat audit

Verdict: no logical gap found in `parameter_structure.md` Sections3 and6,
with their stated characteristic-zero hypotheses. The conclusion concerns
the explicitly defined conditional F/G algebra, not yet the full normalized
jet scheme. This is an internal proof audit and independent-engine arithmetic
check, not a referee acceptance.

## Independent exact arithmetic

`check_conditional_singular.py` reads the stored polynomial strings directly
and delegates their arithmetic to Singular. It uses differentiation to recover
coefficients and an explicit4-by-4Sylvester determinant. It does not import the
flint elimination routines, call a resultant routine, or compute a Groebner
basis. The final run took0.355seconds; sampled Singular RSS peaked at24680KB.

The following checks pass as polynomial identities over Q[h,g,X,Y]:

- The complete cubic and quartic background top forms, including the displayed
  alpha coefficient, and both local-infinity coefficients of Y^2 and XY^2.
- det(Sylvester(F,G))=2654208*g^2*P, the degree-nine bound, and
  leading_X(P)=30923764531200*(2h-g).
- The stored U,V identity and both denominator-cleared graph substitutions.
- All12 stored stage-11 graph-remainder identities. The check verifies that
  their labels cover every nonzero stage-11 row in the saved conditional
  presentation and reconstructs each row from its Y coefficients.
- Every M and S multiplier in those12 identities factors entirely into units
  on the declared chart: h,g,g+8h,g+16h,g-2h,g-8h,g+6h. This is checked by exact
  repeated polynomial division until a nonzero rational scalar remains.
- A changed Sylvester entry is detected as a failed determinant identity.

Evidence is `runs/check_conditional_singular.txt`, `.solver.txt`, `.json` and
`.sing`. The JSON hashes every input, generated script and solver log; its
SHA256 is `73204972ffe486a35b6dcd1cb5e208c2e598b1fd86954da61d882a36346fc8ae`.
An initial script used Singular's reserved identifier QQ; the wrapper correctly
reported failure despite Singular returning exit0. That syntax error was fixed
and the entire check rerun. Its diagnostic log remains in
`runs/check_conditional_singular_initial_error.txt`.

## Intersection-length proof

Over an algebraically closed characteristic-zero field, g!=0 keeps the actual
degrees of F and G equal to3 and4. Their only common projective point at infinity
is [0:1:0]. Write a=-4608*(6h+g). On a!=0 the local equation of F is smooth and
solves z=(24576/a)*x^2+O(x^3). The coefficient of x^3 after substituting into G is

    221184*(2h-g)*24576/a.

The independently checked top forms ensure that every other term contributes
order at least4. On2h-g!=0 the local intersection length is exactly3, so no
common curve component can pass through this point. Any projective curve
component would meet the line at infinity, whose only available point is that
one. Thus there is no common component; Bezout gives total length12 and affine
length9. The argument applies to geometric fibres over arbitrary characteristic-
zero residue fields, including the generic parameter field after algebraic
closure. It does not assume simple affine roots.

## Finiteness and local freeness

Let S=Q[h,g,1/(g*(6h+g)*(2h-g))]. The Sylvester identity puts P in (F,G)
because its scalar content2654208*g^2 is a unit. An explicit alternative
membership certificate was also checked. With

    F=aY^2+bY+c, G=eY^2+fY+l,
    U=af-eb, V=al-ec, R=Res_Y(F,G),
    L=aUY-aV+bU,

the polynomial identity is

    aR=(U^2+eL)F-aLG.

Here a is a unit on S, so this directly suffices for P in(F,G). Its leading
X coefficient is a unit; therefore X is integral with degree at most9.
The coefficient a of Y^2 in F is also a unit and is independent of X; therefore
Y is integral of degree at most2 over S[X]. These two monic relations establish
finiteness, before any appeal to fibre lengths.

The local-freeness argument is valid. At every maximal ideal m, the fibre has
dimension9 over its residue field because dimension is unchanged by extension
to an algebraic closure. Lift a basis and use Nakayama to obtain S_m^9 -> A_m.
Its kernel becomes zero over Frac(S), since the generic fibre has dimension9.
As a submodule of a free module over the domain S_m, this kernel is torsion-free
and hence zero. Thus A_m is free of rank9. Finiteness over the Noetherian S
gives finite presentation, and freeness at all maximal localizations implies
finite local freeness. The domain hypothesis is used essentially; the note
states it correctly. No inference from fibre length alone is being made.

## Graph localization and stage11 scope

To identify this algebra with the conditional jet family, intersect the S chart
with all recorded reconstruction guards. To use the particular graph
Y=-V/U, additionally invert Res_X(P,U). Since P is monic after dividing by a
parameter unit, this makes U a unit in S[X]/(P). The exact identities

    aG-eF=UY+V,
    U^2 F(X,-V/U)=a*2654208*g^2*P,
    U^2 G(X,-V/U)=e*2654208*g^2*P

then give the scheme-theoretic graph identification. No reducedness assumption
is needed. The E41 graph factor may therefore exclude points where this
coordinate fails while the F/G family remains finite and flat. It must not be
treated as a proved degeneration of the family or silently discarded.

For every checked stage11 row the saved identity is

    M*U^dy*f(X,-V/U)=Q*P+S*remainder.

U,M,S are units on the stated graph chart. Hence the original row vanishes
if and only if its saved remainder vanishes there. All lower-stage F/G rows
and all12 nonzero stage11 rows are accounted for; only two distinct nonzero
remainders survive. This gives an exact graph-chart description conditional
on the saved jet reconstruction, not on unproved low-normal necessity.

The zeroth-Fitting support description in Section4 is valid for a finite
locally free rank-nine algebra. A global nine-element basis need not be assumed:
use local bases and glue the intrinsic Fitting ideal. One norm is a necessary
parameter condition; separate norms can vanish on different sheets, so their
common parameter zeros need not solve all stage11 rows simultaneously.

This check does not independently replay the original high-normal/affine jet
reductions, recompute Res_X(P,U), or prove necessity of the candidate low-normal
formulas. Those remaining tasks are separate from the finite-flat theorem for
the explicit F/G algebra, which passes this audit.
