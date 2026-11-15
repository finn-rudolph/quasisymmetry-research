# Exact polynomial reductions and a restricted exclusion

This file does not prove nonexistence on the whole rank-two stratum.
All statements use the vacuum witness system

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1.

The level convention is chi_k at level k, u_{k-1} at level k;
stage L retains divergence/bracket through degree L-2 and dot through
degree L-1. Coefficients are ordinary monomial coefficients, not derivatives.

## Lemma 1: component-preserving exact elimination

Fix rational stage-1 data B0=e_z, u0=(a,0,1), a nonzero. At stage n let
x_n be all new coefficients in the harmonic parametrization of chi_n
and the unrestricted u_{n-1}. Let z denote the earlier coefficients.
Then the new equations are

    A_n x_n + b_n(z)=0,

where A_n is a constant rational matrix depending only on a, and b_n
is polynomial. If P_n is an invertible rational row operation matrix
putting A_n into row echelon form, the new equations are equivalent to
the zero rows of P_n b_n, together with the pivot formulas for x_n;
the nonpivot coefficients of x_n are arbitrary. This equivalence holds
over any field where the recorded divisions are defined.

Proof. Every bilinear term has factor levels summing to n+1. A term
containing a level-n variable therefore has its other factor at level
1, already fixed. No two level-n variables can occur for n>=2.
Harmonicity is built into the parametrization. Multiplication by an
invertible matrix preserves precisely the solution set. Each pivot row
solves one pivot coefficient with a nonzero constant coefficient. Every
zero row is a necessary and sufficient compatibility equation. This
proves the claim in both directions, including all exceptional lower
jets: no polynomial in z has been divided out. QED.

The implementation computes the row reduction of [A_n | identity].
Its first rank(A_n) rows give pivot formulas and its remaining rows
give a full cokernel basis. The extra reduction of the identity block
does not change this argument. At the last stage it can omit the pivot
formulas, since existence of the new coefficients is then the question.

Replacing a polynomial equation c*v+f=0, where c is a nonzero constant
and f is independent of v, by v=-f/c everywhere is also an equivalence.
This follows by substitution in both directions. Exact linear row
operations on polynomial coefficient vectors preserve the generated
ideal. These are the two further operations used by `model.py`.

For a deliberately localized parameter q, introduce iq and the relation
q*iq-1=0. Reducing a product q^m iq^n by cancellation of min(m,n) is
reduction modulo this relation. A coefficient c*q^m*iq^n is now a unit,
so the same linear elimination argument applies with inverse
c^{-1}*iq^m*q^n. This is an equivalence on q!=0 only. The inverse
relation is retained in exported systems. No other polynomial
coefficient is inverted. `--keep3` is a stated restriction of the data,
not a gauge choice or a consequence of the equations.

## Lemma 2: a single rank-two saturation suffices in the normal form

For a stage-4 or higher solution define F=|grad chi|^2,
G=grad chi.grad F, and W=e_z.(grad F cross grad G) at the origin.
With B0=e_z, u0=(a,0,1), rank two is exactly W!=0.

Proof. Curl-free B gives u(F)=B(u.B-1)+B.[u,B], so u(F)=0 to
the orders needed here. Commutation also gives u(G)=0 at the origin.
Thus grad F and grad G both annihilate u0. Their cross product is
therefore W*u0, since u0.e_z=1. It is nonzero exactly when W!=0.
QED. In algebraic computations this applies over any field with the
needed derivative denominators invertible. It does not replace real
positivity conditions on other strata.

## Proposition 3: one explicit rank-two third-order jet fails stage 9

Evidence: exact rational algebra, computer-assisted. This is a restricted
exclusion, already at stage 9, not a new universal stage-10 obstruction.

Prescribe the following homogeneous pieces at the origin:

    chi1 = z,
    chi2 = x*z + (y^2-z^2)/2,
    chi3 = -x^3/3 - 3*x^2*y/2 + 2*x*y^2 + 3*x*y*z
           + y^3 - x*z^2 - 3*y*z^2/2,
    u0 = (1,0,1),
    u1 = (x+z,-y,-x),
    u2 = (-4*x*z-z^2, 4*y*z, 2*x^2-y^2).

There is no complex stage-9 completion of these data, and hence no
real or complex stage-10 completion. Here G0=-2, W=-12 and
sym(grad u)(0)=diag(1,-1,0). Thus the fixed lower data already have
nonzero G, rank two and nonzero witness strain.
Directly, grad F(0)=(2,0,-2) and grad G(0)=(-8,-6,8), so their cross
product is (-12,0,-12).

Exact computation and its logical use:

1. `model.py --stage 10 --keep3 7 --values3 1,0,0,0,0,0,0,0
   --tag point3` fixes the displayed second jet. At stage 3 it leaves
   q=[y^2]u_z free and fixes six other symbol coordinates to zero and
   [y^3]chi=1. Direct calculation gives the constant compatibility
   Delta(u.grad F)(0)=-8(q+1). The potential level-4 contribution is
   harmonic and has zero Laplacian. Hence stage 4 forces q=-1, giving
   exactly the pieces above.
