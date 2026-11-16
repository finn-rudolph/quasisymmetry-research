# Complete finite chart cover for the all-eta mode2 coefficient problem

Evidence: exact algebraic reduction with written proof below and exact
producer/audit scripts. **This is a finite necessary-system reduction,
not an assertion that every system is empty.** All charts use the
phi-independent particular beta branch through radial degree3, nonzero
eta and nu, B0=g=1, a unit circular base, sigma0=0, stellarator symmetry,
and a nonzero pure mode2 first axis variation. They retain the base,
first-harmonic, and doubled-harmonic quadratic equations of the formal
P5 hierarchy. Missing mean equations and axis closure can impose further
constraints, never repair inconsistency in a retained sector.

The physical parameter domain is x=nu^2>0 and y=eta^4>0. Pressure and all
remaining normalized variables are real, without an assumed pressure
sign. The small inputs below impose their algebraic nonzero guards by a
single fully expanded saturation equation. All files are under X30.

## 1. Nonzero first curvature variation

Normalize the first curvature amplitude to1 and put
w=eta^2*tau1/nu. The first-order block determinants single out

    D1=2y-1-w,     D2=2y-2-w,     D3=y-1-w.

The following chart families cover every real w:

| Chart | Conditions | Solver input |
|---|---|---|
| Generic | x*y*D1*D2*D3 != 0 | `runs/normalized_mode2_generic.ms` |
| Order2 exception | w=2y-1, x*y != 0 | `runs/scope_exception1_system.ms` |
| Order3 exception | w=2y-2, x*y != 0 | `runs/scope_exception2_system.ms` |
| Optional high pivot | w=y-1, x*y*(y-1)*(y-3) != 0 | `runs/scope_pivotchart_system.ms` |
| Actual high rank drop | y=3,w=2,x!=0 | excluded in `scope_rankdrop_theorem.md` |

The two lower exceptions and high-pivot inputs have respectively6,7,6
variables and8,9,8 equations. Their exact reductions, complete guards and
independent audits are proved in `scope_lower_exceptions.md`. In
particular the extra determinant D appearing inside the order3 exception
is **not** saturated: K remains a variable, and the unused high equation
is retained. Thus its D=0 subset is included exactly.

Proof of coverage. If D1 or D2 vanishes choose its corresponding lower
chart. Otherwise D3 is the only generic pivot that can vanish. On its
line w=y-1, the point y=1 belongs to D2=0; the point y=3 is the actual
rank-drop point already excluded; all other nonzero y belong to the
high-pivot chart. All divisions in each chart were explicitly certified
nonzero on its stated domain. QED.

The entire guarded high-pivot chart is now excluded by the exact
characteristic-zero proof in `scope_pivotchart_certificate.md`.
Its static replay verifies pressure reduction, two rational finite-jet
kernels, degree-preserving modular resultants and a Bezout identity;
the final log is `runs/scope_pivotchart_certificate.txt`. The cover
argument above still keeps y=1 in the lower exception2 chart and y=3
in the separately excluded rank-drop case.

The generic quadratic equations also permit a useful optional split by
Z=x(y-1)(3y-2w)-y. The one-auxiliary formulation obtained by dividing by
Z applies only where Z!=0; `scope_z0.md` proves the exact complementary
six-variable substitution chart for Z=0. This is a refinement of the
generic row of the table, not a replacement for the exceptional charts.

## 2. Zero first curvature, nonzero first torsion

The preceding normalization cannot represent a vertical-only first axis
variation. Because eta*nu!=0, rescale its nonzero amplitude to write

    kappa1=0,       tau1=(nu/eta^2) cos(2phi).

This is an invertible real rescaling of the axis-amplitude parameter.
It does not restrict either sign of the original torsion amplitude.
The normalized first torsion amplitude in the raw equations is now1.

`scope_torsion_all_eta_export.py` derives this missing chart directly
from the full raw17-equation input. At the circular base each retained
first-harmonic equation is linear in the curvature/torsion amplitudes.
The raw normalization used curvature amplitude1 and torsion amplitudew,
so its polynomial has the form A+B w. The torsion-only first equation
is precisely B, its coefficient of w. Every retained quadratic row has
the form

    A K2+B T+C0+C1 w+C2 w^2.

The torsion-only row is A K2+B T+C2. The exporter verifies this monomial
support in every original row before taking the coefficients. Base rows
are unchanged. It only removes nonzero rational content and common x,y
monomials. Thus it introduces no further guard.

The exact input `runs/scope_torsion_all_eta_system.ms` has16 variables,
18 equations including sat*x*y-1, and is about34KB. Matching `.sing`
and `.json` files give the original row labels and exact row scalings.
`scope_torsion_all_eta_audit.py` reconstructs every selected coefficient
independently by symbolic first/second differentiation of the original
polynomials and verifies every exported equality and the expanded solver
text. The passing logs are `runs/scope_torsion_all_eta_export.txt` and
`runs/scope_torsion_all_eta_audit.txt`.