2. Lemma 1, without any localization, reduces stage 9 to the 23 explicit
   polynomials in five variables in `runs/point3_L9.json`. Every possible
   higher coefficient is either a free symbol coordinate or is recovered
   from a pivot formula. No possible extension is discarded.
3. Singular 4.4.1 (`std` over the exact rational coefficient field, not
   modular lifting) computes the reduced basis {1}. The exact input is
   `runs/point3_L9_Singular_p0_slice0.sing`; the output is the matching
   `.txt`. The run exits successfully in about 5.3 seconds. Independently,
   stage 10 gives {1} in about 1.6 seconds. The reproduction command is
   `swarm/sw run X13 swarm/X13/solve.py swarm/X13/runs/point3_L9.json
   --tool Singular --prime 0 --seconds 60`.
4. Buchberger reduction computes generators of the same ideal. Since 1
   belongs to it, it has no zeros over any extension field of Q. Lemma 1
   transfers that conclusion back to the original jet equations.

An explicit Bezout certificate now removes reliance on the Groebner
algorithm for the unit-ideal conclusion. With `--span`, exact polynomial
row operations reduce the same stage-9 equations to ten polynomials in
`runs/point3_span_L9.json`. The ten rational polynomials h_i in
`runs/point3_span_L9_bezout_*.txt.gz` satisfy

    sum_{i=1}^{10} h_i f_i = 1.

`bezout.py --verify-only` independently multiplies and adds them using
python-flint rational multivariate polynomials and checks literal equality
to 1. There are 995 monomials in the h_i in total. Thus any common zero
would give 0=1, proving the exclusion. The generating Singular run's
optional diagnostic print had a syntax error; the lift coefficients were
written successfully and the independent identity check passed. This
print has been removed from the reproduction script.
The all-row rational check through stage 6, the localized all-row check
through stage 7, and the independent M16 finite-field check pass in
`audit.py`. This is more limited than a proof that every rank-two
non-Killing stage-9 jet fails stage 10.

Stage 8 for these data gives an ideal of complex dimension 3 in the
five active variables, as checked by exact rational Groebner computation.
This dimension alone does not prove the existence of real stage-8 jets.

## Validation against earlier certificates

`audit.py` evaluates the exact bilinear assembly at 100 decimal digits.
For X3's certified center the maximum stage-9 residual is 3.455e-79 and
max |[Delta(u.grad F)]_6| is 2244.73059. For X12's optimized certified
center these are 1.777e-79 and 3.3557324e-6. Direct cubic evaluation and
the independent level-10 cokernel formula agree to <8e-78. These are
numerical arithmetic validations of the assembly at known certified
centers, not new existence certificates. The fixed low-data slices in
this file do not contain those centers.

## Computed subcases without a characteristic-zero conclusion

The `line3` family replaces chi3 in Proposition 3 by

    -x^3/3 - 3*eta*x^2*y/2 + 2*x*y^2 + 3*eta*x*y*z
    + eta*y^3 - x*z^2 - 3*eta*y*z^2/2,

and keeps all the other displayed pieces unchanged. It has W=-12*eta,
G=-2 and the same nonzero strain. Its saturated stage-10 ideals are unit
over F_32003, F_32009 and F_65521 (exact msolve calculations). At p=32003
the stage-9 saturated ideal and the stage-10 unsaturated ideal are also
unit. Thus the modular exclusions of this family can already occur at
stage 9. They do not imply a Q or real exclusion for every eta. The case
eta=1 has the independent rational certificate above; eta=-1 follows by
the Euclidean reflection y -> -y.

The full fixed-second-jet experiment fixes only

    B0=e_z, u0=(1,0,1),
    H=[[0,0,1],[0,1,0],[1,0,-1]],
    U=[[1,0,1],[0,-1,0],[-1,0,0]].

All third and higher data are free. Over F_32003 its saved stage-10 model
has 59 retained equations in 17 active coordinates, degree <=12.
`runs/full2_p32003_L10.json` names all polynomial chunks and symbol
coordinates. These counts describe a representation, not independent
constraints or a dimension theorem. They include the earlier-stage
equations. The cubic compatibility map becomes higher-degree after the
polynomial substitutions.

On W!=0, replacing k3v6 by 6*k3v0+W/2 and using W^{-1} permits four more
eliminations. Clearing denominators by powers of the unit W gives the
equivalent 51-equation, 14-variable model (including the inverse) at
`runs/full2_rank_p32003.json`. All these transformations fall under
Lemma 1. The independent rank-chart all-row test through stage 7 is at
`runs/rankchart_audit.txt`. Solver outcomes and resource limits are
reported separately in NOTES.md and result.md; no emptiness conclusion
follows merely from this exact reduction.

The free seven-parameter second-jet normal form has not been decided.
In particular a=1 is a restriction on the physical invariant |B0 cross u0|,
not an additional gauge freedom.