The equivalence is exact for the retained formal sectors: the coefficient
operations are the first and second variations at the same circular
base, and all omitted divisions are already excluded by xy!=0. Any
physical torsion-only quadratic extension must therefore give a real
solution of this input. Conversely a real solution only satisfies these
retained sectors; it need not satisfy the omitted means, closure, or
convergence requirements. This whole chart is now excluded for every
complex xy!=0 by `scope_torsion_global_theorem.md`, with an independent
source-to-resultant audit in `audit_torsion_global.md`.

## 3. A smaller equivalent all-eta torsion-only system

The raw torsion-only input can be reduced globally without any additional
divisor. The order2 matrix in (c20,c2c) has determinant -48xy. After
solving it, the order3 matrix in (c31,c33,J,K) has rank3: its rows0,2,3
and first three columns have determinant -331776x^2 y^5, while the unused
row is a pressure compatibility. It uniquely fixes

    p=[(85x^2+52x)y^2-(82x^2+48x+8)y+8x-3x^2]/(12y^2).

No nonzero-y branch is lost. The homogeneous order3 kernel, with K
normalized to1, is

    (-(y-1)/(4y), (y-3)/(24y), (y+1)/(2y), 1).

Thus the first three coefficients can be reconstructed as a particular
rational solution plus K times this kernel. Adjoin the resulting K
column to the four high-profile columns in the five order4 equations.
Its determinant is

    642105999360x^2 y^13.

This is nonzero everywhere on xy!=0. Consequently every remaining
scalar coefficient, including K, is a unique rational function of x,y.
All eleven original first-order equations are satisfied identically
after these substitutions. Conversely every first-order solution must
have these same data, by the nonzero determinants and the pressure
compatibility. This proves a complete first-order classification in
this torsion-only chart, with no free scalar profiles left.

`scope_torsion_reduced_export.py` substitutes these exact formulas into
the six original quadratic equations and adjoins sat*x*y-1. The resulting
`runs/scope_torsion_reduced_system.ms` has five variables
(sat,T,K2,y,x), seven equations and only7.6KB of text. Matching `.sing`
and `.json.gz` files preserve the exact coefficients and row scalings;
the full reconstructed first-order data are in
`runs/scope_torsion_reduced_stage4.json.gz`. No denominator other than
powers of x,y and numerical constants is used.

The independent `scope_torsion_reduced_audit.py` directly evaluates the
original sparse coefficient rows with FLINT and a common denominator,
without importing the producer's guarded arithmetic. It verifies all
eleven first-order identities, all six exported quadratic rows, and the
expanded solver input with its sole xy saturation. The producer took2.5s
and the audit0.02s. Their complete logs are
`runs/scope_torsion_reduced_export.txt` and
`runs/scope_torsion_reduced_audit.txt`. This smaller system is exactly
equivalent to the retained raw torsion-only equations on xy!=0. Its
characteristic-zero exclusion is proved separately in
`scope_torsion_global_theorem.md`; it is not inferred from this reduction.

## 4. Scope of the resulting cover

Every nonzero stellarator-symmetric mode2 curvature/torsion pair has
either nonzero curvature or zero curvature and nonzero torsion. Sections1
and2 therefore cover all such first variations for every real eta*nu!=0
on the stated beta branch. No scalar profile freedom is silently fixed:
it is either reconstructed by an invertible linear block or retained as
an algebraic variable. This establishes a complete chart cover of this
specific finite formal coefficient problem.

It does not cover eta=0, nu=0, asymmetric circular bases, additional
resonant homogeneous beta terms, other leading modes, or arbitrary
multiple leading harmonics. Where a pure highest-mode obstruction is
proved, `scope_audit.md` explains its valid extension to finite Fourier
support with that highest mode. The chart cover itself asserts no
Euclidean nonsymmetry, compact flux surfaces, or exact equilibrium field.

## 5. Subsequent certified decisions

The torsion-only chart is empty over Q on xy!=0, as above. The order2
exception w=2y-1 is also empty with its sole xy guard:
`cert_exception1_proof.md`, independently replayed in
`audit_exception1_certificate.md`. The actual high rank-drop point was
already excluded in `scope_rankdrop_theorem.md`. These proofs do not
decide the other charts; their current solver/certificate status is
recorded in `NOTES.md` and the final theorem index.

The entire order3 exception w=2y-2 is now also excluded over Q with sole
guard xy!=0. See `resume_d2_proof.md` and the complete independent audit
`resume_d2_audit.py`. Thus among the nonzero-first-curvature charts the
remaining undecided set is the generic row (optionally split by Z).

The Z=0 part of that generic row is now excluded over Q on its original
guard by `resume_z0cert_proof.md`, with the complete independent audit
`resume_z0cert_audit.py`. Thus the undecided nonzero-curvature mode2
set initially lies in x*y*D1*D2*D3*Z!=0. The entire optional pressure-
leading divisor E=y-1-3w=0 inside this chart is now excluded over Q.
Its L=0 part is empty by `resume_generic_E0_l0_proof.md`; its L!=0
part is empty by `resume_generic_E0_main_proof.md`, with complete
independent source, rational-kernel, modular determinant-grid and
boundary audits in `resume_generic_E0_main_audit.py`. Their union
uses precisely the original specialized guard g0!=0. Thus the only
undecided nonzero-curvature mode2 chart is
x*y*D1*D2*D3*Z*E!=0. Its unresolved status is not altered by modular
solver reports or timeouts.
